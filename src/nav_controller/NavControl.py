"""
============================================================
 Project:       QuickPort 
 File:          src/nav_controller/nav_control.py
 Description:   Command-based file/folder opener tool (main)
 Author:        Adam Hoffmeister
 Created:       2025-08-30
============================================================
"""
import os 
import platform
import subprocess
from pathlib import Path

from nav_controller.EnumLibrary import NavControlEnums
from nav_controller.EnumLibrary import PathStorageEnums
from nav_controller.PathStorage import PathStorage
from typing import Tuple

class NavControl:
    def __init__(self) -> None:
        self.system = platform.system()

        # Init dependency modules 
        self.path_storage = PathStorage() 

    def openPath(self, keyword : Path) -> Tuple[NavControlEnums, str]: 
        """
        @brief  Function to open designated file path 
        """
        status     =  NavControlEnums.STATUS_GOOD 
        status_msg = "Status good"

        storage_status, path = self.path_storage.getPathFromKeyword(keyword=keyword)
        
        if storage_status != PathStorageEnums.STATUS_GOOD: 
            status = NavControlEnums.STATUS_BAD_KEYWORD
            status_msg = f"Keyword {keyword} DNE"
        else: 
            try: 
                if not path.exists(): 
                    status     = NavControlEnums.STATUS_PATH_DNE
                    status_msg = f"Path '{str(path)}' does not exist"
                else: 
                    if self.system == "Windows":
                        os.startfile(path)
                    elif self.system == "Darwin":
                        subprocess.Popen(['open', str(path)])
                    elif self.system == "Linux":
                        subprocess.Popen(['xdg-open', str(path)])
                    else:
                        status =  NavControlEnums.STATUS_ERROR

                        # TODO: Replace with valid exit condition 
                        raise OSError(f"Unsupported OS: {self.system}")
                    
                    status_msg = f"Opened path: '{str(path)}' "

            except Exception as e:
                status     =  NavControlEnums.STATUS_ERROR
                status_msg = f"Error when trying to open folder: {e}"

        return status, status_msg


    def addKeywordPath(self, keyword : str, path : Path): 
        return self.path_storage.addPath(keyword, path)

    