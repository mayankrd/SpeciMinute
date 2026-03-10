# Coded By: Muneeb Ahmad | mpysolutions.com | muneeb.ahmad.freelancing@gmail.com | fiverr.com/muneeb_ahmad_ch | github.com/Muneeb-Ahmad-Ch 
# All rights reserved by Avalyn Rose Connors (Founder, AvalynLabs, LLC) [avalyn.connors@icloud.com]
# ==============================================================================

from frontend import gui
import flet as ft 
# check if .env file is present
import os
from utils.paths import FOLDER_PATH

def env_process(filename = FOLDER_PATH + "/.env"):
    def_string = "theme_mode=system\nrow_count=12\ncolumn_count=12"
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            # write theme to default and row=12 an column = 12
            f.write(def_string)
            return 
    else:
        # if empty do the same 
        with open(filename, "r") as f:
            if not f.read().strip():
                with open(filename, "w") as f:
                    # write theme to default and row=12 an column = 12
                    f.write(def_string)
                    return 
            # or if theme_mode , row_count or column_count is not present in .env file then do the same
            
        with open(filename, "r") as f:
            text = f.read()
            if "theme_mode" not in text or "row_count" not in text or "column_count" not in text:
                # write theme to default and row=12 an column = 12
                with open(filename, "w") as f:
                    f.write(def_string)
                return
   

if __name__ == "__main__":
    env_process()
    ft.app(gui.main, assets_dir="assets") 