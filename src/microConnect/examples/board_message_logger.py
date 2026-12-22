'''
    Example of creating an app to log board's messages with 
    fully customized settings.  
    Contains basic comments to explain all usage of
    functions and objects here.
'''

from ..logger import Logger
from ..config import load_config_from_file
from ..application import App
from ..connector import Connector
from os.path import join


def main():
    print("Press Ctrl+C to stop the program.")
    # -- Initializing and creation of basic objects --
    # Config path is purely an example
    # It is recommended to use load_config_from_dict instead
    config = load_config_from_file(file_path = join(__file__, "..", "..", "..", "..", "config.toml"))
    # Creating logger to save all the messages into into log file, 
    # that is specified in config.toml
    logger = Logger(
        configuration = config
    )
    # Creates basic records that indicate start of app
    # setup in log file
    logger.start_setup_log()
    app = App(
        logger = logger,
        configuration = config
    )
    # Creates connector with config, to automatically
    # create adapter based on it. Logger is passed to
    # automatically log all selected by config messages 
    # from the board
    connect = Connector(
        logger = logger,
        application = app,
        config = config
    )
    # Opens port of connector by automatically chosen
    # adapter from config
    connect.open()
    # -- Starting of objects --
    # Make connector listen to the port for messages
    # from the board
    connect.start_listening()
    # Creates basic records that indicate end of app
    # setup in log file
    logger.end_setup_log()
    # -- Launch of mainloop --
    app.mainloop()