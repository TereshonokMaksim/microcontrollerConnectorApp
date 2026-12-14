from ..settings.settings import Settings
from ..settings.logger_set import LogSettings
import time
import os


class Logger:
    def __init__(self, log_settings: LogSettings):
        self.log_settings = log_settings
        self.cache = ""

    def process_new_line(self, line: str):
        '''
            Requires direct line from the BOARD
        '''
        parts = line.split("]") 
        tag = parts[0].replace("[", "")
        if self.log_settings.log_to_terminal:
            if self.log_settings.terminal_accepted_log_tags[0] == "*":
                print(line)
            else:
                if tag in self.log_settings.terminal_accepted_log_tags:
                    print(line)

        if self.log_settings.log_to_file:
            if self.log_settings.file_accepted_log_tags[0] == "*":
                self.add_new_entry(line, tag)
            else:
                if tag in self.log_settings.file_accepted_log_tags:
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
        line = f"{imp_symbol} - {new_entry}"
        if imp_level == 2:
            line = "------------------------------\n" + line + "\n------------------------------"
        self.add_line_to_file(line)

    def log_path(self):
        return os.path.join(__file__, "..", "..", "..", self.log_settings.log_folder, f"{self.log_settings.log_file_name}.{self.log_settings.log_file_ext}")

    def add_line_to_file(self, new_line: str):
        '''
            Add line to file specified in log_settings
        '''
        path = self.log_path()
        with open(path, "a", encoding = "UTF-8") as file:
            file.write(new_line + "\n")

    def start_setup_log(self, settings: Settings):
        '''
            Makes only starting log - other things like SerialCOM, App
            should be sending their lines by themselves
        '''
        if ("*" != self.log_settings.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_settings.file_accepted_log_tags):
            return
        lt = time.localtime()
        line = ""
        line += f"Logger - ONLINE\n"
        line += f"Starting at {lt.tm_mday}.{lt.tm_mon}.{lt.tm_year} {str(lt.tm_hour).zfill(2)}:{str(lt.tm_min).zfill(2)}:{str(lt.tm_sec)} \n"
        line += f"Serial port is starting at {settings.port} with baud of {settings.baud}..."
        self.add_line_to_file(line)

    def add_sys_line(self, new_line: str):
        '''
            Adds line to log if log accepts lines from SYS_HOST
        '''
        if ("*" != self.log_settings.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_settings.file_accepted_log_tags):
            return
        self.add_line_to_file(new_line)

    def end_setup_log(self):
        '''
            Finishes the starting log - should not be used without
            start_startup_log at the start
        '''
        if ("*" != self.log_settings.file_accepted_log_tags[0] 
            and "SYS_HOST" not in self.log_settings.file_accepted_log_tags):
            return
        line = "Setup has ended succesfully.\n"
        line += "----------------------"
        self.add_line_to_file(line)

    def log(self, new_log: str): self.add_line_to_file(new_log)