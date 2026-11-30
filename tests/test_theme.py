import json
import os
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
    # Personal words stay out of the repo: set BOBER_FORBIDDEN_WORDS="word1,word2" locally.
    extra = [w.strip().lower() for w in os.environ.get("BOBER_FORBIDDEN_WORDS", "").split(",")]
    words = ("hk_", "button_card_templates", "homelab", *[w for w in extra if w])
    for p in ROOT.rglob("*"):
        if (
            p.is_file()
            and not SKIP_DIRS.intersection(p.parts)
            and p.name != "test_theme.py"
        ):
            text = p.read_text(errors="ignore").lower()
            for word in words:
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


DARK = THEME["Bober Terminal"]["modes"]["dark"]


def test_primary_palette_is_cyan_not_default_blue():
    # HA's default primary ramp is blue (#18bcf2, #37c8fd, #009ac7). Buttons,
    # radios, switches and links read it through --ha-color-fill-primary-*.
    ramp = [f"ha-color-primary-{n}" for n in
            ("05", "10", "20", "30", "40", "50", "60", "70", "80", "90", "95")]
    for key in ramp:
        assert re.fullmatch(r"#[0-9a-f]{6}", DARK[key]), key
        r, g, b = (int(DARK[key][i:i + 2], 16) for i in (1, 3, 5))
        assert r <= g and r <= b, f"{key} is not cyan"
    assert DARK["ha-color-primary-60"] == "#00e5ff"


def test_focus_ring_and_links_use_theme_colors():
    assert DARK["ha-color-focus"] == "var(--bober-cyan)"
    assert DARK["ha-color-text-link"] == "var(--bober-cyan)"


def test_form_control_borders_and_text_tokens():
    # --wa-form-control-border-color reads --ha-color-border-neutral-*.
    assert DARK["ha-color-border-neutral-quiet"] == "rgba(0,255,156,0.25)"
    assert DARK["ha-color-border-neutral-normal"] == "var(--bober-dim)"
    assert DARK["ha-color-text-primary"] == "var(--bober-text)"
    assert DARK["ha-color-text-secondary"] == "var(--bober-dim)"


def test_valve_state_color_not_default_blue():
    # The more-info valve slider falls back to the default #2196f3.
    assert THEME["Bober Terminal"]["state-valve-active-color"] == "var(--bober-cyan)"


def test_neutral_border_loud_token():
    assert DARK["ha-color-border-neutral-loud"] == "var(--bober-text)"
