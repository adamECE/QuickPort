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
import json
import platform
import pathlib

from pathlib import Path
from typing import Tuple
from nav_controller.EnumLibrary import PathStorageEnums

# Move to some startup file at some point
CONFIG_FILE = Path(
    os.path.join(Path.home(), ".quickport_config.json")
)

class PathStorage: 
    def __init__(self) -> None:
        self.in_memory_path_data = {}

        # Init file if it DNE
        if not os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'w') as file: 
                file.write(json.dumps({}))
        
        # Determine storagae is accessible and load info 
        try:
            with open(CONFIG_FILE, 'r') as file:
                self.in_memory_path_data = json.load(file)  

        # TODO: Handle these errors better later         
        except PermissionError:
            print(f"Permission denied: {CONFIG_FILE}") 
        except Exception as e:
            print(f"Unexpected error accessing file: {e}")

    
    def getPathFromKeyword(self, keyword) -> Tuple[PathStorageEnums, Path]:
        status = PathStorageEnums.STATUS_GOOD
        path   = Path("DNE")

        if keyword not in self.in_memory_path_data:
            status = PathStorageEnums.STATUS_KEYWORD_DNE
        else: 
            path = self.in_memory_path_data[keyword]

        return status, Path(path)


    def addPath(self, keyword : str, path: pathlib.Path) -> PathStorageEnums: 
        """
        @brief  Function for handling adding a keyword 
        """
        status = PathStorageEnums.STATUS_GOOD
        if keyword in self.in_memory_path_data:
            status = PathStorageEnums.STATUS_KEYWORD_DNE
            print(f"Keyword {keyword} already exists")
        elif not path.exists():
            status = PathStorageEnums.STATUS_PATH_DNE
            print(f"The path entered {path} DNE")
        else: 
            # in_memory_path_data must store the paths as strings, 
            # pathlib.Path is not supported by JSON dumps 
            self.in_memory_path_data[keyword] = str(path) 

            # For now push here (maybe only push on close in the future)
            try: 
                self.pushToJson() 
            except Exception as e:
                status = PathStorageEnums.STATUS_ERROR
                print(f"Error occured when trying to push in memory data to JSON: {e}")

        return status


    def pushToJson(self): 
        """
        @brief  Function for handling pushing the current in memory data to the stored JSON
        """
        with open(CONFIG_FILE, 'w') as file: 
            file.write(json.dumps(self.in_memory_path_data, indent=4))
    


    

    
    