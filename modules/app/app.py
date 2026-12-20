from typing import Callable
from time import time, sleep
from ..logger import Logger
from ..config import Config


class App:
    def __init__(
            self, 
            logger: Logger,
            configuration: Config
        ):
        '''
            Main application.
        '''
        self.main_events: list[Callable[[], None]] = []
        '''
            Containes all events that are ran each
            mainloop cycle.
        '''
        self.mainloop_active: bool = True
        '''
            Mainloop killswitch, which can be used while
            mainloop is activated to kill it
        '''
        self.last = 0
        self.tick = 0
        # Limits maximum ticks per second
        self.MAXIMUM_TICKS = 1000
        # Adds unskippable delay (in s) between ticks
        self.TICK_THROTTLE = 0.001
        # Configuration is currently unused, added for future
        self.config = configuration
        self.logger: Logger = logger
        logger.add_sys_line("Application - ONLINE")

    def add_main_event(self, new_event: Callable[[], None]):
        self.main_events.append(new_event)


    def mainloop(self, on_exit: Callable[[KeyboardInterrupt], None]) -> None:
        '''
            Runs loop of all events stored in self.main_events
            Should be ran only at the end of initializing every function,
            as it is practically "while True" 
            Can be killed if ran by setting it's mainloop_active to False
        '''

        try:
            while self.mainloop_active:
                for e in self.main_events: e()
                self.tick += 1
                if self.tick % self.MAXIMUM_TICKS == 0:
                    diff = time() - self.last
                    if diff < 1:
                        # It makes so loop doesn't repeat tens or hunderds
                        # of thousands of times per single second to not 
                        # take too much processor power resource
                        sleep(1 - diff)
                    self.last = time()
                sleep(self.TICK_THROTTLE)
            
        except KeyboardInterrupt as kb: 
            on_exit(kb)
        finally: 
            self.logger.add_sys_line("Application - OFFLINE")