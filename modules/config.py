from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, Field
from typing import Literal
from os import path
from time import time
import tomllib


class SerialConfig(BaseModel):
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["serial"]
    port: str = "COM0"
    baud: int = 9600

class WiFiConfig(BaseModel):
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["wifi"]
    ip: str = "192.168.1.1"
    password: str = "1234"

class BluetoothConfig(BaseModel):
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    connection_type: Literal["bluetooth"]

class LoggerConfig(BaseModel):
    '''
        Settings for logging for SerialCOM
    '''
    log_to_terminal: bool = True
    log_to_file: bool = True
    terminal_accepted_log_tags: list[str] = ["*"]
    file_accepted_log_tags: list[str] = ["*"]
    log_folder: str = "logs"
    log_file_name: str = f"{round(time())}-ESP32"
    log_file_ext: str = "log"
    # In bytes, 4 MiB as for now
    filesize_limit: int = 4 * 2 ** 20

connection_choices = SerialConfig | WiFiConfig | BluetoothConfig

class Config(BaseSettings):
    model_config = SettingsConfigDict(frozen = True, extra = "forbid")
    adapter_config: connection_choices = Field(discriminator = "connection_type")
    logger_config: LoggerConfig

def load_config() -> Config:
    with open(path.join(__file__, "..", "..", "config.toml"), "rb") as file:
        d = tomllib.load(file)
    return Config.model_validate(d)

print(load_config())