import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
# Git internals, planning scratch and git-ignored tooling output.
SKIP_DIRS = {".git", ".superpowers", ".venv", ".pytest_cache", "__pycache__"}
THEME_PATH = ROOT / "themes/bober-terminal.yaml"
with THEME_PATH.open() as _f:
    THEME = yaml.safe_load(_f)


def test_single_theme_named_bober_terminal():
    assert list(THEME) == ["Bober Terminal"]


def test_dark_mode_declared_with_form_tokens():
    dark = THEME["Bober Terminal"]["modes"]["dark"]
    assert dark["ha-color-form-background"] == "rgba(0,255,156,0.04)"


def test_palette_variables_renamed():
    t = THEME["Bober Terminal"]
    assert t["bober-green"] == "#00ff9c" and t["bober-red"] == "#ff3b5c"
    assert not any(k.startswith("hk-") for k in t)
    assert "var(--hk-" not in THEME_PATH.read_text()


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
    with (ROOT / "hacs.json").open() as f:
        h = json.load(f)
    assert h == {"name": "Bober Terminal", "render_readme": True, "homeassistant": "2025.5.0"}


def test_modes_only_dark():
    assert list(THEME["Bober Terminal"]["modes"]) == ["dark"]


def test_card_mod_values_are_strings():
    t = THEME["Bober Terminal"]
    for k, v in t.items():
        if k.startswith("card-mod-"):
            assert isinstance(v, str), k


def test_card_exclusion_selector_twice():
    sel = "ha-card:not(.button-card-main):not(.bober-card)"
    assert THEME["Bober Terminal"]["card-mod-card"].count(sel) == 2


def test_referenced_bober_vars_are_defined():
    t = THEME["Bober Terminal"]
    for name in set(re.findall(r"var\(--(bober-[\w-]+)", THEME_PATH.read_text())):
        assert name in t, f"--{name} referenced but not defined"
