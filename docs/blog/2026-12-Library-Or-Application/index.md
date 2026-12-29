---
blogpost: true
date: 2026-12-29
language: English
tags: CC-BY-SA-4.0, Python, Packaging, Software Architecture,
excerpt: 2
---

# «Article» Library or Application? Who Chooses the Versions of Your Dependencies

**Video:** [Watch this article as a short video on YouTube](https://youtube.com/shorts/b8LCm5ZVrEU)

A Python application can break on a user's machine although nobody changed the application. A lock file in the repository does not prevent this, because the user never receives it. This article shows why, with two minimal projects, and how about ten lines of code fix it.

- License: CC BY-SA-4.0
- Copyright: Alex Mann-Wahrenberg (basejumpa) 2026

## Direct and transitive dependencies

The example consists of two projects:

- `some-lib` is a **library**. It prints a greeting with the package [rich](https://pypi.org/project/rich/).
- `some-app` is an **application**, a command that calls `some-lib`.

Seen from `some-app`, `some-lib` is a **direct** dependency: `some-app` imports it. rich is a **transitive** dependency: it only comes along because `some-lib` needs it. The same is true for Pygments, markdown-it-py and mdurl, which rich needs.

```{figure} _figures/direct_and_transitive.drawio.svg
:alt: some-app depends directly on some-lib. rich, Pygments, markdown-it-py and mdurl are transitive.
:width: 100%
:align: center

The dependencies as seen from `some-app`
```

One rule holds for both kinds of project: if you import a package, it is a direct dependency. Declare it, even if another package already brings it along.

## Two different promises

A library states what it is **compatible with**. An application records what it was **tested with**. The difference comes from one question: who chooses the versions, and when?

- **Library:** the consumer's installer chooses, at install time. It has to find one version of each package that suits everybody in the environment, so the library must leave room.
- **Application:** the developer chooses, at release time. The application gets an environment of its own, so nobody else needs room.

```{figure} _figures/repository_to_user.drawio.svg
:alt: The library wheel carries only the range. The application wheel carries the exact versions from uv.lock.
:width: 100%
:align: center

The lock reaches the user only if the wheel carries it
```

| Topic | Library | Application |
| --- | --- | --- |
| Direct dependencies in `pyproject.toml` | The widest range that you test | A range that states your intent |
| Transitive dependencies | Not mentioned | Fixed by `uv.lock` |
| The wheel carries | Ranges only | Ranges and the exact versions |
| Purpose of `uv.lock` | The same environment for all developers | The product's list of parts |
| Tests | Oldest and newest allowed versions | The locked versions |

## The problem: the lock stays at home

[uv](https://docs.astral.sh/uv/) writes the chosen versions of all direct and transitive dependencies to `uv.lock`. But `uv build` puts only the ranges from `pyproject.toml` into the wheel. An application that is published this way is installed like a library, with versions that nobody tested together.

The experiment makes this visible. The lock of `some-app` holds rich 14.0.0 and Pygments 2.18.0, which are not the newest versions.

| What happens | Normal wheel | Wheel with pins |
| --- | --- | --- |
| The user runs `uv tool install some-app` | rich 15.0.0, Pygments 2.21.1 | rich 14.0.0, Pygments 2.18.0 |
| `some-lib` 1.1.0 removes a function, `some-app` has no new release, and the user runs `uv tool upgrade some-app` | `ImportError: cannot import name 'greet'` | Unchanged, still works |

The second row is the important one. `some-app` broke without a new release of `some-app`.

Exact versions for the direct dependencies alone do not solve this. The transitive ones still move.

## The solution: put the pins into the wheel

An installer reads the dependencies of a package from the `Requires-Dist` lines in one text file of the wheel, `METADATA`. So the exact versions have to go there. uv has no option for this; there is an [open feature request](https://github.com/astral-sh/uv/issues/8729).

The build backend [Hatchling](https://hatch.pypa.io) can run a hook during the build. This one asks uv for the content of the lock and adds it to the wheel's dependencies:

```{literalinclude} _listings/some-app/pin_wheel_dependencies.py
:language: python
:caption: some-app/pin_wheel_dependencies.py
```

`pyproject.toml` registers the hook. The dependencies there stay ranges:

```{literalinclude} _listings/some-app/pyproject.toml
:language: toml
:caption: some-app/pyproject.toml
```

The wheel now contains these lines:

```text
Requires-Dist: some-lib>=1.0
Requires-Dist: markdown-it-py==3.0.0
Requires-Dist: mdurl==0.1.2
Requires-Dist: pygments==2.18.0
Requires-Dist: rich==14.0.0
Requires-Dist: some-lib==1.0.0
```

The installer must satisfy every line, so only one version of each package is left. In effect, the hook turns every transitive dependency into a direct, pinned one.

- `uv tool install some-app` reads these lines and installs exactly these versions.
- `uv tool upgrade some-app` looks for a newer `some-app`. If there is one, it brings its own pins. If there is none, nothing changes.

This is standard Python packaging metadata, so `pip install` gives the same versions.

The single source of truth is `uv.lock`. The pins in the wheel are a generated copy, frozen at build time.

### Is there a plugin for this?

[hatch-pinned-extra](https://github.com/edgarrmondragon/hatch-pinned-extra) comes close. It puts the pins into an optional extra, so the user has to type `uv tool install "some-app[pinned]"`. Without `[pinned]`, the user gets the newest versions again.

For one application, a local file of about ten lines is enough. A plugin pays off when several applications need the same hook.

## Developing the application

Two steps decide about the pins. **Change** picks the versions and writes them to `uv.lock`. **Build** copies them into the wheel.

```{figure} _figures/flow_some_app.drawio.svg
:alt: Flow from the developer through CI to the user. Failed tests lead back to the change step.
:width: 580px
:align: center

Development flow of `some-app`
```

`uv lock --check` is not optional. The hook does not notice an outdated lock, and a dependency that is missing in the lock goes into the wheel without a pin.

## Developing the library

A library must not use this hook. Next to a package that needs `rich>=15`, the pinned `some-app` cannot be installed at all, while `some-lib` with its range can.

The range is a promise, and the promise needs a test. So the important steps are different here: **Change** sets the range, and **Test both ends of the range** checks it.

```{figure} _figures/flow_some_lib.drawio.svg
:alt: Flow from the developer through CI to the consumer. CI also tests the oldest and the newest allowed versions. Failed tests lead back to the change step.
:width: 580px
:align: center

Development flow of `some-lib`
```

Two details are easy to get wrong:

- `uv add rich` writes the newest version as the minimum. For a library this is too narrow, so name the range yourself: `uv add "rich>=13"`.
- `--resolution highest` keeps the versions from `uv.lock`. To test the newest versions, use `--upgrade`.

A new release of a dependency can break a library without any change in the library. Run the test with the newest versions regularly, not only before a release.

## The price of pinning

- **You own every update.** When rich gets a security fix, the user of `some-lib` can take it at once. The user of `some-app` has to wait for your next release.
- **Pins need an environment of their own.** `uv tool` and `pipx` provide one. If users install plugins next to your application, every pin limits which plugins fit.
- **Only the wheel is covered.** `uv tool install ./some-app` from a source folder still picks the newest versions.
- **The hashes are not part of it.** The versions are fixed, but the installer does not compare the files with `uv.lock`.

## Try it yourself

Both projects and the script that runs all experiments are [next to this article](https://github.com/basejumpa/basejumpa.github.io/tree/main/docs/blog/2026-12-Library-Or-Application/_listings). `python spike.py` needs Python 3.11 or newer, uv and access to PyPI. It works on temporary copies.

The results above come from uv 0.11.32 and Python 3.13 on Linux. `some-lib` and `some-app` are not on PyPI; a local folder took its place. Windows and macOS were not tested. When you run the script later, the normal wheel will show newer versions.
