# Stores translated subtitle lines for the desktop window.
# =============================================================================
#                              DATA STRUCTURES
# =============================================================================

import time
import threading

class SubtitleState:
    # Stores subtitle lines shared by the network and Tk UI threads.
    # --------------------------------------------------------------------------
    # Access to mutable line state is protected by a lock so producers and
    # consumers see complete line-list changes.
    # --------------------------------------------------------------------------

    def __init__(self, max_lines: int = 12):
        # Initializes the bounded, thread-safe subtitle line buffer.
        # ----------------------------------------------------------------------
        # @param max_lines: Preferred maximum number of retained subtitle lines.
        # @return: None.
        # ----------------------------------------------------------------------
        # retain line metadata so the UI can distinguish the newest content.
        self.display_lines = []
        # serialize access between the streaming and UI threads.
        self.lock = threading.Lock()
        # retain the configured display capacity for trimming.
        self.max_lines = max_lines
        # monotonic time of the first window refresh showing the latest addition.
        self._last_shown_at: float | None = None
    #end def


    def add(self, lines):
        # Appends formatted lines and marks them as the newest subtitle content.
        # ----------------------------------------------------------------------
        # @param lines: Formatted subtitle lines to append in display order.
        # @return: None.
        # ----------------------------------------------------------------------
        # ignore empty batches so they cannot restart the display timer.
        if not lines:
            return

        # update all line metadata atomically for the UI reader.
        with self.lock:
            # clear the newest marker before designating incoming lines as current.
            for l in self.display_lines: l['last'] = False

            # preserve creation time and newest-line styling for each addition.
            for line in lines: self.display_lines.append({'text':line, 'ts':time.time(), 'last':True})
            # start the idle interval when the window first renders these lines.
            self._last_shown_at = None
            print(self.display_lines)
    #end def


    def clear_old(self):
        # Trims retained subtitle lines to the configured display capacity.
        # ----------------------------------------------------------------------
        # @return: None.
        # ----------------------------------------------------------------------
        # perform trimming while holding the same lock used by readers and writers.
        with self.lock:
            # discard an older batch when the line limit is exceeded.
            if (len(self.display_lines) > self.max_lines):
                while (len(self.display_lines) >= 4): del self.display_lines[0]
        #end with
    #end def


    def clear(self):
        # Removes all retained subtitle lines.
        # ----------------------------------------------------------------------
        # @return: None.
        # ----------------------------------------------------------------------
        # replace the list atomically so readers never observe a partial clear.
        with self.lock:
            self.display_lines = []
    #end def


    def displayed_text(self):
        # Returns retained subtitle lines as a newline-delimited string.
        # ----------------------------------------------------------------------
        # @return: Subtitle text in display order.
        # ----------------------------------------------------------------------
        # trim before rendering so stale lines do not reach the UI.
        text = ''
        self.clear_old()
        with self.lock:
            for line in self.display_lines:
                text += line['text'] + "\n"
        print("display>", text);
        return text;
    #end def

    def lines(self, clear_after_seconds: float = 0.0):
        # Returns the lines for this window refresh and clears expired text.
        # ----------------------------------------------------------------------
        # @param clear_after_seconds: Seconds to keep idle text visible, or zero to keep it indefinitely.
        # @return: Snapshot of the subtitle lines in display order.
        # ----------------------------------------------------------------------
        # apply the usual line limit before taking the display snapshot.
        self.clear_old()
        with self.lock:
            # serialize expiry with incoming translations so a refresh cannot erase a new line.
            if self.display_lines and clear_after_seconds > 0:
                # use elapsed time so a wall-clock adjustment cannot change the timeout.
                now = time.monotonic()
                if self._last_shown_at is None:
                    self._last_shown_at = now
                elif now - self._last_shown_at >= clear_after_seconds:
                    self.display_lines.clear()
            return self.display_lines.copy()
    #end def

#end class


