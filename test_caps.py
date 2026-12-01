import ctypes, time

user32 = ctypes.windll.user32

prev_state = None

while True:
    
    state = user32.GetKeyState(0x14)

    actual_state = state & 1

    if actual_state != prev_state:
        if actual_state == 1:
            print("Caps Lock is ON")
        else:
            print("Caps Lock is OFF")
        prev_state = actual_state

    time.sleep(0.1)