from .logger import Logger
from .config import load_config
from .app import App
from .utils.time_formats import get_current_timestamp
from .keyboard.keyboard import Keyboard
from .connector import Connector


def exit(app: App, connector: Connector, logger: Logger):
    logger.add_sys_line("--------------------")
    logger.add_sys_line("Application was closed through user input.")
    logger.add_sys_line(f"Closed at {get_current_timestamp()}")
    connector.close()
    app.mainloop_active = False
    logger.add_sys_line("Logger - OFFLINE")


def main():
    print("Press Ctrl+C to stop the program.")
    # Initializing
    config = load_config()
    keyboard = Keyboard()
    logger = Logger(
        configuration = config
    )
    logger.start_setup_log()
    app = App(
        logger = logger,
        configuration = config
    )
    connect = Connector(
        logger = logger,
        application = app,
        config = config
    )
    connect.open()
    # Starting
    keyboard.start_listening(app)
    connect.start_listening()
    logger.end_setup_log()
    # Custom function creation
    def check_exit(kb: KeyboardInterrupt):
        print("Program was closed successfully.")
        exit(app, connect, logger)
    # Launch of mainloop
    app.mainloop(check_exit)