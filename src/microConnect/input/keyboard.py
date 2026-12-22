from typing import Callable
from ctypes import windll
from ..application.app import App
from .windows.virtual_keys import Key


class Keyboard:
    def __init__(self) -> None:
        # User32 is required for key listening
        self.user32 = windll.user32
        self.key_events: dict[int, dict[int, Callable[[bool], None]]] = {}
        # If value of the int (Virtual Key of a Key) is True, 
        # then it was last pressed
        self.key_states: dict[int, bool] = {}
        # Last used id for event on key
        self.key_event_id = 0
    
    def add_key_event(self, key: Key, event: Callable[[bool], None]) -> None:
        '''
            Adds event to specified key when it's state is changed
            (pressed or unpressed) which is passed as first arg in event

            Returns event_id
        '''
        if self.key_events.get(key):
            self.key_event_id += 1
            self.key_events[key][self.key_event_id] = event
        else:
            self.key_states[key] = False
            self.key_events[key] = {self.key_event_id: event}

    def remove_key_event(self, key: Key, event_id: int) -> bool:
        '''
            Removes event from key_events by specified key and event_id  
            If event_id is unknown, it still can be recovered from key_events

            Returns True if event was successfully deleted and False if event
            with such id/key doesn't exist
        '''
        if key not in self.key_events:
            return False
        if event_id not in self.key_events[key]:
            return False

        del self.key_events[key][event_id]
        if len(self.key_events[key]) == 0:
            del self.key_events[key]
            if key in self.key_states: 
                del self.key_states[key]
        return True

    def _listener_event(self) -> None:
        for key in self.key_events:
            pressed = bool(self.user32.GetAsyncKeyState(key) & 0x8000)
            if pressed and not self.key_states[key]:
                self.key_states[key] = True
                for e in self.key_events[key].values(): e(True)
            elif not pressed and self.key_states[key]:
                self.key_states[key] = False
                for e in self.key_events[key].values(): e(False)

    def start_listening(self, app: App) -> None:
        '''
            Adds this event to app's mainloop
        '''
        app.add_main_event(self._listener_event)