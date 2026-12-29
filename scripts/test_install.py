"""Exercise one installer in a disposable directory without touching user skills."""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"


def main(shell):
    powershell = shell == "pwsh"
    script = ROOT / "scripts" / ("install.ps1" if powershell else "install.sh")
    cmd = [shell, "-NoProfile", "-File"] if powershell else [shell]
    force = "-Force" if powershell else "--force"

    def install(target, *, replace=False, succeeds=True):
        args = [*cmd, str(script)]
        if replace:
            args.append(force)
        result = subprocess.run([*args, str(target)], capture_output=True, text=True, timeout=60)
        output = result.stdout + result.stderr
        if (result.returncode == 0) != succeeds:
            raise AssertionError(output)
        return output

    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "skills with spaces"
        install(target)
        for path in SOURCE.rglob("*"):
            if path.is_file():
                assert (target / path.relative_to(SOURCE)).read_bytes() == path.read_bytes()

        sentinel = target / "using-ue-skills" / "my-local-note"
        sentinel.write_text("keep")
        unrelated = target / "personal-skill"
        unrelated.mkdir()
        missing = target / "blueprint-architecture" / "SKILL.md"
        missing.unlink()
        output = install(target, succeeds=False)
        assert force in output and "using-ue-skills" in output
        assert sentinel.read_text() == "keep" and not missing.exists()

        install(target, replace=True)
        assert missing.is_file() and not sentinel.exists() and unrelated.is_dir()
        conflict = Path(tmp) / "conflict"
        conflict.mkdir()
        obstacle = conflict / "using-ue-skills"
        obstacle.write_text("ordinary file")
        install(conflict, replace=True, succeeds=False)
        assert obstacle.read_text() == "ordinary file" and len(list(conflict.iterdir())) == 1
    print(f"{shell} installer checks passed")


if __name__ == "__main__":
    main(sys.argv[1])
