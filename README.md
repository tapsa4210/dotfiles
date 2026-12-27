# bspwm dotfiles

A lightweight, monochrome bspwm desktop for Arch Linux and Void Linux (X11), with independent tiling and floating modes for each desktop.

### Arch Linux

![Arch Linux desktop](screenshot.png)

### Void Linux

![Void Linux desktop](screenshot-void.png)

## Features

- Around 900 MB RAM usage at idle on Arch, under 750 MiB on Void.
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

Install the packages for your distribution, copy the configurations, then follow the matching service setup.

### Packages (Arch Linux)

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

### Packages (Void Linux)

Use the glibc edition.

```sh
sudo xbps-install -Su
sudo xbps-install -S bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-minimal mesa-dri xset xprop xsetroot xf86-input-libinput \
  sddm maim xclip xdotool jq libnotify brightnessctl \
  pipewire wireplumber libspa-bluetooth alsa-ucm-conf sof-firmware playerctl \
  dbus elogind NetworkManager bluez Thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  nerd-fonts-ttf nerd-fonts-symbols-ttf gnome-themes-extra git ImageMagick fzf zoxide
```

`zsh/packages-void.txt` lists everything installed on the author's machine.

Spotify and Discord are optional. They are restricted packages, built with [`xbps-src`](https://github.com/void-linux/void-packages):

```sh
git clone --depth 1 https://github.com/void-linux/void-packages ~/void-packages
cd ~/void-packages
./xbps-src binary-bootstrap
echo XBPS_ALLOW_RESTRICTED=yes >> etc/conf
./xbps-src pkg spotify
./xbps-src pkg discord
sudo xbps-install -R hostdir/binpkgs/nonfree spotify discord
echo "repository=$HOME/void-packages/hostdir/binpkgs/nonfree" | sudo tee /etc/xbps.d/20-local.conf
```

The `up` function in `zsh/zshrc` rebuilds both and then updates the system.

### Copy configurations

Back up existing configurations first. These commands overwrite files with matching names.

```sh
git clone https://github.com/tapsa4210/dotfiles.git ~/dotfiles
cd ~/dotfiles

mkdir -p ~/.config

cp -r bspwm sxhkd polybar picom dunst rofi alacritty fastfetch fontconfig ~/.config/
cp zsh/zshrc ~/.zshrc
cp -r gtk-3.0 gtk-4.0 ~/.config/

chsh -s "$(command -v zsh)"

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

The last command is a preview (the greeter may have a different name on your system). Press Ctrl+C to close it.

### Enable services (Arch Linux)

```sh
sudo systemctl enable NetworkManager bluetooth sddm
```

If another display manager is enabled, disable it first. Reboot and select **bspwm** at the login screen.

### Enable services (Void Linux)

PipeWire needs these links. `bspwm/bspwmrc` starts it on systems without systemd.

```sh
sudo mkdir -p /etc/pipewire/pipewire.conf.d
sudo ln -s /usr/share/examples/wireplumber/10-wireplumber.conf /etc/pipewire/pipewire.conf.d/
sudo ln -s /usr/share/examples/pipewire/20-pipewire-pulse.conf /etc/pipewire/pipewire.conf.d/
```

Start bspwm inside a D-Bus session, so Spotify and other players show up. A bspwm update may undo this.

```sh
sudo sed -i 's|^Exec=.*|Exec=dbus-run-session bspwm|' /usr/share/xsessions/bspwm.desktop
```

Switch to NetworkManager and enable the services. This drops the connection until you reconnect with `nmtui`.

```sh
sudo rm -f /var/service/dhcpcd /var/service/wpa_supplicant
sudo ln -s /etc/sv/dbus /etc/sv/NetworkManager /etc/sv/bluetoothd /var/service/
sudo usermod -aG network,bluetooth "$USER"
sudo ln -s /etc/sv/sddm /var/service/
```

If a link already exists, run the others one at a time. Reboot and select **bspwm** at the login screen.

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
- **Keyboard layout:** Not included. Set it in `/etc/X11/xorg.conf.d/00-keyboard.conf`.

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

Make sure the required Nerd Fonts are installed. On Void, install `nerd-fonts-ttf` and `nerd-fonts-symbols-ttf`. On Arch:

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

On Arch, check the PipeWire services:

```sh
systemctl --user status pipewire pipewire-pulse wireplumber
```

If a service is inactive, try restarting the audio services:

```sh
systemctl --user restart pipewire pipewire-pulse wireplumber
```

On Void, check that PipeWire is running and sees your sound card:

```sh
pgrep -a 'pipewire|wireplumber'
wpctl status
```

If the only output is a dummy device, run these, then log out and back in:

```sh
sudo udevadm trigger --action=change --subsystem-match=sound
pkill -x pipewire; pkill -x wireplumber
```

If this happens after every boot, add `(sleep 10; udevadm trigger --action=change --subsystem-match=sound) &` to `/etc/rc.local`.

### Bluetooth is blocked after reboot (Void)

```sh
echo 'rfkill unblock bluetooth' | sudo tee -a /etc/rc.local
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
