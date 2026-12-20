from .types.adapter_base_class import Adapter


class BluetoothAdapter(Adapter):
    def __init__(self) -> None:
        self._name = "Bluetooth"

    @property
    def is_connected(self) -> bool:
        raise NotImplementedError("Bluetooth adapter is not implemented yet.")
    @property
    def name(self) -> str:
        return self._name
    
    def connect(self) -> bool:
        raise NotImplementedError("Bluetooth adapter is not implemented yet.")
    def disconnect(self) -> bool:
        raise NotImplementedError("Bluetooth adapter is not implemented yet.")
    
    def send_message(self, message: str) -> bool:
        raise NotImplementedError("Bluetooth adapter is not implemented yet.")
    def read_message(self) -> list[str]:
        raise NotImplementedError("Bluetooth adapter is not implemented yet.")