'''
    Example of simply creating an app.  

    Based on example "board_message_logger"
    but stripped everything unneccessary (except comments)
'''
from ..config import load_config_from_file
from ..application import App
from ..connector import Connector
from os.path import join


def main():
    # -- Initializing and creation of basic objects --
    # Config path is purely an example
    # It is recommended to use load_config_from_dict instead
    config = load_config_from_file(file_path = join(__file__, "..", "..", "..", "..", "config.toml"))
    # Creates application that controls other parts
    app = App(
        configuration = config
    )
    # Creates connector with config, to automatically
    # create adapter based on it.
    connect = Connector(
        application = app,
        config = config
    )
    # Opens port of connector from automatically chosen
    # adapter from config.
    connect.open()
    # -- Launching --
    # Make connector listen to the port for messages
    # from the board
    connect.start_listening()
    app.mainloop()