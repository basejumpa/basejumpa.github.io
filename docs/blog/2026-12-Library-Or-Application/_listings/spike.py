"""Install and upgrade some-app the way a user does, and check what arrives.

    python spike.py        needs Python >= 3.11, uv, and access to PyPI (for rich)

Works on temporary copies; the two projects and your uv tools stay untouched.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
TMP = Path(tempfile.mkdtemp(prefix="dependency-spikes-"))
EXE = ".exe" if os.name == "nt" else ""
FAILED = []


def run(cmd, cwd=TMP, **env):
    clean = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_NATIVE_TLS")}
    p = subprocess.run(cmd.split(), cwd=cwd, env=clean | env, capture_output=True, text=True)
    return p.returncode == 0, (p.stdout + p.stderr).strip()


def must(cmd, cwd=TMP, **env):
    ok, out = run(cmd, cwd, **env)
    if not ok:
        raise SystemExit(f"unexpected failure: {cmd}\n{out}")
    return out


def check(label, passed, seen):
    print(f"  [{'ok' if passed else 'UNEXPECTED'}] {label}\n        {seen}")
    if not passed:
        FAILED.append(label)


def versions(text):
    return dict(re.findall(r"^([\w-]+)==([\w.]+)", text, re.M))


def short(v):
    return ", ".join(f"{k} {v[k]}" for k in ("some-app", "some-lib", "rich", "pygments") if k in v)


def edit(path, *pairs):
    text = path.read_text()
    for old, new in pairs:
        assert old in text, old
        text = text.replace(old, new)
    path.write_text(text)


class World:
    """A copy of both projects, a package index and a user's machine."""

    def __init__(self, name, **build_env):
        self.dir, self.build_env = TMP / name, build_env
        skip = shutil.ignore_patterns(".venv", "index", "dist", "__pycache__", ".pytest_cache")
        shutil.copytree(HERE, self.dir, ignore=skip)
        self.lib, self.app, self.index = (self.dir / d for d in ("some-lib", "some-app", "index"))
        self.index.mkdir()
        self.user = {"UV_TOOL_DIR": str(self.dir / "tools"), "UV_TOOL_BIN_DIR": str(self.dir / "bin")}
        self.release(self.lib)
        self.release(self.app)

    def release(self, project):
        must(f"uv build -o {self.index}", project, **self.build_env)

    def locked(self):
        return versions(must("uv export --frozen --no-dev --no-emit-project --no-hashes", self.app))

    def tool(self, what):
        """uv tool install ... / uv tool upgrade ..., as typed by the user"""
        return must(f"uv tool {what} --find-links {self.index}", **self.user)

    def start(self):
        ok, out = run(str(self.dir / "bin" / f"some-app{EXE}"))
        return ok, versions(out), out.splitlines()[-1]


def matches(got, locked):
    return all(got.get(k) == v for k, v in locked.items())


def main():
    print("1. Install some-app 1.0.0")
    pinned = World("pinned")
    lock = pinned.locked()
    pinned.tool("install some-app")
    ok, got, _ = pinned.start()
    check("wheel with pins: exactly the versions in uv.lock", ok and matches(got, lock), short(got))

    ranged = World("ranged", HATCH_BUILD_NO_HOOKS="true")      # the same app without the hook
    ranged.tool("install some-app")
    ok, got, _ = ranged.start()
    check("normal wheel: other versions than uv.lock", ok and not matches(got, lock), short(got))

    print("2. some-lib 1.1.0 is released and removes greet(); some-app has no new release")
    for w in (pinned, ranged):
        edit(w.lib / "pyproject.toml", ('version = "1.0.0"', 'version = "1.1.0"'))
        edit(w.lib / "src/some_lib/__init__.py", ("def greet", "def hello"))
        w.release(w.lib)
        w.tool("upgrade some-app")
    ok, got, _ = pinned.start()
    check("wheel with pins: uv tool upgrade changes nothing", ok and matches(got, lock), short(got))
    ok, _, last = ranged.start()
    check("normal wheel: uv tool upgrade breaks the app", not ok, last)

    print("3. some-app 1.1.0 is released, adapted to some-lib 1.1.0, with an updated lock")
    edit(pinned.app / "pyproject.toml", ('version = "1.0.0"', 'version = "1.1.0"'), ("some-lib>=1.0", "some-lib>=1.1"))
    edit(pinned.app / "src/some_app/__init__.py", ("import greet", "import hello"), ("greet(", "hello("))
    must("uv lock --upgrade-package some-lib --upgrade-package rich==14.1.0", pinned.app)
    pinned.release(pinned.app)
    lock = pinned.locked()
    pinned.tool("upgrade some-app")
    ok, got, _ = pinned.start()
    check("uv tool upgrade: exactly the new lock", ok and got["some-app"] == "1.1.0" and matches(got, lock), short(got))

    print("4. Share one environment with a package that needs rich>=15")
    for name, expected in (("some-app", False), ("some-lib", True)):
        (TMP / "in.txt").write_text(f"{name}\nrich>=15\n")
        ok, out = run(f"uv pip compile --no-header --no-annotate --find-links {pinned.index} in.txt")
        check(f"{name}: {'possible' if expected else 'impossible'}", ok == expected,
              short(versions(out)) if ok else " ".join(out.split("╰─▶")[-1].split()))

    print("5. Test the range that some-lib promises (rich>=13), at both ends")
    lib = World("ends").lib
    show = "from importlib.metadata import version; print(version('rich'))"
    # --upgrade ignores the versions in uv.lock; --resolution highest would keep them
    for end in ("--resolution lowest-direct", "--upgrade"):
        ok, out = run(f"uv run --isolated {end} pytest -q", lib)
        p = subprocess.run(["uv", "run", "-q", "--isolated", *end.split(), "python", "-c", show],
                           cwd=lib, capture_output=True, text=True)
        check(end, ok, f"rich {p.stdout.strip()}: {'tests pass' if ok else out[-300:]}")

    print("\nAll results as expected." if not FAILED else f"\nUNEXPECTED: {FAILED}")
    return bool(FAILED)


if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
