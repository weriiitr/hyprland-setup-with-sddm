import os
os.system('sudo pacman -S sddm hyprland kitty wofi hyprlock hyprpaper waybar nautilus')
os.system('echo"now setuping systemd"')
os.system('sudo systemctl enable sddm.service')
print('everything is done now ur ready to go, reboot in a minute')
os.system('sudo reboot now')
end()

