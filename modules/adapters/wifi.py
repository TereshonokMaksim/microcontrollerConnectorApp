from .types.adapter_base_class import Adapter


class WiFiAdapter(Adapter):
    def __init__(self) -> None:
        self._name = "WiFi"

    @property
    def is_connected(self) -> bool:
        raise NotImplementedError("WiFi adapter is not implemented yet.")
    @property
    def name(self) -> str:
        return self._name
    
    def connect(self) -> bool:
        raise NotImplementedError("WiFi adapter is not implemented yet.")
    def disconnect(self) -> bool:
        raise NotImplementedError("WiFi adapter is not implemented yet.")
    
    def send_message(self, message: str) -> bool:
        raise NotImplementedError("WiFi adapter is not implemented yet.")
    def read_message(self) -> list[str]:
        raise NotImplementedError("WiFi adapter is not implemented yet.")