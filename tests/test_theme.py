import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
# Git internals, planning scratch and git-ignored tooling output.
SKIP_DIRS = {".git", ".superpowers", ".venv", ".pytest_cache", "__pycache__"}
THEME = yaml.safe_load(open(ROOT / "themes/bober-terminal.yaml"))


def test_single_theme_named_bober_terminal():
    assert list(THEME) == ["Bober Terminal"]


def test_dark_mode_declared_with_form_tokens():
    dark = THEME["Bober Terminal"]["modes"]["dark"]
    assert dark["ha-color-form-background"] == "rgba(0,255,156,0.04)"


def test_palette_variables_renamed():
    t = THEME["Bober Terminal"]
    assert t["bober-green"] == "#00ff9c" and t["bober-red"] == "#ff3b5c"
    assert not any(k.startswith("hk-") for k in t)
    assert "var(--hk-" not in (ROOT / "themes/bober-terminal.yaml").read_text()


def test_fonts_2025_5():
    t = THEME["Bober Terminal"]
    for k in ("ha-font-family-body", "ha-font-family-heading", "ha-font-family-code"):
        assert t[k] == "var(--bober-font)"


def test_card_mod_extras_optional_and_exclusive():
    t = THEME["Bober Terminal"]
    assert t["card-mod-theme"] == "Bober Terminal"
    assert "ha-card:not(.button-card-main):not(.bober-card)" in t["card-mod-card"]


def test_no_homelab_references():
    for p in ROOT.rglob("*"):
        if (
            p.is_file()
            and not SKIP_DIRS.intersection(p.parts)
            and p.name != "test_theme.py"
        ):
            text = p.read_text(errors="ignore").lower()
            for word in ("hk_", "button_card_templates", "localuser", "homelab"):
                assert word not in text, f"{word} in {p}"


def test_hacs_json():
    h = json.load(open(ROOT / "hacs.json"))
    assert h == {"name": "Bober Terminal", "render_readme": True, "homeassistant": "2025.5.0"}
