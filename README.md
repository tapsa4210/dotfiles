# Kaamos

**A keyboard-driven X11 desktop for Void Linux and Arch Linux.** Five bspwm desktops, a dark monochrome palette and a wallpaper picker that keeps the desktop and lock screen in sync.

[Installation](docs/install.md) · [Key reference](bspwm/keys.txt) · [Void maintenance](docs/maintenance.md) · [Wallpapers](wallpapers)

![Kaamos desktop preview on Void Linux](screenshot-void.png)

*Earlier desktop layout with [Blanc](https://wallhaven.cc/w/lqqz5r) by slurpaza on DeviantArt. The current default is Baltic Light.*

## A first session

Press **Super + Return** for Alacritty, then **Super + S** to bring up a scratchpad over your work. Hide it with the same shortcut. **Super + F1** opens the key reference at any time.

| Keys | Action |
| --- | --- |
| Super + D / Tab | Launch an app / switch windows |
| Super + H J K L | Focus a neighbour |
| Add Shift / Alt to the direction | Swap / resize |
| Super + 1–5 | Switch desktop |
| Super + Shift + 1–5 | Send the window to another desktop |
| Super + Ctrl + 1–5 | Move and follow |
| Super + T | Toggle tiling and floating |
| Super + N / Shift + N | Minimize / restore |
| Super + F / Shift + F | Fullscreen / maximize below the bar |
| Print / Shift + Print | Capture the screen / a selection |
| Super + Escape / X | Lock / open the power menu |

Click the clock for a Monday-first calendar. The bar also tracks minimized windows and Spotify playback. Window titles and song names have Polybar formatting escaped. Picom keeps window animations while manual resizing responds immediately.

## Sixteen wallpapers, one shortcut

| [Baltic Light](wallpapers/baltic-light.png) | [Midnight Rail](wallpapers/midnight-rail.png) | [Void Manta](wallpapers/void-manta.png) |
| --- | --- | --- |
| ![Baltic Light](wallpapers/baltic-light.png) | ![Midnight Rail](wallpapers/midnight-rail.png) | ![Void Manta](wallpapers/void-manta.png) |

**Super + W** opens the gallery. Add **Shift** for a random choice or **Alt** to go back. Drop your own PNGs into `~/.config/wallpapers/`. Choices live under `$XDG_STATE_HOME/kaamos` (normally `~/.local/state/kaamos`), so switching images leaves the checkout clean.

Edit [theme/settings](theme/settings) for colours, gaps and `default_wallpaper`. A reset clears the saved override so later edits to the default take effect. From the running desktop, use these commands individually.

```sh
~/.config/theme/apply             # regenerate colours and reload bspwm
~/.config/theme/wallpaper reset   # return to the default wallpaper
~/.config/rofi/icons              # optional grayscale launcher icons
```

The optional SDDM theme has its own background. See the [installation guide](docs/install.md) before using `theme/apply --login`.

## Maintaining Void

Kaamos 1.5.1 includes four Zsh commands. Start with the previews.

| Command | What it does |
| --- | --- |
| `update --dry-run` | Show the Spotify, XBPS and Vesktop stages |
| `cleanup` | Report orphans and preview package cache cleanup |
| `health --full` | Check boot files, memory pressure, services and XBPS integrity |
| `snapshot` | Write a verified private recovery ZIP to `~/Kaamos-backups` |

Read [maintenance and recovery](docs/maintenance.md) before running a live update. On Arch, `update` uses yay or pacman.

## Repository map

- [bspwm](bspwm) and [sxhkd](sxhkd) handle session startup, window rules and shortcuts.
- [Polybar](polybar), [Rofi](rofi), [Dunst](dunst) and [Picom](picom) provide the desktop interface.
- [Alacritty](alacritty), [Zsh](zsh) and [Fastfetch](fastfetch) configure the terminal.
- [system](system) holds optional machine settings, package references and the Kaamos login entry.
- [tests](tests) exercises the maintenance and desktop scripts offline.

[MIT](LICENSE) · [Arch desktop preview](screenshot.png)
