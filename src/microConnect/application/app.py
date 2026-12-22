from typing import Callable
from time import sleep
import datetime
from ..logger import Logger
from ..config import Config


class App:
    def __init__(
            self, 
            logger: Logger | None = None,
            configuration: Config | None = None
        ):
        '''
            Main application.
        '''
        self.on_exit_events: list[Callable[[], None]] = []
        '''
            Contains all events that should be ran when mainloop is closed.
            If you need completely different function on exit, redefine
            on_exit() function of this class.
        '''
        self.main_events: dict[int, Callable[[], None]] = {}
        '''
            Contains all events that are ran each
            mainloop cycle.
            Key is event id, required for better event control.
        '''
        self.mainloop_active: bool = True
        '''
            Mainloop killswitch, which can be used while
            mainloop is activated to kill it
        '''
        self.last_mainloop_id = 1
        self.tick = 0
        # Limits maximum ticks per second
        self.MAXIMUM_TICKS = 1000
        # Adds unskippable delay (in s) between ticks
        self.TICK_THROTTLE = 0.001
        # Configuration is currently unused, added for future
        self.config: Config | None = configuration
        self.logger: Logger | None = logger

    def add_main_event(self, new_event: Callable[[], None]) -> int:
        '''
            Returns event id
        '''
        event_id = self.last_mainloop_id
        self.main_events[event_id] = new_event
        self.last_mainloop_id += 1
        return event_id

    def on_exit(self) -> None:
        '''
            Event, that specifies what should happen when
            mainloop was closed through Ctrl+C (KeyboardInterrupt)
        '''
        if self.logger:
            self.logger.add_sys_line("--------------------")
            self.logger.add_sys_line("Application was closed through user input.")
            self.logger.add_sys_line(f"Closed at {datetime.datetime.now().strftime('%H:%M:%S %d/%m/%y')}")
            self.logger.add_sys_line("Logger - OFFLINE")
        self.mainloop_active = False
        for e in self.on_exit_events: e()

    def mainloop(self) -> None:
        '''
            Runs loop of all events stored in self.main_events
            Should be ran only at the end of initializing every function,
            as it is practically "while True" 
            Can be killed if ran by setting it's mainloop_active to False
        '''
        if self.logger:
            self.logger.add_sys_line("Application - ONLINE")

        try:
            while self.mainloop_active:
                for e in self.main_events.values(): e()
                self.tick += 1
                # Throttling is deprecated
                # if self.tick % self.MAXIMUM_TICKS == 0:
                #     diff = time() - self.last
                #     if diff < 1:
                #         # It makes so loop doesn't repeat tens or hunderds
                #         # of thousands of times per single second to not 
                #         # take too much processor power resource
                #         sleep(1 - diff)
                #     self.last = time()
                sleep(self.TICK_THROTTLE)
            
        except KeyboardInterrupt: 
            self.on_exit()
        finally: 
            if self.logger: self.logger.add_sys_line("Application - OFFLINE")