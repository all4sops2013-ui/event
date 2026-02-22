#event-any activity that occurs during the event loop that may cause the application to perform some sction such as pressing a key or mouse button.

from tkinter import *

window = Tk()

def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)

# Bind keypress event to handle_keypress()
window.bind("<key>", handle_keypress)

window.mainloop()

