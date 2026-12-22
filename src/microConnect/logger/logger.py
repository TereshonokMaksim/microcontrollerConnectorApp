from ..config import Config
from .time_formats import get_current_timestamp
from .logger_base import LoggerBase


class Logger:
    def __init__(self, configuration: Config) -> None:
        self.config = configuration
        self.log_conf = configuration.logger_config
        # Base logger config further
        self.logger_base = LoggerBase()
        self.logger_base.log_file_limit = self.config.logger_config.filesize_limit
        self.logger_base.log_folder = self.config.logger_config.log_folder
        self.logger_base.log_file_name = self.config.logger_config.log_file_name
        self.logger_base.log_file_ext = self.config.logger_config.log_file_ext

    def process_new_line(self, line: str) -> None:
        '''
            Requires direct line from the BOARD
        '''
        parts = line.split("]") 
        tag = parts[0].replace("[", "")
        if self.log_conf.log_to_terminal:
            if self.log_conf.terminal_accepted_log_tags[0] == "*":
                print(line)
            else:
                if tag in self.log_conf.terminal_accepted_log_tags:
                    print(line)

        if self.log_conf.log_to_file:
            if self.log_conf.file_accepted_log_tags[0] == "*":
                self.add_new_entry(line, tag)
            else:
                if tag in self.log_conf.file_accepted_log_tags:
                    self.add_new_entry(line, tag)


    def add_new_entry(self, new_entry: str, tag: str) -> None:
        '''
            Adds a record to a log file. 

            Args: 
                new_entry - line to add with tag included
                tag - used to define level of importance

            Importance level mainly defines design of it:
                If importance level is 0, then it is just a line with "0 - " at the start
                If importance level is 1, then it will have "! - " at the start
                If importance level is 2, then it will have horizontal lines before and after the content line
        ''' 
        imp_level = 0
        if tag == "WARNING":
            imp_level = 1
        elif tag == "ERROR":
            imp_level = 2

        imp_symbol = "!" if imp_level != 0 else "0"
        line = f"{imp_symbol} - {get_current_timestamp()} - {new_entry}"
        if imp_level == 2:
            line = "------------------------------\n" + line + "\n------------------------------"
        self.log(line)

    def start_setup_log(self) -> None:
        '''
            Makes only starting log - other things like SerialCOM, App
            should be sending their lines by themselves
        '''
        if ("*" != self.log_conf.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_conf.file_accepted_log_tags):
            return
        line = "/////--NEW LAUNCH--\\\\\\\\\\\n"
        line += f"Logger - ONLINE\n"
        line += f"Starting at {get_current_timestamp()} \n"
        if self.config.adapter_config.connection_type == "serial":
            line += f"Serial port is starting at {self.config.adapter_config.port} with baud of {self.config.adapter_config.baud}..."
        elif self.config.adapter_config.connection_type == "bluetooth":
            line += f"Bluetooth port doesn't have a configured log line yet."
        elif self.config.adapter_config.connection_type == "wifi":
            line += f"WiFi port doesn't have a configured log line yet."
        else:
            line += f"Invalid/Unknown port is configured."
        self.log(line)

    def add_sys_line(self, new_line: str) -> None:
        '''
            Adds line to log if log accepts lines from SYS_HOST
        '''
        if ("*" != self.log_conf.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_conf.file_accepted_log_tags):
            return
        self.log(new_line)

    def end_setup_log(self) -> None:
        '''
            Finishes the starting log - should not be used without
            start_startup_log at the start
        '''
        if ("*" != self.log_conf.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_conf.file_accepted_log_tags):
            return
        line = "Setup has ended succesfully.\n"
        line += "----------------------"
        self.log(line)

    def log(self, new_log: str) -> None: 
        '''
            Shortcut to LoggerBase.add_line_fo_file()
        '''
        return self.logger_base.add_line_to_file(new_log)