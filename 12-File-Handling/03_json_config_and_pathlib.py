"""JSON configuration manager using pathlib with schema validation and fallback.

Level: Advanced
Author: Nirav Vala

Sample Output:
    Loaded missing config -> defaults applied
    Saved & reloaded theme='dark', max_retries=5
    Corrupted JSON handled safely -> fell back to defaults
"""

import json
from pathlib import Path
import tempfile
from typing import Any

DEFAULT_CONFIG: dict[str, Any] = {
    "theme": "light",
    "max_retries": 3,
    "auto_save": True,
}


def load_config(path: Path) -> dict[str, Any]:
    """Load JSON config merged with defaults; fall back safely if missing/corrupt."""
    config = DEFAULT_CONFIG.copy()
    if not path.exists():
        return config

    try:
        raw_data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return config

    if not isinstance(raw_data, dict):
        return config

    theme = raw_data.get("theme")
    if isinstance(theme, str) and theme in {"light", "dark"}:
        config["theme"] = theme
    max_retries = raw_data.get("max_retries")
    if (
        isinstance(max_retries, int)
        and not isinstance(max_retries, bool)
        and max_retries >= 0
    ):
        config["max_retries"] = max_retries
    if isinstance(raw_data.get("auto_save"), bool):
        config["auto_save"] = raw_data["auto_save"]
    return config


def save_config(path: Path, config: dict[str, Any]) -> None:
    """Validate and atomically write JSON configuration to disk."""
    if config.get("theme") not in {"light", "dark"}:
        raise ValueError("theme must be 'light' or 'dark'")
    max_retries = config.get("max_retries")
    if (
        isinstance(max_retries, bool)
        or not isinstance(max_retries, int)
        or max_retries < 0
    ):
        raise ValueError("max_retries must be a non-negative integer")

    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    tmp_path.replace(path)


def main() -> None:
    """Demonstrate pathlib JSON config persistence and corruption recovery."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        cfg_path = Path(tmp_dir) / "nested" / "settings.json"

        initial = load_config(cfg_path)
        assert initial == DEFAULT_CONFIG

        updated = {**initial, "theme": "dark", "max_retries": 5}
        save_config(cfg_path, updated)
        reloaded = load_config(cfg_path)
        assert reloaded == updated

        cfg_path.write_text("{corrupt json", encoding="utf-8")
        recovered = load_config(cfg_path)
        assert recovered == DEFAULT_CONFIG

        print("Default load:", initial)
        print("Reloaded saved config:", reloaded)
        print("Recovered from corrupt JSON:", recovered)


if __name__ == "__main__":
    main()
