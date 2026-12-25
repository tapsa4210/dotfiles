# bspwm dotfiles

A lightweight, monochrome bspwm desktop for Arch Linux (X11), with tiling or floating mode set separately for each desktop.

![Desktop screenshot](screenshot.png)

## Features

- Lightweight: around 900 MB RAM in use at idle
- Per-desktop tiling / floating toggle, shown in the bar
- Maximize below the bar, or true fullscreen
- Polybar with Spotify, volume, battery, clock and minimized-window counter
- Scratchpad terminal, window switcher, window minimizing and power menu
- Matching launcher, notifications, terminal and fastfetch
- Screenshots, media and brightness keys, lock screen, low-battery warning

## Components

| Role          | Program             |
|---------------|---------------------|
| Window manager | bspwm + sxhkd      |
| Bar           | polybar             |
| Compositor    | picom               |
| Launcher      | rofi                |
| Notifications | dunst               |
| Terminal      | alacritty           |
| Shell         | zsh + starship      |
| Lock screen   | i3lock + xss-lock   |

## Warnings

> **AUR packages are user-submitted and not checked by Arch.** Read the `PKGBUILD` before installing or updating, and only continue if you understand what it does. In this setup `yay` and `spotify` come from the AUR.

> **Back up your own configs first.** The copy commands below overwrite files with the same names.

> **Do not install `zsh/packages.txt` blindly.** It is a snapshot of one laptop, including Intel graphics drivers, kernels, a bootloader and gaming packages. Review it and pick what you need. The `lib32-*` packages and Steam also require the `multilib` repository.

## Installation

### 1. Packages (official repositories)

```sh
sudo pacman -S --needed bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-server xorg-xset xf86-input-libinput \
  lightdm lightdm-gtk-greeter maim xclip xdotool jq libnotify \
  brightnessctl pipewire pipewire-pulse wireplumber playerctl \
  networkmanager bluez bluez-utils blueman thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  ttf-jetbrains-mono-nerd ttf-nerd-fonts-symbols-mono gnome-themes-extra git imagemagick fzf zoxide
```

Spotify is optional and comes from the AUR (see the warning above).

### 2. Configs

```sh
git clone https://github.com/tapsa4210/dotfiles.git ~/dotfiles
cd ~/dotfiles
mkdir -p ~/.config
cp -r bspwm sxhkd polybar picom dunst rofi alacritty fastfetch ~/.config/
cp zsh/zshrc ~/.zshrc
chsh -s /usr/bin/zsh
cp -r gtk-3.0 gtk-4.0 ~/.config/
gsettings set org.gnome.desktop.interface color-scheme prefer-dark
sudo mkdir -p /etc/X11/xorg.conf.d
sudo cp zsh/30-touchpad.conf /etc/X11/xorg.conf.d/
```

### 3. Services

```sh
sudo systemctl enable NetworkManager bluetooth lightdm
```

If another display manager is enabled, disable it first. Reboot and choose **bspwm** on the login screen.

### 4. Adjust for your system

- **Wallpaper** (not included): put it at `~/Kuvat/Tausta/tausta.png`
  Source: [Wallhaven](https://wallhaven.cc/w/lqqz5r), original artwork "Blanc" on DeviantArt (slurpaza)
- **Lock screen** image: `magick ~/Kuvat/Tausta/tausta.png -resize "1920x1080^" -gravity center -extent 1920x1080 ~/Kuvat/Tausta/lock.png`
- **Screenshots** are saved to `~/Kuvat/Screenshots`
- `Kuvat` is Finnish for Pictures; change the paths in `bspwm/bspwmrc` and `bspwm/screenshot` if you prefer
- **Battery names** (`BAT0`, `ADP0`) are set in `polybar/config.ini`; check yours in `/sys/class/power_supply/`
- `full-at = 97` in the same file suits a battery that stops at 97%; remove it if yours reaches 100%
- On desktops without a battery, the battery module and warning disable themselves
- **Firewall rules** are not included

## Shortcuts

| Keys                      | Action                         |
|---------------------------|--------------------------------|
| `Super + Return`          | Terminal                       |
| `Super + S`               | Scratchpad terminal            |
| `Super + D`               | Launcher                       |
| `Super + Tab`             | Window switcher                |
| `Super + B` / `E`         | Firefox / Files                |
| `Super + M`               | Spotify (floating)             |
| `Super + Q`               | Close window                   |
| `Super + N`               | Minimize window                |
| `Super + Shift + N`       | Restore minimized window       |
| `Super + T`               | Toggle tiling / floating       |
| `Super + F`               | Fullscreen                     |
| `Super + Shift + F`       | Maximize below bar             |
| `Super + H J K L`         | Focus window                   |
| `Super + Shift + H J K L` | Swap windows                   |
| `Super + Alt + H J K L`   | Resize window                  |
| `Super + 1-5`             | Switch desktop                 |
| `Super + Shift + 1-5`     | Move window to desktop         |
| `Super + Ctrl + 1-5`      | Move window and follow         |
| `Super + Backspace`       | Last desktop                   |
| `Print` / `Shift + Print` | Screenshot / select area       |
| `Super + Escape`          | Lock                           |
| `Super + X`               | Power menu                     |
| `Super + Shift + E`       | Log out                        |
| `Super + F1`              | Shortcut list                  |

## Known issues

- bspwm can crash if reloaded (`bspc wm -r`) several times in quick succession
