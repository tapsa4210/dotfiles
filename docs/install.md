# Installing Kaamos

Use a normal user with a working X11 setup. Choose one package section. The lists in [system](../system) include personal apps and hardware choices. Review them individually. GameMode is optional and omitted.

## Void Linux glibc

```sh
sudo xbps-install -Su
sudo xbps-install -S bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-minimal mesa-dri xset xprop xsetroot xf86-input-libinput \
  sddm maim xclip xdotool jq libnotify brightnessctl \
  pipewire wireplumber libspa-bluetooth alsa-ucm-conf sof-firmware playerctl \
  dbus elogind NetworkManager bluez Thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  nerd-fonts-symbols-ttf gnome-themes-extra git ImageMagick fzf zoxide \
  base-devel python3
```

If only XBPS updates, repeat the upgrade. Install the **BlexMono Nerd Font** family from [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts/releases) under `~/.local/share/fonts` and run `fc-cache -f`. Polybar gets its icons from Symbols Nerd Font Mono. Check both with `fc-match 'BlexMono Nerd Font'` and `fc-match 'Symbols Nerd Font Mono'`.

## Arch Linux

```sh
sudo pacman -Syu --needed bspwm sxhkd polybar picom rofi dunst alacritty feh \
  i3lock xss-lock xorg-server xorg-xset xorg-xprop xf86-input-libinput \
  sddm xorg-xsetroot maim xclip xdotool jq libnotify \
  brightnessctl pipewire pipewire-pulse wireplumber playerctl \
  networkmanager bluez bluez-utils thunar gvfs firefox \
  fastfetch zsh starship zsh-autosuggestions zsh-syntax-highlighting \
  ttf-jetbrains-mono-nerd ttf-ibmplex-mono-nerd ttf-nerd-fonts-symbols-mono gnome-themes-extra git imagemagick fzf zoxide
```

Use the systemd user services for PipeWire and WirePlumber. Enable NetworkManager, Bluetooth and SDDM only if you intend to use them and have no conflicting services.

## Copy the desktop

**Upgrading from 1.5** — Back up and merge the changes in `bspwm/`, `theme/` and `zsh/zshrc` together. Keep any custom default wallpaper in `default_wallpaper` in `theme/settings`. The copy commands below leave existing files intact. Log out and back in once so the bar and its subscribers start with the new session identifier. See [maintenance](maintenance.md) for the separate Void tools upgrade.

Clone or extract the repository outside your config directory and enter its root. Review the files first. The following Bash block copies only missing files. For an existing desktop, back up your config and merge differences manually. Keep your current terminal open until you verify a new session.

```bash
git clone https://github.com/tapsa4210/dotfiles.git ~/dotfiles
cd ~/dotfiles
```

```bash
mkdir -p ~/.config ~/Kuvat/{Tausta,Screenshots}
cp -an alacritty bspwm dunst fastfetch fontconfig gtk-3.0 gtk-4.0 picom polybar \
  rofi scripts sxhkd theme wallpapers zsh ~/.config/
if [ ! -e ~/.zshrc ] && [ ! -L ~/.zshrc ]; then
  ln -s "$HOME/.config/zsh/zshrc" ~/.zshrc
fi
magick ~/.config/wallpapers/baltic-light.png -resize '1920x1080^' \
  -gravity center -extent 1920x1080 ~/Kuvat/Tausta/lock.png
```

The last command replaces the lock image. Adjust the resolution and back up any existing image first. Run Zsh to use the aliases. Existing Zsh users can merge [zshrc](../zsh/zshrc) by hand. Check the battery and adapter names in [Polybar](../polybar/config.ini) against `ls /sys/class/power_supply`. The default picture directory is Finnish. Search for `Kuvat` before changing it.

## Void login and audio

From the repository root, install the separate session and enable the two PipeWire helpers once. Skip links that already exist. Keep the distribution’s bspwm entry intact.

```sh
sudo install -Dm644 system/kaamos.desktop /usr/share/xsessions/kaamos.desktop
sudo mkdir -p /etc/pipewire/pipewire.conf.d
sudo ln -s /usr/share/examples/wireplumber/10-wireplumber.conf /etc/pipewire/pipewire.conf.d/
sudo ln -s /usr/share/examples/pipewire/20-pipewire-pulse.conf /etc/pipewire/pipewire.conf.d/
sudo sv status /var/service/*
```

Enable missing services individually with `sudo ln -s /etc/sv/NAME /var/service/`. Check dbus, NetworkManager and bluetoothd. Avoid competing network managers. Enable sddm last from a text console when ready to start the login screen. Choose **Kaamos** in SDDM on Void or **bspwm** on Arch.

The Void startup script starts PipeWire and waits for the Pulse socket before launching Polybar. If Bluetooth music sounds like a call, inspect `wpctl status` and `pactl list cards`. If A2DP is missing, reconnect the audio sink with `bluetoothctl connect ADDRESS a2dp-sink` and check the profiles again. Use your device address.

## Optional SDDM theme

Check for an existing theme override first. These commands install the supplied theme and set it as the default.

```sh
sudo install -d /usr/share/sddm/themes/tapsa /etc/sddm.conf.d
sudo install -m644 sddm/* /usr/share/sddm/themes/tapsa/
sudo install -m644 wallpapers/void-linux.png /usr/share/sddm/themes/tapsa/background.png
printf '[Theme]\nCurrent=tapsa\n' | sudo tee /etc/sddm.conf.d/kaamos.conf
```

For later background changes, edit `login_wallpaper` in `~/.config/theme/settings` and run `~/.config/theme/apply --login`. To revert, remove only the override you created and restore the previous theme selection.

Before relying on idle locking, save your work and test **Super + Escape**. Check `pgrep -a xss-lock` and the lock image if it fails.
