"""Record the three Pytest suites for a selected worktree in a fresh directory."""
from pathlib import Path
import socket
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent


def measure(worktree, output):
    output.mkdir(parents=True, exist_ok=False)
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=worktree, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"],
                                    cwd=worktree, text=True)
    if dirty:
        raise ValueError("Expected a clean tracked worktree")
    service = subprocess.check_output(
        [sys.executable, "-c", "import warehouse.service as s; print(s.__file__)"],
        cwd=worktree, text=True).strip()
    if Path(service).resolve() != worktree / "warehouse/service.py":
        raise ValueError("Warehouse import does not match the selected worktree")

    for name, target in [("regular", "tests"), ("control", HERE / "acceptance.py"),
                         ("review", HERE / "review_cases.py")]:
        report = output / f"{name}.xml"
        args = [sys.executable, "-m", "pytest", "-c", "pytest.ini", "-p", "no:cacheprovider",
                "-v", "-s", "--tb=short", f"--junitxml={report}", str(target)]
        proc = subprocess.run(args, cwd=worktree, text=True, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        def portable(value):
            return (value.replace(str(worktree), "<worktree>").replace(str(output), "<output>")
                    .replace(str(HERE.parents[1]), "<project>"))

        log = f"HEAD {revision}\n$ {portable(' '.join(args))}\n{portable(proc.stdout)}[exit {proc.returncode}]\n"
        (output / f"{name}.log").write_text(log)
        if proc.returncode not in (0, 1):
            raise RuntimeError(log)
        tree = ET.parse(report)
        suite = tree.getroot().find("testsuite")
        if suite.get("errors") != "0" or not list(suite.iter("testcase")):
            raise RuntimeError(log)
        # Remove machine-specific identifiers in the published XML, preserving test outcomes.
        xml = report.read_text().replace(str(worktree), "./").replace(str(HERE.parents[1]), ".")
        report.write_text(xml.replace(f'hostname="{socket.gethostname()}"', 'hostname="local"'))
        print(name, {key: suite.get(key) for key in ("tests", "failures", "errors", "skipped")})


if __name__ == "__main__":
    measure(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
