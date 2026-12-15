from serial import Serial
from ..settings.settings import Settings
from ..logger.logger import Logger
from ..app.app import App


class SerialCOM:
    def __init__(
            self, 
            settings: Settings, 
            logger: Logger,
            application: App
        ):
        '''
            Manages serial communication through specified port and baud
        '''
        self.buffer = bytearray()
        self.settings: Settings = settings
        self.logger: Logger = logger
        self.application: App = application
        self.serial: Serial = Serial(settings.port, settings.baud, timeout=1)  
        logger.add_sys_line("Serial port - ONLINE")

    def close_COM(self):
        '''
            Closes COM IO and sends log to logger
        '''
        self.serial.close()
        self.logger.add_sys_line("Serial port - OFFLINE")

    def send_message(self, message: str) -> None:
        '''
            Sends message through Serial port
        '''
        self.serial.write(message.encode())

    def start_listening(self) -> None:
        '''
            Adds it's listener_event to app mainloop
        '''
        self.application.add_main_event(self.listener_event)

    def listener_event(self) -> None:
        if self.serial.in_waiting:
            self.buffer.extend(self.serial.read(self.serial.in_waiting))
        while b"\n" in self.buffer:
            raw, _, rest = self.buffer.partition(b"\n")
            self.buffer[:] = rest
            line = raw.decode(errors="ignore").strip()
            self.logger.process_new_line(line)
            