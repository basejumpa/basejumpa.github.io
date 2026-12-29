from importlib.metadata import version

from some_lib import greet


def main():
    print(greet("world"))
    for name in ("some-app", "some-lib", "rich", "pygments", "markdown-it-py", "mdurl"):
        print(f"{name}=={version(name)}")
