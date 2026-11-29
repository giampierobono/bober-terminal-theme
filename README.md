# Bober Terminal

A dark Home Assistant theme: black glass, neon green and cyan accents,
monospace type and subtle scanlines. It restyles the whole frontend
(dashboards, dialogs, settings pages, forms) and exposes its palette as
`--bober-*` CSS variables.

## Screenshots

<!-- Screenshots are added under docs/ in a later release. -->
![Dashboard](docs/dashboard.png)
![Settings](docs/settings.png)

## Installation

### HACS, as a custom repository

1. In HACS, open the menu and choose **Custom repositories**.
2. Add `https://github.com/giampierobono/bober-terminal-theme` with category **Theme**.
3. Install **Bober Terminal** and restart Home Assistant (or reload themes).

Once the theme is accepted into the HACS default store, you can skip step 2 and
find it by searching for "Bober Terminal".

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

The theme is dark-only and requires Home Assistant 2025.5.0 or newer.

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

Bober Terminal Cards is a companion set of custom cards that read these
variables, with fallbacks, so they also work without the theme.

## Development

```sh
python3 -m venv .venv && .venv/bin/pip install pytest pyyaml
.venv/bin/python -m pytest tests -q
```

## License

MIT
