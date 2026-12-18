# Bober Terminal

A dark Home Assistant theme: black glass, neon green and cyan accents,
monospace type and subtle scanlines. Set app-wide, it restyles the whole
frontend (dashboards, dialogs, settings pages, forms); set per view, it styles
that view's content. It exposes its palette as `--bober-*` CSS variables.

[![HACS: default](https://img.shields.io/badge/HACS-default-41BDF5)](#hacs)
[![Release](https://img.shields.io/github/v/release/giampierobono/bober-terminal-theme?color=00FF9C)](https://github.com/giampierobono/bober-terminal-theme/releases/latest)
[![Validate](https://github.com/giampierobono/bober-terminal-theme/actions/workflows/validate.yml/badge.svg)](https://github.com/giampierobono/bober-terminal-theme/actions/workflows/validate.yml)
[![Home Assistant 2025.5+](https://img.shields.io/badge/Home%20Assistant-2025.5%2B-18BCF2)](https://www.home-assistant.io/)
[![License: MIT](https://img.shields.io/badge/license-MIT-00FF9C)](LICENSE)

## Screenshots

![Bober Terminal on a dashboard](docs/images/themes-dashboard.png)

![Bober Terminal on the settings pages](docs/images/themes-settings.png)

![Bober Terminal on a phone](docs/images/themes-mobile.png)

All screenshots were taken without card-mod installed: the extras below are
optional.

## Installation

### Prerequisite

HACS only copies the file into `<config>/themes/bober-terminal/`. The theme
appears only if `configuration.yaml` loads themes:

```yaml
frontend:
  themes: !include_dir_merge_named themes
```

After installing, reload themes (the `frontend.reload_themes` action) or
restart Home Assistant.

### HACS

1. In HACS (**Settings → Marketplace** on recent Home Assistant versions), search for
   **Bober Terminal**.
2. Download it and restart Home Assistant (or reload themes).

### Manual

1. Copy `themes/bober-terminal.yaml` into `<config>/themes/`.
2. Make sure `configuration.yaml` loads themes:

   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```

3. Run **Developer tools > Actions > frontend.reload_themes**.

## Usage

- **App-wide, per device:** Profile > Theme > **Bober Terminal**.
- **App-wide, for everyone:** call the `frontend.set_theme` action with
  `name: Bober Terminal`.
- **Per view:**

  ```yaml
  views:
    - title: Home
      theme: Bober Terminal
  ```

The theme is dark-only (it stays dark even when your profile is set to light
mode) and requires Home Assistant 2025.5.0 or newer.

## Optional extras with card-mod

If [card-mod](https://github.com/thomasloven/lovelace-card-mod) is installed,
the theme also adds scanlines and uppercase monospace card headers, and sets the
sidebar font. Without card-mod these keys are simply ignored and the theme
still works. Button-card cards and Bober Terminal Cards style themselves and
are excluded from these rules.

## Palette variables

| Variable | Value |
| --- | --- |
| `--bober-green` | `#00ff9c` |
| `--bober-cyan` | `#00e5ff` |
| `--bober-amber` | `#ffb000` |
| `--bober-red` | `#ff3b5c` |
| `--bober-dim` | `#4f7a66` |
| `--bober-text` | `#a8ffd2` |
| `--bober-bright` | `#e6fff3` |
| `--bober-font` | JetBrains Mono, Fira Code, Cascadia Code, then system monospace |

## Pairs with Bober Terminal Cards

[Bober Terminal Cards](https://github.com/giampierobono/bober-terminal-cards) is a companion set of custom cards that read these
variables, with fallbacks, so they also work without the theme.

## Development

```sh
python3 -m venv .venv && .venv/bin/pip install pytest pyyaml
.venv/bin/python -m pytest tests -q
```

## License

MIT
