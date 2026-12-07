from __future__ import annotations

import sys
import unittest
from pathlib import Path
from zipfile import ZipFile
from email.parser import BytesParser

import tomllib
from packaging.utils import canonicalize_name
from packaging.markers import Marker
from packaging.requirements import Requirement


def active_requirements(requirements: set[Requirement], extra: str = "") -> set[Requirement]:
    active = set()
    for requirement in requirements:
        if requirement.marker is None or requirement.marker.evaluate({"extra": extra}):
            dependency = Requirement(str(requirement))
            dependency.marker = None
            active.add(dependency)
    return active


class WheelMetadataTest(unittest.TestCase):
    wheel_path: Path
    manifest_path: Path

    @classmethod
    def setUpClass(cls) -> None:
        with cls.manifest_path.open("rb") as manifest:
            project = tomllib.load(manifest)["project"]
        cls.base_requirements = {Requirement(value) for value in project["dependencies"]}
        cls.optional_requirements = {
            canonicalize_name(extra): {Requirement(value) for value in dependencies}
            for extra, dependencies in project.get("optional-dependencies", {}).items()
        }
        with ZipFile(cls.wheel_path) as wheel:
            metadata_paths = [name for name in wheel.namelist() if name.endswith(".dist-info/METADATA")]
            if len(metadata_paths) != 1:
                raise AssertionError(f"Expected one wheel METADATA file, got {metadata_paths}")
            metadata = BytesParser().parsebytes(wheel.read(metadata_paths[0]))
        cls.provided_extras = {canonicalize_name(value) for value in metadata.get_all("Provides-Extra", [])}
        cls.wheel_requirements = {Requirement(value) for value in metadata.get_all("Requires-Dist", [])}

    def test_provided_extras_match_manifest(self) -> None:
        self.assertEqual(self.provided_extras, set(self.optional_requirements))

    def test_dependency_metadata_matches_manifest(self) -> None:
        expected = set(self.base_requirements)
        for extra, requirements in self.optional_requirements.items():
            for requirement in requirements:
                dependency = Requirement(str(requirement))
                extra_marker = f"extra == {extra!r}"
                dependency.marker = Marker(
                    f"({dependency.marker}) and {extra_marker}" if dependency.marker else extra_marker
                )
                expected.add(dependency)
        self.assertEqual(self.wheel_requirements, expected)

    def test_plain_and_extra_installs_select_the_declared_dependencies(self) -> None:
        base = active_requirements(self.base_requirements)
        self.assertEqual(active_requirements(self.wheel_requirements), base)
        for extra, requirements in self.optional_requirements.items():
            with self.subTest(extra=extra):
                self.assertEqual(
                    active_requirements(self.wheel_requirements, extra),
                    base | active_requirements(requirements, extra),
                )


if __name__ == "__main__":
    WheelMetadataTest.wheel_path = Path(sys.argv.pop(1))
    WheelMetadataTest.manifest_path = Path(sys.argv.pop(1))
    unittest.main()
