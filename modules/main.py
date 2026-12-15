from .logger.logger import Logger
from .settings.settings import Settings
from .settings.logger_set import LogSettings
from .ser.serialCOM import SerialCOM
from .app.app import App
from .utils.time_formats import get_current_timestamp
from .keyboard.keyboard import Keyboard


def exit(app: App, serial: SerialCOM, logger: Logger):
    logger.add_sys_line("--------------------")
    logger.add_sys_line("Application was closed through user input.")
    logger.add_sys_line(f"Closed at {get_current_timestamp()}")
    serial.close_COM()
    app.mainloop_active = False
    logger.add_sys_line("Logger - OFFLINE")


def main():
    print("Press Ctrl+C to stop the program.")
    # Initializing
    log_settings = LogSettings()
    settings = Settings()
    keyboard = Keyboard()
    logger = Logger(log_settings)
    logger.start_setup_log(settings)
    app = App(logger = logger)
    serCOM = SerialCOM(settings, logger, app)
    # Starting
    keyboard.start_listening(app)
    serCOM.start_listening()
    logger.end_setup_log()
    # Custom function creation
    def check_exit(kb: KeyboardInterrupt):
        print("Program was closed successfully.")
        exit(app, serCOM, logger)
    # Launch of mainloop
    app.mainloop(check_exit)