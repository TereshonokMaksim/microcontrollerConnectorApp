'''
    This file contains type description of 
    Adapter abstract class. All adapters (SerialCOM,
    WiFi, BlueTooth) are inheriting this class.
'''
from abc import ABC, abstractmethod


class Adapter(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def connect(self) -> bool: ...
    @abstractmethod
    def disconnect(self) -> bool: ...
    @property
    @abstractmethod
    def is_connected(self) -> bool: ...

    @abstractmethod
    def send_message(self, message: str) -> bool: ...
    @abstractmethod
    def read_message(self) -> list[str]: ...