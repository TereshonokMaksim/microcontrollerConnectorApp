from ..adapters.base import Adapter
from ..adapters import SerialAdapter, WiFiAdapter, BluetoothAdapter
from ..logger.logger import Logger
from ..application.app import App
from ..config import Config, SerialConfig, WiFiConfig, BluetoothConfig
from typing import Callable


class Connector:
    def __init__(
            self, 
            logger: Logger | None = None,
            application: App | None = None,
            config: Config | None = None,
            adapter: Adapter | None = None
        ):
        '''
            Manages serial communication through specified port and baud

            If adapter is not passed directly to connector, then it will 
            automatically form one from config data.
        '''
        self.adapter: Adapter | None = None
        self.config: Config | None = config
        self.logger: Logger | None = logger
        self.application: App | None = application
        # All events, that should be called when new line 
        # from the board is received. 
        # By default has logger in it.
        self.listening_events: list[Callable[[str], None]] = []
        if logger: self.listening_events.append(logger.process_new_line)
        if adapter:
            self.adapter = adapter
        elif config:
            self.adapter = self.detect_adapter()
        

    def detect_adapter(self) -> Adapter:
        '''
            Automatically detects adapter from config
        '''
        if not self.config:
            raise ValueError("Config is not provided for automatic adapter!")
        match self.config.adapter_config:
            case SerialConfig():
                return SerialAdapter(
                    baud = self.config.adapter_config.baud,
                    port = self.config.adapter_config.port
                )
            case WiFiConfig():
                return WiFiAdapter()
            case BluetoothConfig():
                return BluetoothAdapter()
            case _:
                raise NotImplementedError(f"Adapter \"{self.config.adapter_config.connection_type}\" is not implemented yet!")

            
    def close(self) -> bool:
        '''
            Closes connection port and 
            sends log it to the logger

            Returns whether disconnect was successfull
        '''
        if not self.adapter:
            raise ValueError("No adapter is selected!")
        res: bool = self.adapter.disconnect()
        if self.logger:
            if res: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} port - OFFLINE")
            else: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} closed unsuccessfully!")
        return res

    def open(self) -> bool:
        '''
            Closes connection port and 
            sends log it to the logger

            Returns whether disconnect was successfull
        '''
        if not self.adapter:
            raise ValueError("No adapter is selected!")
        res: bool = self.adapter.connect()
        if self.logger:
            if res: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} port - ONLINE")
            else: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} opened unsuccessfully!")
        return res

    def send_message(self, message: str) -> bool:
        '''
            Sends message through adapter port

            Returns whether sending was successfull
        '''
        if not self.adapter:
            raise ValueError("No adapter is selected!")
        res: bool = self.adapter.send_message(message)
        if not res and self.logger: self.logger.add_sys_line(f'Message "{message}" was not sent successfully!')
        return res

    def start_listening(self) -> None:
        '''
            Adds it's listener_event to app mainloop
        '''
        if not self.application:
            raise ValueError("Can't add listeting event as application was not provided.")
        self.application.add_main_event(self.listener_event)

    def listener_event(self) -> None:
        if not self.adapter:
            raise ValueError("No adapter is selected!")
        lines = self.adapter.read_message()
        for message in lines:
            for e in self.listening_events:
                e(message)
            