# bspwm dotfiles

Monochrome bspwm desktop on Arch Linux with per-desktop tiling and floating.

![screenshot](screenshot.png)

Parts: bspwm, sxhkd, polybar, picom, rofi, dunst, alacritty, zsh.

Press Super+F1 for the shortcuts, or see sxhkd/sxhkdrc.

## Restore

Install yay from the AUR first, then the packages:

    yay -S --needed - < zsh/packages.txt

Copy zsh/zshrc to ~/.zshrc and zsh/30-touchpad.conf to /etc/X11/xorg.conf.d/.
Put your own wallpaper at ~/Kuvat/Tausta/tausta.png. LightDM, GTK theme,
services and firewall rules need setting up by hand.

## Known issues

Some config files expect Finnish directories.
