from .logger.logger import Logger
from .settings.settings import Settings
from .settings.logger_set import LogSettings
from .ser.serialCOM import SerialCOM
from .app.app import App
from msvcrt import getch


def exit(app: App, serial: SerialCOM, logger: Logger):
    logger.add_sys_line("--------------------")
    logger.add_sys_line("Application was closed through Q command.")
    serial.close_COM()
    app.mainloop_active = False

def check_exit(app: App, serial: SerialCOM, logger: Logger):
    if getch().decode().lower() == "q":
        print("Application was closed through Q command.")
        exit(app, serial, logger)

def main():
    log_settings = LogSettings()
    settings = Settings()
    logger = Logger(log_settings)
    logger.start_setup_log(settings)
    app = App(logger = logger)
    serCOM = SerialCOM(settings, logger, app)
    serCOM.start_listening()
    logger.end_setup_log()
    app.add_main_event(lambda: check_exit(app, serCOM, logger))
    print("Press Q to stop app.")
    app.mainloop()