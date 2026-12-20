from ..config import Config
from ..utils.time_formats import get_current_timestamp
import os


class Logger:
    def __init__(self, configuration: Config):
        self.config = configuration
        self.log_conf = configuration.logger_config
        self.cache = ""

    def process_new_line(self, line: str):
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


    def add_new_entry(self, new_entry: str, tag: str):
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
        self.add_line_to_file(line)

    def log_path(self):
        return os.path.join(__file__, "..", "..", "..", self.log_conf.log_folder, f"{self.log_conf.log_file_name}.{self.log_conf.log_file_ext}")

    def add_line_to_file(self, new_line: str):
        '''
            Add line to file specified in log_settings
        '''
        path = self.log_path()
        with open(path, "a", encoding = "UTF-8") as file:
            file.write(new_line + "\n")

    def start_setup_log(self):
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
        self.add_line_to_file(line)

    def add_sys_line(self, new_line: str):
        '''
            Adds line to log if log accepts lines from SYS_HOST
        '''
        if ("*" != self.log_conf.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_conf.file_accepted_log_tags):
            return
        self.add_line_to_file(new_line)

    def end_setup_log(self):
        '''
            Finishes the starting log - should not be used without
            start_startup_log at the start
        '''
        if ("*" != self.log_conf.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_conf.file_accepted_log_tags):
            return
        line = "Setup has ended succesfully.\n"
        line += "----------------------"
        self.add_line_to_file(line)

    def log(self, new_log: str): self.add_line_to_file(new_log)