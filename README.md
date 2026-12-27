# bspwm dotfiles

A lightweight, monochrome bspwm desktop for Arch Linux (X11), with independent tiling and floating modes for each desktop.

![Desktop screenshot](screenshot.png)

## Features

- Around 900 MB RAM usage at idle.
- Per-desktop tiling / floating mode.
- Maximize below the bar and true fullscreen.
- Polybar with Spotify, volume, battery, clock and window counter.
- Scratchpad terminal, window switcher and minimized-window management.
- Matching Rofi, Dunst, Alacritty and Fastfetch configurations.
- Screenshots, media keys, brightness controls and lock screen.
- Low-battery warnings.

## Components

| Role | Program |
|---|---|
| Window manager | bspwm + sxhkd |
| Bar | Polybar |
| Compositor | picom |
| Launcher | rofi |
| Notifications | dunst |
| Terminal | alacritty |
| Shell | zsh + starship |
| Lock screen | i3lock + xss-lock |
| Login screen | SDDM with a custom theme (`sddm/`) |

## Installation

### Packages

```sh
sudo pacman -S --needed bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-server xorg-xset xorg-xprop xf86-input-libinput \
  sddm xorg-xsetroot maim xclip xdotool jq libnotify \
  brightnessctl pipewire pipewire-pulse wireplumber playerctl \
  networkmanager bluez bluez-utils thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  ttf-jetbrains-mono-nerd ttf-ibmplex-mono-nerd ttf-nerd-fonts-symbols-mono gnome-themes-extra git imagemagick fzf zoxide
```

Spotify and yay are optional AUR packages. Review AUR PKGBUILDs before installing or updating.

### Copy configurations

Back up existing configurations first. These commands overwrite files with matching names.

```sh
git clone https://github.com/tapsa4210/dotfiles.git ~/dotfiles
cd ~/dotfiles

mkdir -p ~/.config

cp -r bspwm sxhkd polybar picom dunst rofi alacritty fastfetch fontconfig ~/.config/
cp zsh/zshrc ~/.zshrc
cp -r gtk-3.0 gtk-4.0 ~/.config/

chsh -s /usr/bin/zsh

gsettings set org.gnome.desktop.interface color-scheme prefer-dark

sudo mkdir -p /etc/X11/xorg.conf.d
sudo cp zsh/30-touchpad.conf /etc/X11/xorg.conf.d/
```

### Login screen

The theme uses the wallpaper as its background, so set that up first (see System-specific settings).

```sh
sudo install -d /usr/share/sddm/themes/tapsa /etc/sddm.conf.d
sudo install -m644 sddm/* /usr/share/sddm/themes/tapsa/
sudo install -m644 ~/Kuvat/Tausta/tausta.png /usr/share/sddm/themes/tapsa/background.png
printf '[Theme]\nCurrent=tapsa\n' | sudo tee /etc/sddm.conf.d/theme.conf
sddm-greeter-qt6 --test-mode --theme /usr/share/sddm/themes/tapsa
```

The last command is a preview. Press Ctrl+C to close it.

### Enable services

```sh
sudo systemctl enable NetworkManager bluetooth sddm
```

If another display manager is enabled, disable it first. Reboot and select **bspwm** at the login screen.

## System-specific settings

- **Wallpaper:** Not included. Place at `~/Kuvat/Tausta/tausta.png`.
- **Lock screen:** Generate the image with:

```sh
magick ~/Kuvat/Tausta/tausta.png \
  -resize "1920x1080^" \
  -gravity center \
  -extent 1920x1080 \
  ~/Kuvat/Tausta/lock.png
```

- **Screenshots:** Saved to `~/Kuvat/Screenshots`.
- **Paths:** `Kuvat` means Pictures in Finnish. Change paths in `bspwm/bspwmrc` and `bspwm/screenshot` if needed.
- **Battery names:** `BAT0` and `ADP0` are configured in `polybar/config.ini`. Check `/sys/class/power_supply/` for yours.
- **Battery module:** Automatically disables itself on systems without a battery.
- **Firewall:** Rules are not included.

Wallpaper source: [Wallhaven](https://wallhaven.cc/w/lqqz5r). Original artwork "Blanc" by slurpaza on DeviantArt.

## Shortcuts

### Applications

| Keys | Action |
|---|---|
| `Super + Return` | Terminal |
| `Super + S` | Scratchpad terminal |
| `Super + D` | Launcher |
| `Super + Tab` | Window switcher |
| `Super + B` / `E` | Firefox / Files |
| `Super + M` | Spotify |
| `Super + X` | Power menu |
| `Super + F1` | Shortcut list |

### Window management

| Keys | Action |
|---|---|
| `Super + Q` | Close window |
| `Super + N` | Minimize window |
| `Super + Shift + N` | Restore minimized window |
| `Super + T` | Toggle tiling / floating |
| `Super + F` | Fullscreen |
| `Super + Shift + F` | Maximize below bar |
| `Super + H J K L` | Focus window |
| `Super + Shift + H J K L` | Swap windows |
| `Super + Alt + H J K L` | Resize window |

### Desktops

| Keys | Action |
|---|---|
| `Super + 1-5` | Switch desktop |
| `Super + Shift + 1-5` | Move window to desktop |
| `Super + Ctrl + 1-5` | Move window and follow |
| `Super + Backspace` | Last desktop |

### System

| Keys | Action |
|---|---|
| `Print` / `Shift + Print` | Screenshot / select area |
| `Super + Escape` | Lock screen |
| `Super + Shift + E` | End bspwm session |

## Common issues and fixes

### Polybar icons are missing

Make sure the required Nerd Fonts are installed:

```sh
sudo pacman -S --needed ttf-jetbrains-mono-nerd ttf-ibmplex-mono-nerd ttf-nerd-fonts-symbols-mono
fc-cache -f
```

Restart Polybar after installing fonts.

### Wallpaper doesn't appear

Check that the wallpaper exists at the configured path:

```sh
ls -l ~/Kuvat/Tausta/tausta.png
```

Check the wallpaper path in `bspwm/bspwmrc` and make sure `feh` is installed.

### Battery module doesn't work

Check the available power supplies:

```sh
ls /sys/class/power_supply/
```

Update the battery and adapter names in `polybar/config.ini` to match your hardware.

### Brightness controls don't work

Check whether `brightnessctl` can detect a brightness device:

```sh
brightnessctl --list
```

If no device is listed, check the available backlight devices:

```sh
ls /sys/class/backlight/
```

### Audio controls don't work

Check the PipeWire services:

```sh
systemctl --user status pipewire pipewire-pulse wireplumber
```

If a service is inactive, try restarting the audio services:

```sh
systemctl --user restart pipewire pipewire-pulse wireplumber
```

### Touchpad settings aren't applied

Check that the Xorg configuration exists:

```sh
cat /etc/X11/xorg.conf.d/30-touchpad.conf
```

Restart the X session after changing the configuration.

### Spotify module is empty

Spotify is optional and requires the application to be installed and running. Check that `playerctl` can detect the player:

```sh
playerctl -l
```

### bspwm crashes when reloaded

Avoid running `bspc wm -r` several times in quick succession. If bspwm becomes unresponsive, restart the session.
