"""Exercise the later chapter adapters with known upstream oracles."""
import argparse
import hashlib
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab.simulator import MAX_CYCLES, Simulator


class Examples(unittest.TestCase):
    sandbox = "auto"

    def simulator(self, target):
        return Simulator(target, sandbox=self.sandbox)

    def test_video_frames(self):
        expected = {
            "raster": "d93432715adce2138256ec4b9e9d02465856947c2aefe9087f347ec9899be2af",
            "05-screen": "d93432715adce2138256ec4b9e9d02465856947c2aefe9087f347ec9899be2af",
            "06-screen": "4daae0c7d770a75167600edfe5ec81ca08b7807291ec5154ca642eded2610134",
        }
        for target, digest in expected.items():
            with self.subTest(target=target), self.simulator(target) as board:
                board.action(cycles=500_000)
                frame = board.frame()
                self.assertEqual(len(frame), 640 * 480 * 4)
                self.assertEqual(hashlib.sha256(frame).hexdigest(), digest)

    def test_both_clocks_switch_at_one_second(self):
        with self.simulator("two_clocks") as board:
            for _ in range(13):
                board.action(cycles=2_000_000)
            before = board.action(cycles=999_999)
            after = board.action(cycles=1)
            self.assertEqual(before["leds"], "111111")
            self.assertEqual(after["leds"], "111100")
            self.assertEqual(after["time_fs"], 10**15)

    def test_breakpoint_instruction_and_side_effect_free_peek(self):
        with self.simulator("10-board") as board:
            hit = board.action(cycles=1_100_000, breakpoint=0xC000)["cpu"]
            self.assertEqual((hit["stop"], hit["address"], hit["cycles"]), ("breakpoint", 0xC000, 1))
            rom = board.action(peek=0xC000)["cpu"]
            self.assertEqual(rom["cycles"], hit["cycles"])
            self.assertTrue(rom["peek"].startswith("a9008d0080"))
            next_instruction = board.action(cpu_step="instruction")["cpu"]
            self.assertEqual((next_instruction["stop"], next_instruction["address"]), ("instruction", 0xC002))
            device_range = board.action(peek=0x8010)["cpu"]
            self.assertEqual(device_range["peek"], "--" * 16)
            self.assertEqual(device_range["cycles"], next_instruction["cycles"])

    def test_serial_monitor_writes_reads_and_runs_ram(self):
        with self.simulator("20-board") as board:
            transcript = bytearray()
            collect(board, transcript, b"Chapter 20")
            program = b"0300: A9 2A 8D 00 80 60\r"
            board.action(serial=program.hex())
            collect(board, transcript, program)
            self.assertTrue(board.action(peek=0x0300)["cpu"]["peek"].startswith("a92a8d008060"))
            board.action(serial=b"0300R\r".hex())
            state = collect(board, transcript, b"0300R\r")
            if state["leds"] != "010101":
                state = board.action(cycles=500_000)
            self.assertEqual(state["leds"], "010101")


def collect(board, transcript, text, batches=24):
    for _ in range(batches):
        state = board.action(cycles=500_000)
        transcript.extend(bytes.fromhex(state["serial"]))
        if state["framing_errors"]:
            raise AssertionError(f"UART framing errors: {state['framing_errors']}")
        if text in transcript:
            return state
    raise AssertionError(f"Expected {text!r}, got {bytes(transcript[-500:])!r}")


def hid_reports(text):
    symbols = {"\r": (0x28, False), " ": (0x2C, False), "+": (0x2E, True)}
    def report(code, shift=False):
        return bytes((2 if shift else 0, 0, code, 0, 0, 0, 0, 0)).hex()
    for char in text:
        if char in symbols:
            code, shift = symbols[char]
        elif "0" <= char <= "9":
            code, shift = (int(char) + 9) % 10 + 0x1E, False
        else:
            code, shift = ord(char.lower()) - ord("a") + 4, char.isupper()
        if shift:
            yield report(0, True)
        yield report(code, shift)
        if shift:
            yield report(0, True)
        yield report(0)


class FullExamples(unittest.TestCase):
    sandbox = "auto"

    def test_klaus_functional_rom(self):
        with Simulator("16-board", sandbox=self.sandbox) as board:
            for _ in range(100):
                state = board.action(cycles=MAX_CYCLES, breakpoint=0x3469)
                if state["cpu"]["stop"] == "breakpoint":
                    self.assertEqual(state["cpu"]["address"], 0x3469)
                    self.assertTrue(state["cpu"]["fetch"])
                    self.assertEqual(board.action(cycles=1000)["leds"], "111110")
                    print(f"Klaus reached 3469 after {state['cpu']['cycles']:,} CPU cycles")
                    return
            self.fail("Klaus did not reach 3469 in 100 million CPU cycles")

    def test_basic_runs_from_virtual_keyboard(self):
        with Simulator("23-board", sandbox=self.sandbox) as board:
            transcript = bytearray()
            collect(board, transcript, b"D000R starts it.")
            for text, expected in (
                ("D000R\r", b"MEMORY SIZE?"),
                ("\r", b"TERMINAL WIDTH?"),
                ("\r", b"OK"),
                ("10 PRINT 2+2\r", b"10 PRINT 2+2\r"),
                ("RUN\r", b"\n 4"),
            ):
                reports = list(hid_reports(text))
                self.assertLessEqual(len(reports), 32)
                board.action(reports="".join(reports))
                collect(board, transcript, expected)
            self.assertRegex(bytes(transcript), re.compile(rb"(?:^|[\r\n])\s*4[\r\n]"))
            self.assertIsNotNone(board.frame())
            print(bytes(transcript).decode("ascii", errors="replace"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", choices=("auto", "inherited"), default="auto")
    parser.add_argument("--full", action="store_true", help="include the Klaus ROM and BASIC keyboard demo")
    args = parser.parse_args()
    Examples.sandbox = FullExamples.sandbox = args.sandbox
    suites = [unittest.defaultTestLoader.loadTestsFromTestCase(Examples)]
    if args.full:
        suites.append(unittest.defaultTestLoader.loadTestsFromTestCase(FullExamples))
    result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(suites))
    sys.exit(not result.wasSuccessful())
