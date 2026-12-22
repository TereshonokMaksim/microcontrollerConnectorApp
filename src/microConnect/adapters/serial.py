from serial import Serial
from .base import Adapter


class SerialAdapter(Adapter):
    def __init__(
            self, 
            baud: int,
            port: str
        ):
        '''
            Manages serial communication through specified port and baud
        '''
        self._name: str = "Serial"
        self.buffer: bytearray = bytearray()
        self.baud: int = baud
        self.port: str = port
        self.serial: Serial | None = None

    @property
    def name(self) -> str:
        '''
            Returns in-code name of this adapter
        '''
        return self._name

    def connect(self) -> bool:
        if not self.serial:
            if type(self.baud) != int:
                raise AttributeError(f"Baud must be an integer, not {type(self.baud)}")
            if type (self.port) != str:
                raise AttributeError(f"Port must be a string, not {type(self.port)}")
            self.serial = Serial(self.port, self.baud, timeout = 1)  
            return True
        return False

    def disconnect(self) -> bool:
        '''
            Closes COM IO and sends log to logger
        '''
        if self.serial:
            self.serial.close()
            self.serial = None
            return True
        return False

    @property
    def is_connected(self) -> bool:
        if not self.serial: return False
        return not self.serial.closed

    def send_message(self, message: str) -> bool:
        '''
            Sends message through Serial port
        '''
        if not self.serial:
            raise ConnectionError("Serial port is not currently connected.")
        if self.serial.closed:
            raise ConnectionError("Serial port was closed.")
        self.serial.write(message.encode())
        return True

    def read_message(self) -> list[str]:
        if not self.serial:
            raise ConnectionError("Serial port is not currently connected.")
        if self.serial.closed:
            raise ConnectionError("Serial port was closed.")
        if self.serial.in_waiting:
            self.buffer.extend(self.serial.read(self.serial.in_waiting))
        out: list[str] = []
        while b"\n" in self.buffer:
            raw, _, rest = self.buffer.partition(b"\n")
            self.buffer[:] = rest
            line = raw.decode(errors="ignore").strip()
            out.append(line)
        return out
            