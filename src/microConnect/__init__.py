'''
    microConnect (or fully "microcontrollerConnectorApp")  
    is a package to simplify connection to microcontroller boards
    with fully configurable settings.  
    This description is not full and will be expanded in the future.
'''
from .application import App
from .connector import Connector
from .logger import Logger
from .config import Config, load_config_from_file, load_config_from_dict


__all__ = [
    "App", 
    "Connector", 
    "Logger", 
    "Config", 
    "load_config_from_file", 
    "load_config_from_dict"
]