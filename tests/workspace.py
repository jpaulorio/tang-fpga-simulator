"""Check editable example copies, isolated compilation, and local design storage."""
import argparse
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab.simulator import LabError, Simulator
from lab.workspace import Workspace, validate_files


class EditorWorkspace(unittest.TestCase):
    sandbox = "auto"

    def setUp(self):
        library = tempfile.TemporaryDirectory()
        self.addCleanup(library.cleanup)
        simulator = Simulator("gate", sandbox=self.sandbox)
        simulator.__enter__()
        self.workspace = Workspace(simulator, Path(library.name))
        self.addCleanup(lambda: self.workspace.simulator.close())

    def test_failed_compile_retains_the_running_board(self):
        workspace = self.workspace
        original = workspace.simulator
        files = dict(workspace.draft.files)
        files["gate.v"] = files["gate.v"].replace("~(btn1 & btn2)", "")
        with self.assertRaises(LabError):
            workspace.compile(files)
        self.assertIs(workspace.simulator, original)
        self.assertEqual(original.action(buttons=1)["leds"], "zzzzz1")
        self.assertTrue(workspace.info()["diagnostic"])
        self.assertTrue(workspace.info()["unsaved"])

    def test_new_file_compiles_and_the_saved_board_can_be_opened(self):
        workspace = self.workspace
        workspace.open("new")
        files = dict(workspace.draft.files)
        files["helper.v"] = "module helper(input wire x, output wire y); assign y = ~x; endmodule"
        files["gate.v"] = files["gate.v"].replace("assign led = ~btn1;", "helper extra(btn2, led);")
        workspace.compile(files)
        self.assertEqual(workspace.simulator.action(buttons=2)["leds"], "zzzzz0")
        workspace.save(files, "My design")
        with self.assertRaisesRegex(LabError, "already uses that name"):
            workspace.save(files, "My design")
        saved = workspace.open("saved", "my-design")
        self.assertTrue(saved["applied"])
        self.assertEqual(saved["design"]["files"], files)
        self.assertEqual(workspace.simulator.action(buttons=1)["leds"], "zzzzz1")
        self.assertEqual(workspace.simulator.action(buttons=2)["leds"], "zzzzz0")

    def test_source_path_cannot_leave_the_workspace(self):
        draft = self.workspace.draft
        for name in ("../helper.v", "wrapper.v", "Gate.v"):
            with self.subTest(name=name), self.assertRaises(LabError):
                validate_files(draft.target, draft.chapter, {**draft.files, name: ""})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", choices=("auto", "inherited"), default="auto")
    EditorWorkspace.sandbox = parser.parse_args().sandbox
    unittest.main(argv=[sys.argv[0]], verbosity=2)
