"""Verify the M0 and M1 milestones against the pinned chapter source."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab.simulator import DEFAULT_BACKEND, LabError, MANIFEST, ROOT, Simulator, TARGETS


class Acceptance(unittest.TestCase):
    sandbox = "auto"
    backend = DEFAULT_BACKEND

    def simulator(self, target, chapter=None):
        return Simulator(target, chapter, self.sandbox, self.backend)

    def cycles(self, board, count, buttons=None):
        while count:
            chunk = min(count, 1_000_000)
            state = board.action(cycles=chunk, buttons=buttons)
            count -= chunk
        return state

    def truth_table(self, board):
        return [board.action(buttons=mask)["leds"][-1] for mask in (0, 1, 2, 3)]

    def test_chapter_one_truth_table_and_edited_verilog(self):
        with self.simulator("gate") as board:
            self.assertEqual(board.info()["top"], "top")
            self.assertEqual([port["pin"] for port in board.ports], [88, 87, 15])
            original = self.truth_table(board)
            self.assertEqual(original, ["1", "1", "1", "0"])
        with tempfile.TemporaryDirectory() as tmp:
            chapter = Path(tmp)
            source = ROOT / "upstream" / TARGETS["gate"]["chapter"]
            for name in ("gate.v", "gate.cst"):
                shutil.copyfile(source / name, chapter / name)
            gate = chapter / "gate.v"
            gate.write_text(gate.read_text().replace("btn1 & btn2", "btn1 | btn2"))
            with self.simulator("gate", chapter) as board:
                changed = self.truth_table(board)
                self.assertEqual(changed, ["1", "0", "0", "0"])
        print("Gate pin levels for S1/S2 masks 0–3, original and OR edit:", original, changed)

    def test_unmapped_pin_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            chapter = Path(tmp)
            source = ROOT / "upstream" / TARGETS["gate"]["chapter"]
            shutil.copyfile(source / "gate.v", chapter / "gate.v")
            (chapter / "gate.cst").write_text((source / "gate.cst").read_text().replace('"led" 15;', '"led" 4;'))
            with self.assertRaisesRegex(LabError, "led needs a supported output pin"):
                with self.simulator("gate", chapter):
                    self.fail("The mismatched pin was accepted")

    def test_other_m1_targets_elaborate(self):
        for target, leds in {"gates": "000111", "add_bits": "111111",
                             "add_numbers": "111111", "scan": "111110"}.items():
            with self.subTest(target=target), self.simulator(target) as board:
                self.assertEqual(len(board.ports), len({port["pin"] for port in board.ports}))
                self.assertEqual(board.state["leds"], leds)
                if target == "add_bits":
                    self.assertEqual(board.action(buttons=3)["leds"], "111101")
                if target == "add_numbers":
                    self.assertEqual(board.action(buttons=3)["leds"], "010101")

    def test_blink_uses_original_27_mhz_period(self):
        with self.simulator("blink") as board:
            before = self.cycles(board, 26_999_999)
            after = self.cycles(board, 1)
            self.assertEqual((before["leds"], after["leds"]), ("zzzzz1", "zzzzz0"))
            self.assertEqual(after["time_fs"], 10**15)
            print("Blink before and after cycle 27,000,000:", before, after)

    def test_counter_pause_step_and_reset(self):
        with self.simulator("count") as board:
            before = self.cycles(board, 6_749_999)
            time.sleep(.1)
            self.assertEqual(board.action(), before)
            after = self.cycles(board, 1)
            self.assertEqual(after["cycles"], before["cycles"] + 1)
            self.assertEqual(after["time_fs"] - before["time_fs"], 37_037_038)
            self.assertEqual((before["leds"], after["leds"]), ("111111", "111110"))
            reset = self.cycles(board, 1, buttons=1)
            self.assertEqual(reset["leds"], "111111")
            print("Counter before step, after step, and after S1 reset:", before, after, reset)

    def test_scanner_change_at_stock_period(self):
        with self.simulator("scan") as board:
            before = self.cycles(board, 2_699_999)
            after = self.cycles(board, 1)
            self.assertEqual((before["leds"], after["leds"]), ("111110", "111101"))
            self.assertEqual(after["time_fs"], 100_000_000_000_000)

    def test_checkout_pin(self):
        result = subprocess.check_output(["git", "-C", ROOT / "upstream", "rev-parse", "HEAD"], text=True)
        self.assertEqual(result.strip(), MANIFEST["revision"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", choices=("auto", "inherited"), default="auto")
    parser.add_argument("--backend", choices=("auto", "iverilog", "cxxrtl"), default=DEFAULT_BACKEND)
    args = parser.parse_args()
    Acceptance.sandbox = args.sandbox
    Acceptance.backend = args.backend
    unittest.main(argv=[sys.argv[0]], verbosity=2)
