"""Run both searches in a throwaway clone. Supply a new output directory."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def experiment(temp, output):
    checkout = temp / "history"
    subprocess.run(["git", "clone", "--quiet", "--local", "--no-hardlinks", str(ROOT), str(checkout)], check=True)
    probe = shutil.copy(HERE / "probe.py.in", temp / "probe.py")
    runner = [sys.executable, "-B", probe]

    def call(*args, accepted=(0,)):
        result = subprocess.run(args, cwd=checkout, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        command = " ".join(map(str, args)).replace(str(ROOT), "<project>")
        public_output = re.sub(r"(?m)^Author: .*", "Author: [redacted]", result.stdout)
        print("$", command, file=log)
        print(public_output.replace(str(ROOT), "<project>"), end="", file=log)
        print(f"[exit {result.returncode}]", file=log, flush=True)
        if result.returncode not in accepted:
            raise RuntimeError(result.stdout)
        return result

    with (output / "terminal.log").open("x") as log:
        good = call("git", "rev-parse", "bisect-good").stdout.strip()
        bad = call("git", "rev-parse", "bisect-bad").stdout.strip()
        for rev, code in [(good, 0), (bad, 1)]:
            call("git", "checkout", "--detach", rev)
            call(*runner, accepted=(code,))

        start = perf_counter()
        call("git", "bisect", "start")
        try:
            call("git", "bisect", "bad", bad)
            call("git", "bisect", "good", good)
            # The shell wrapper maps interpreter launch failures to an untestable revision.
            search = call("git", "bisect", "run", "sh", "-c",
                          '"$@"; case $? in 0) exit 0;; 1) exit 1;; *) exit 125;; esac',
                          "probe", *runner).stdout
            elapsed = perf_counter() - start
            first = call("git", "rev-parse", "refs/bisect/bad").stdout.strip()
            (output / "bisect.log").write_text(call("git", "bisect", "log").stdout)
        finally:
            call("git", "bisect", "reset")

        start = perf_counter()
        revisions = call("git", "rev-list", "--reverse", f"{good}..{bad}").stdout.splitlines()
        for count, rev in enumerate(revisions, 1):
            call("git", "checkout", "--detach", rev)
            if call(*runner, accepted=(0, 1)).returncode == 1:
                break
        sequential = perf_counter() - start
        assert first == rev and f"{first} is the first" in search
        (output / "first-bad.diff").write_text(call("git", "diff", first + "^", first).stdout)
        print(f"good={good}\nbad={bad}\nfirst_bad={first}\ncandidates={len(revisions)}\n"
              f"endpoint_checks=2\nbisect_executions={search.count('PROBE ')}\n"
              f"bisect_seconds={elapsed:.6f}\nsequential_executions={count}\n"
              f"sequential_seconds={sequential:.6f}", file=log)


if __name__ == "__main__":
    output = Path(sys.argv[1]).resolve()
    output.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as temporary:
        experiment(Path(temporary), output)
