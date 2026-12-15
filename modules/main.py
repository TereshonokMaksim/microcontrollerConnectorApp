from .logger.logger import Logger
from .settings.settings import Settings
from .settings.logger_set import LogSettings
from .ser.serialCOM import SerialCOM
from .app.app import App


def exit(app: App, serial: SerialCOM, logger: Logger):
    logger.add_sys_line("--------------------")
    logger.add_sys_line("Application was closed through user input.")
    serial.close_COM()
    app.mainloop_active = False
    logger.add_sys_line("Logger - OFFLINE")


def main():
    print("Press Ctrl+C to stop the program.")
    log_settings = LogSettings()
    settings = Settings()
    logger = Logger(log_settings)
    logger.start_setup_log(settings)
    app = App(logger = logger)
    serCOM = SerialCOM(settings, logger, app)
    serCOM.start_listening()
    logger.end_setup_log()
    def check_exit(kb: KeyboardInterrupt):
        print("Program was closed successfully.")
        exit(app, serCOM, logger)
    app.mainloop(check_exit)