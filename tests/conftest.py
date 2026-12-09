"""Shared pytest helpers for loading hyphenated topic modules."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from types import ModuleType
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def load_topic_module(relative_path: str) -> ModuleType:
    """Import a Python file by relative repository path."""
    target = REPO_ROOT / relative_path
    if not target.is_file():
        raise FileNotFoundError(f"Module not found: {target}")

    module_name = (
        "topic_"
        + relative_path.replace("/", "_")
        .replace("\\", "_")
        .replace("-", "_")
        .removesuffix(".py")
    )
    if module_name in sys.modules:
        return sys.modules[module_name]

    spec = spec_from_file_location(module_name, target)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load spec for {target}")
    module = module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def load_mod():
    """Fixture returning `load_topic_module` helper."""
    return load_topic_module
