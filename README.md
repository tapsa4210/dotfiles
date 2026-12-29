# bspwm dotfiles

A lightweight, monochrome bspwm desktop for Arch Linux and Void Linux (X11), with independent tiling and floating modes for each desktop.

### Arch Linux

![Arch Linux desktop](screenshot.png)

### Void Linux

![Void Linux desktop](screenshot-void.png)

**Contents:** [Install](#installation) · [Settings](#system-specific-settings) · [Fastfetch logo](#fastfetch-logo) · [Shortcuts](#shortcuts) · [Updating](#updating) · [Common issues](#common-issues-and-fixes)

## Features

- Around 900 MB RAM usage at idle on Arch. On Void, typically 650–750 MiB after everything has loaded (about 600 MiB at best).
- Void installation steps tested on a clean virtual machine.
- Per-desktop tiling / floating mode.
- Maximize below the bar and true fullscreen.
- Polybar with window title, Spotify, volume, battery, clock and minimized-window counter.
- Scratchpad terminal, window switcher and minimized-window management.
- Matching Rofi, Dunst, Alacritty and Fastfetch configurations.
- Screenshots, media keys, brightness controls and lock screen.
- Low-battery warnings.
- Custom login screen with session and power menus.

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

Do the steps in order. Where Arch and Void differ, follow only your distribution.

1. [Install packages](#1-install-packages)
2. [Copy configurations](#2-copy-configurations)
3. [Add a wallpaper](#3-add-a-wallpaper)
4. [Set up the login screen](#4-set-up-the-login-screen)
5. [Enable services](#5-enable-services)
6. [Check that it works](#6-check-that-it-works)

### 1. Install packages

#### Arch Linux

```sh
sudo pacman -Syu --needed bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-server xorg-xset xorg-xprop xf86-input-libinput \
  sddm xorg-xsetroot maim xclip xdotool jq libnotify \
  brightnessctl pipewire pipewire-pulse wireplumber playerctl \
  networkmanager bluez bluez-utils thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  ttf-jetbrains-mono-nerd ttf-ibmplex-mono-nerd ttf-nerd-fonts-symbols-mono gnome-themes-extra git imagemagick fzf zoxide
```

Spotify and yay are optional AUR packages. Review AUR PKGBUILDs before installing or updating. The `update` alias in zsh uses yay when available and falls back to `sudo pacman -Syu`.

#### Void Linux

Use the glibc edition. If `xbps-install -Su` only updates xbps itself, run it again.

```sh
sudo xbps-install -Su
sudo xbps-install -S bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-minimal mesa-dri xset xprop xsetroot xf86-input-libinput \
  sddm maim xclip xdotool jq libnotify brightnessctl \
  pipewire wireplumber libspa-bluetooth alsa-ucm-conf sof-firmware playerctl \
  dbus elogind NetworkManager bluez Thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  nerd-fonts-ttf nerd-fonts-symbols-ttf gnome-themes-extra git ImageMagick fzf zoxide \
  base-devel
```

`system/packages-void.txt` lists everything installed on the author's machine.

Spotify is optional. It is a restricted package, built with [`xbps-src`](https://github.com/void-linux/void-packages):

```sh
git clone --depth 1 https://github.com/void-linux/void-packages ~/void-packages
cd ~/void-packages
./xbps-src binary-bootstrap
echo XBPS_ALLOW_RESTRICTED=yes >> etc/conf
./xbps-src pkg spotify
sudo xbps-install -R hostdir/binpkgs/nonfree spotify
echo "repository=$HOME/void-packages/hostdir/binpkgs/nonfree" | sudo tee /etc/xbps.d/20-local.conf
```

The Void zsh aliases `up` and `update` both run `~/.config/scripts/update`. If `~/void-packages` exists, the script pulls with `--ff-only` and rebuilds Spotify. It always attempts `sudo xbps-install -Su` after that stage, even if the build fails. A failed stage returns a nonzero status. A second concurrent run exits with status 75.

### 2. Copy configurations

Download the repository:

```sh
git clone https://github.com/tapsa4210/dotfiles.git ~/dotfiles
cd ~/dotfiles
```

Back up what you already have:

```sh
backup=~/config-backup-$(date +%F-%H%M%S)
mkdir -p "$backup"
for d in theme scripts bspwm sxhkd polybar picom dunst rofi alacritty fastfetch fontconfig gtk-3.0 gtk-4.0; do
  [ -e ~/.config/$d ] && cp -a ~/.config/$d "$backup/"
done
[ -e ~/.zshrc ] && cp -a ~/.zshrc "$backup/"
```

Copy the new files. This overwrites files with matching names.

```sh
mkdir -p ~/.config
cp -r theme scripts bspwm sxhkd polybar picom dunst rofi alacritty fastfetch fontconfig gtk-3.0 gtk-4.0 ~/.config/
cp zsh/zshrc ~/.zshrc
fc-cache -f

sudo mkdir -p /etc/X11/xorg.conf.d
sudo cp system/30-touchpad.conf /etc/X11/xorg.conf.d/

chsh -s "$(command -v zsh)"
```

Set your keyboard layout (replace `fi` with yours). This also applies to the login screen.

```sh
# Arch Linux
sudo localectl set-x11-keymap fi
```

```sh
# Void Linux
printf 'Section "InputClass"\n  Identifier "keyboard"\n  MatchIsKeyboard "on"\n  Option "XkbLayout" "fi"\nEndSection\n' |
  sudo tee /etc/X11/xorg.conf.d/00-keyboard.conf
```

### 3. Add a wallpaper

The four 1920×1080 wallpapers in `wallpapers/` are `moonridge.png`, `northern-lake.png`, `void-island.png` and `void-whale.png`. Copy one of them, or a PNG of your own, to `~/Kuvat/Tausta/tausta.png`, then create the lock screen image from it. Change `1920x1080` to your resolution.

```sh
mkdir -p ~/Kuvat/Tausta
# copy your wallpaper to ~/Kuvat/Tausta/tausta.png first
magick ~/Kuvat/Tausta/tausta.png \
  -resize "1920x1080^" -gravity center -extent 1920x1080 \
  ~/Kuvat/Tausta/lock.png
```

### 4. Set up the login screen

Run this from `~/dotfiles`:

```sh
sudo install -d /usr/share/sddm/themes/tapsa /etc/sddm.conf.d
sudo install -m644 sddm/* /usr/share/sddm/themes/tapsa/
sudo install -m644 ~/Kuvat/Tausta/tausta.png /usr/share/sddm/themes/tapsa/background.png
printf '[Theme]\nCurrent=tapsa\n' | sudo tee /etc/sddm.conf.d/theme.conf
```

Preview it from a graphical session (skip this on a text console):

```sh
sddm-greeter-qt6 --test-mode --theme /usr/share/sddm/themes/tapsa
```

Press Ctrl+C to close it. If the command is not found, run `ls /usr/bin/sddm-greeter*` to find its name.

### 5. Enable services

#### Arch Linux

If another display manager is enabled, disable it first, for example `sudo systemctl disable lightdm`.

```sh
sudo systemctl enable NetworkManager bluetooth sddm
```

Reboot and select **bspwm** at the login screen.

#### Void Linux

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
for service in dbus NetworkManager bluetoothd; do
  [ -e /var/service/$service ] || sudo ln -s /etc/sv/$service /var/service/
done
sudo usermod -aG network,bluetooth "$USER"
ls /var/service    # dbus, NetworkManager and bluetoothd must be listed
```

SDDM does not start without `dbus`. Once the login theme from step 4 is in place, start SDDM. It starts immediately:

```sh
sudo ln -s /etc/sv/sddm /var/service/
```

Reboot and select **bspwm** at the login screen.

### 6. Check that it works

After logging in:

| Try | Expected |
|---|---|
| `Super + Return` | A terminal opens |
| `Super + D` | The launcher opens |
| `Super + T` | The bar switches between TILE and FLOAT |
| Volume keys | A notification shows the level |
| `Super + Escape` | The screen locks and your password unlocks it |

To prefer dark mode in GTK apps, run this once:

```sh
gsettings set org.gnome.desktop.interface color-scheme prefer-dark
```

## System-specific settings

| Setting | Default | Where to change it |
|---|---|---|
| Picture folder (`Kuvat` is Finnish for Pictures) | `~/Kuvat` | `bspwm/bspwmrc`, `bspwm/screenshot` |
| Screenshots | `~/Kuvat/Screenshots` | `bspwm/screenshot` |
| Battery and adapter | `BAT0`, `ADP0` | `polybar/config.ini` (see `ls /sys/class/power_supply/`) |
| Font | BlexMono Nerd Font | `fontconfig/fonts.conf`, `alacritty/alacritty.toml`, `sddm/theme.conf` |
| Idle lock | 10 minutes | `xset s 600 600` in `bspwm/bspwmrc` |

The battery module hides itself on machines without a battery. Firewall rules are not included.

Wallpaper in the screenshots: [Wallhaven](https://wallhaven.cc/w/lqqz5r), original artwork "Blanc" by slurpaza on DeviantArt.

## Fastfetch logo

The logo does **not** follow your distribution. `fastfetch/config.jsonc` is set to the Void logo, so change it yourself if you use something else.

After copying the configurations, open `~/.config/fastfetch/config.jsonc` and find this line near the top:

```jsonc
"type": "builtin", "source": "void2_small",
```

Replace `void2_small` with another logo name, for example `arch_small`:

```jsonc
"type": "builtin", "source": "arch_small",
```

To see the available names, and then check the result:

```sh
fastfetch --list-logos
fastfetch
```

The same file controls the logo colours and padding.

## Shortcuts

See [`bspwm/keys.txt`](bspwm/keys.txt), or press `Super + F1` on the desktop. When you change `sxhkd/sxhkdrc`, update that file too.

When you switch layouts during fullscreen, the window uses the new layout when you exit fullscreen. Restoring a minimized window on another desktop follows the destination layout.

## Colours, gaps and wallpaper

Edit `theme/settings`, then run:

```sh
~/.config/theme/apply           # updates the running desktop and lock screen
~/.config/theme/apply --login   # also the login screen wallpaper (asks for sudo)
```

The colours cover bspwm, the bar, rofi, dunst, the lock screen and Alacritty's main colours. Fastfetch, the login theme's colours and Alacritty's 16 terminal colours are set in their own files.

## Updating

```sh
cd ~/dotfiles
git pull
```

Then repeat the copy commands in [step 2](#2-copy-configurations) (back up first if you have made your own changes). Repeat step 4 if `sddm/` changed. Reload bspwm with `bspc wm -r` and the shortcuts with `pkill -USR1 -x sxhkd`.

## Common issues and fixes

### Stuck at the login screen or it does not appear

Press Ctrl+Alt+F3 and log in on the text console.

On Arch, read the errors with:

```sh
journalctl -u sddm -b
```

Void has no journal. Stop the service and start SDDM by hand, so its errors print on the console:

```sh
sudo sv down sddm
sudo sddm
```

After testing, press Ctrl+C on that console and run `sudo sv up sddm`. Errors from the X server are in `/var/log/Xorg.0.log`.

To go back to the default theme, run `sudo rm /etc/sddm.conf.d/theme.conf` and reboot.

### Password is rejected on the login screen

The keyboard layout is probably wrong. See the layout commands in [step 2](#2-copy-configurations).

### Login screen has a plain dark background

The theme has its own copy of the wallpaper. Copy it again:

```sh
sudo install -m644 ~/Kuvat/Tausta/tausta.png /usr/share/sddm/themes/tapsa/background.png
```

### Shortcuts or bar are missing after login

Check that the scripts are executable and that sxhkd is running:

```sh
chmod +x ~/.config/bspwm/* ~/.config/polybar/{minimized,spotify,tiling,title}
pgrep -a sxhkd
```

To see why the bar fails, run `polybar main` in a terminal and read the output.

### Mouse pointer is an X over the desktop

`bspwm/bspwmrc` sets the pointer with `xsetroot`. Install `xorg-xsetroot` (Arch) or `xsetroot` (Void), then run `bspc wm -r`.

### Lock screen is a plain dark colour

`~/Kuvat/Tausta/lock.png` is missing. Create it as in [step 3](#3-add-a-wallpaper), then log in again.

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

### Headphones sound poor after logging back in

They may be stuck in the Bluetooth headset (call) profile. Reconnect them. To stop the automatic switch:

```sh
wpctl settings --save bluetooth.autoswitch-to-headset-profile false
```

Calls then won't switch to the headset microphone by themselves. Use `true` to undo.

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
