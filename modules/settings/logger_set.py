from time import time
class LogSettings:
    def __init__(self):
        '''
            Settings for logging for SerialCOM
        '''
        self.log_to_terminal: bool = True
        self.log_to_file: bool = True
        self.terminal_accepted_log_tags: list[str] = ["*"]
        self.file_accepted_log_tags: list[str] = ["SYS_HOST", "SYS_BOARD", "WARNING", "ERROR", "TICK"]
        """
            Existing log tags:

            "*" - Everything is accepted with no exception, MUST BE AS A FIRST ELEMENT OF THE LIST!  
            TICK - sends every N ticks, usually once per second  
            WARNING - something bad happened, but not critical - work 
                can be continued, but results can be somewhat off  
            ERROR - something seriously bad happened, work has, most likely, stopped  
            PROGRESS - Something is in progress, just notifies on current 
                progress of that process  
            SYS_BOARD - Something happened at system level of BOARD, like setup  
            SYS_HOST - Something happened at computer, like launch of this file  
            BOARD_ACK - Acknowledges HOST that BOARD got the message fully  
            DEBUG - Some info that is send because of DEV mode - any message with that tag 
                should be deleted from board's code when critical component of it is finished  
            OTHER - Not specified - everything that doesn't fall into categories above
        """
        
        self.log_folder: str = "logs"
        self.log_file_name: str = f"{round(time())}-ESP32"
        self.log_file_ext: str = "log"
        # In bytes, 4 MiB as for now
        self.filesize_limit = 4 * 2 ** 20