########################################################################
# COMPONENT:
#    MESSAGES
# Author:
#    Br. Helfrich, Kyle Mueller, Ryan Lyman, Emily McGovern, Raquel Miller
# Summary: 
#    This class stores the notion of a collection of messages
########################################################################

from pyparsing import line

import control, message

##################################################
# MESSAGES
# The collection of high-tech messages
##################################################
class Messages:

    ##################################################
    # MESSAGES CONSTRUCTOR
    # Read a file to fill the messages
    ##################################################
    def __init__(self, filename):
        self._messages = []
        self._read_messages(filename)

    ##################################################
    # MESSAGES :: DISPLAY
    # Display the list of messages
    ################################################## 
    def display(self, user_level):
        for m in self._messages:
            if control.can_read(user_level, m.get_control()):
                m.display_properties()

    ##################################################
    # MESSAGES :: SHOW
    # Show a single message
    ################################################## 
    def show(self, id, user_level):
        for m in self._messages:
            if m.get_id() == id:
                if control.can_read(user_level, m.get_control()):
                    m.display_text()
                    return True
                else:
                    print("Access Denied: Clearance too low.")
                    return True
        return False

    ##################################################
    # MESSAGES :: UPDATE
    # Update a single message
    ################################################## 
    def update(self, id, text, user_level):
        for m in self._messages:
            if m.get_id() == id:
                if control.can_write(user_level, m.get_control()):
                    m.update_text(text)
                else:
                    print("Access Denied: Cannot write down.")

    ##################################################
    # MESSAGES :: REMOVE
    # Remove a single message
    ################################################## 
    def remove(self, id, user_level):
        for m in self._messages:
            if m.get_id() == id:
                if control.can_write(user_level, m.get_control()):
                    m.clear()
                else:
                    print("Access Denied: Cannot write down.")

    ##################################################
    # MESSAGES :: ADD
    # Add a new message
    ################################################## 
    def add(self, text, author, date, control_level):
        m = message.Message(text, author, date, control_level)
        self._messages.append(m)

    ##################################################
    # MESSAGES :: READ MESSAGES
    # Read messages from a file
    ################################################## 
    def _read_messages(self, filename):
        try:
            with open(filename, "r") as f:
                for line in f:
                    text_control, author, date, text = line.split('|')
                    # Convert string from file to numerical level
                    lvl = control.get_level_from_str(text_control.strip())
                    self.add(text.rstrip('\r\n'), author, date, lvl)

        except FileNotFoundError:
            print(f"ERROR! Unable to open file \"{filename}\"")
            return
