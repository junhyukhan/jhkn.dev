"""Exercise preview cleanup without installing packages or opening a socket."""

import os
import shutil
import signal
import subprocess
import tempfile
import unittest
from contextlib import suppress
from pathlib import Path


class SurfaceTest(unittest.TestCase):
    def test_preview_stops_and_waits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scripts").mkdir()
            shutil.copy(Path(__file__).with_name("surface.sh"), root / "scripts")
            (root / "dist/posts").mkdir(parents=True)
            (root / "dist/posts/index.html").touch()

            def stub(name, body):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("#!/usr/bin/env bash\n" + body + "\n")
                path.chmod(0o755)

            stub("npm", "exit 0")
            stub("python3", "echo 8080")  # port selection
            # A wrapper can exit on TERM without forwarding it to the preview.
            stub("npx", 'shift; node_modules/.bin/astro "$@" & wait')
            stub("node_modules/.bin/astro", """
trap 'sleep 0.2; touch stopped; exit 0' TERM
echo $$ > pid
while :; do sleep 0.02; done
""")
            stub("curl", """
[[ -s pid ]] || exit 1
while [[ $1 != -o ]]; do shift || exit 1; done
echo '<title>test</title>' > "$2"
echo 200
""")
            env = dict(os.environ, PATH=f"{root}:{os.environ['PATH']}", VERIFY_EVIDENCE=tmp)
            proc = subprocess.Popen(["bash", "scripts/surface.sh"], cwd=root, env=env,
                                    start_new_session=True)
            try:
                self.assertEqual(proc.wait(timeout=5), 0)
                self.assertTrue((root / "stopped").exists(),
                                "surface exited before preview finished shutting down")
                with self.assertRaises(ProcessLookupError):
                    os.kill(int((root / "pid").read_text()), 0)
            finally:
                # Also clean up a leaked preview when testing a regression.
                with suppress(ProcessLookupError):
                    os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()


if __name__ == "__main__":
    unittest.main()
