"""Write the exact versions from uv.lock into the wheel."""

import subprocess

from hatchling.builders.hooks.plugin.interface import BuildHookInterface

EXPORT = ("uv export --frozen --no-dev --no-emit-project "
          "--no-hashes --no-header --no-annotate --quiet").split()


class PinWheelDependencies(BuildHookInterface):
    def initialize(self, version, build_data):
        if version == "editable":      # development keeps the ranges
            return
        pins = subprocess.run(EXPORT, cwd=self.root, check=True, capture_output=True, text=True)
        build_data["dependencies"] += pins.stdout.splitlines()
