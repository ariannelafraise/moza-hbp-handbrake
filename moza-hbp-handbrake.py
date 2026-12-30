from evdev import InputDevice, UInput, ecodes

DEVICE_PATH = "/dev/input/by-id/usb-Gudsen_HBP_Handbrake_2F0036000D53585335393720-if02-event-joystick"

MIN_VALUE = 0
MAX_VALUE = 65535

KEY_TO_PRESS = ecodes.KEY_R

PRESS_THRESHOLD = 0.65
RELEASE_THRESHOLD = 0.55

device = InputDevice(DEVICE_PATH)

print("Creating virtual input device...")
ui = UInput(name="moza-handbrake-keyboard")

pressed = False

print(f"Listening to {device.name}...")

def press_keybind(ui):
    ui.write(ecodes.EV_KEY, ecodes.KEY_LEFTMETA, 1)
    ui.write(ecodes.EV_KEY, KEY_TO_PRESS, 1)
    ui.syn()

    ui.write(ecodes.EV_KEY, KEY_TO_PRESS, 0)
    ui.write(ecodes.EV_KEY, ecodes.KEY_LEFTMETA, 0)
    ui.syn()

try:
    triggered = False
    for event in device.read_loop():
        if event.type != ecodes.EV_ABS:
            continue

        value = (event.value - MIN_VALUE) / (MAX_VALUE - MIN_VALUE)

        if value >= PRESS_THRESHOLD and not triggered:
            press_keybind(ui)
            triggered = True

        elif value <= RELEASE_THRESHOLD:
            triggered = False
except KeyboardInterrupt:
    pass
finally:
    ui.close()
    device.close()
