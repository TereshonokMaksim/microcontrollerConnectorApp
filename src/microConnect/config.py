from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, Field
from typing import Literal
from time import time
import tomllib


class SerialConfig(BaseModel):
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["serial"]
    port: str = "COM1"
    baud: int = 9600

class WiFiConfig(BaseModel):
    '''
        Note: Not implemented yet!
    '''
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["wifi"]
    ip: str = "192.168.1.1"
    password: str = "1234"

class BluetoothConfig(BaseModel):
    '''
        Note: Not implemented yet!
    '''
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["bluetooth"]

class LoggerConfig(BaseModel):
    '''
        Settings for logging
    '''
    log_to_terminal: bool = True
    log_to_file: bool = True
    terminal_accepted_log_tags: list[str] = ["*"]
    file_accepted_log_tags: list[str] = ["*"]
    log_folder: str = "logs"
    log_file_name: str = f"{round(time())}-ESP32"
    log_file_ext: str = "log"
    # In bytes, 1 MiB as for now
    filesize_limit: int = 2 ** 20

connection_choices = SerialConfig | WiFiConfig | BluetoothConfig

class Config(BaseSettings):
    model_config = SettingsConfigDict(frozen = True, extra = "ignore")
    adapter_config: connection_choices = Field(discriminator = "connection_type")
    logger_config: LoggerConfig


def load_config_from_file(file_path: str) -> Config:
    with open(file_path, "rb") as file:
        d = tomllib.load(file)
    return Config.model_validate(d)

def load_config_from_dict(data_dict: dict[str, str]) -> Config:
    '''
        Look at config class to understand required fields
        in code or in documentation
    '''
    return Config.model_validate(data_dict)