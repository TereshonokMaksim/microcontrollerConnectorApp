import os


class LoggerBase:
    def __init__(self) -> None:
        self.log_folder: None | str
        self.log_file_name: None | str
        self.log_file_ext: None | str
        self.log_file_marking: int = 0
        # If no log_file_limit is set, then there is no limit
        # to maximum file size.
        self.log_file_limit: None | int
    
    def log_path(self) -> str:
        if not self.log_file_ext or not self.log_file_name or not self.log_folder: 
            raise ValueError("LoggerBase settings for log file are not filled out.")
        filename = f"{self.log_file_name}{f'-{self.log_file_limit}' if self.log_file_marking > 0 else ''}.{self.log_file_ext}"
        return os.path.join(__file__, "..", "..", "..", "..", self.log_folder, filename)

    def check_log_file_limit(self, new_line: str | None = None) -> None:
        '''
            Checks whether current log file can be extended further
            without overflowing set log_file_limit.  
            If it can't be extended further, then it adds 1 to its mark
            (number after file's name).  
            It continues to search for an available name until one is found.
        '''
        if not self.log_file_limit: return
        additive = len(new_line) if new_line else 0
        valid = False
        while not valid:
            path = self.log_path()
            valid = os.path.getsize(path) + additive < self.log_file_limit
            if not valid:
                self.log_file_marking += 1

    def add_line_to_file(self, new_line: str) -> None:
        '''
            Add line to file specified in parameters
        '''
        self.check_log_file_limit(new_line)
        path = self.log_path()
        with open(path, "a", encoding = "UTF-8") as file:
            file.write(new_line + "\n")

    def read_log(self) -> str:
        '''
            Returns contents of current log file
        '''
        path = self.log_path()
        with open(path, "r", encoding = "UTF-8") as file:
            return file.read()