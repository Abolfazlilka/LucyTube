"""Offline smoke tests; only Python and Lucy are required."""
import subprocess
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("playlist-downloader.lucy")
URL = "https://www.youtube.com/playlist?list=PL_123-abc&index=2"


class QueueTests(unittest.TestCase):
    def preview(self, *args, code=0):
        result = subprocess.run(
            ["lucy", str(SCRIPT), "--preview", *args],
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_queue(self):
        out = self.preview(URL, URL + ", https://youtu.be/example")
        self.assertIn("2 request(s)", out)
        self.assertIn("Playlist: PL_123-abc", out)
        self.assertIn("Playlist: single", out)

    def test_options(self):
        out = self.preview("--direct", "--no-archive", "--quality=audio", URL)
        self.assertIn("audio", out)
        self.assertIn("archive: false", out)

    def test_output_paths(self):
        self.assertIn("Output: Downloads/\n", self.preview(URL))
        for mode in ("1080", "best", "audio"):
            self.assertIn(f"Output: Downloads/{mode}/",
                          self.preview("--quality=" + mode, URL))

    def test_invalid(self):
        for arg in ("https://youtube.com.example.org/watch?v=id",
                    "https://youtube.com/playlist?list=../bad",
                    "--quality=0", "--unknown"):
            with self.subTest(arg=arg):
                self.preview(URL, arg, code=2)
        self.preview("--direct", "--proxy=http://localhost:8080", URL, code=2)


if __name__ == "__main__":
    unittest.main()
