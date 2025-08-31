"""
============================================================
 Project:       QuickPort 
 File:          src/nav_controller/EnumLibrary.py
 Description:   Basic library of enums
 Author:        Adam Hoffmeister
 Created:       2025-08-30
============================================================
"""
from enum import Enum

class NavControlEnums(Enum):
    STATUS_GOOD        = 1
    STATUS_ERROR       = 0 
    STATUS_PATH_DNE    = -1
    STATUS_BAD_KEYWORD = -2 

class PathStorageEnums(Enum):
    STATUS_GOOD        = 1 
    STATUS_ERROR       = 0
    STATUS_PATH_DNE    = -1
    STATUS_KEYWORD_DNE = -1 