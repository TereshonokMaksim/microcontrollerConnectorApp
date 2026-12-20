from ..adapters.types import Adapter
from ..adapters import SerialAdapter, WiFiAdapter, BluetoothAdapter
from ..logger.logger import Logger
from ..app.app import App
from ..config import Config, SerialConfig, WiFiConfig, BluetoothConfig
from typing import Callable


class Connector:
    def __init__(
            self, 
            logger: Logger,
            application: App,
            config: Config,
            adapter: Adapter | None = None
        ):
        '''
            Manages serial communication through specified port and baud

            If adapter is not passed directly to connector, then it will 
            automatically form one from config data.
        '''
        self.adapter: Adapter
        self.config: Config = config
        self.logger: Logger = logger
        self.application: App = application
        # All events, that should be called when new line 
        # from the board is received. 
        # By default has logger in it.
        self.listening_events: list[Callable[[str], None]] = [logger.process_new_line]
        if adapter:
            self.adapter = adapter
        else:
            self.adapter = self.detect_adapter()

    def detect_adapter(self) -> Adapter:
        '''
            Automatically detects adapter from config
        '''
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
        res: bool = self.adapter.disconnect()
        if res: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} port - OFFLINE")
        else: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} closed unsuccessfully!")
        return res

    def open(self) -> bool:
        '''
            Closes connection port and 
            sends log it to the logger

            Returns whether disconnect was successfull
        '''
        res: bool = self.adapter.connect()
        if res: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} port - ONLINE")
        else: self.logger.add_sys_line(f"{self.adapter.name.capitalize()} opened unsuccessfully!")
        return res

    def send_message(self, message: str) -> bool:
        '''
            Sends message through adapter port

            Returns whether sending was successfull
        '''
        res: bool = self.adapter.send_message(message)
        if not res: self.logger.add_sys_line(f'Message "{message}" was not sent successfully!')
        return res

    def start_listening(self) -> None:
        '''
            Adds it's listener_event to app mainloop
        '''
        self.application.add_main_event(self.listener_event)

    def listener_event(self) -> None:
        lines = self.adapter.read_message()
        for message in lines:
            for e in self.listening_events:
                e(message)
            