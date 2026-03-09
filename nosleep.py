import ctypes
import time

# Windows API konstansok
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

def prevent_sleep():
    """Megakadályozza az alvó módot és a kijelző kikapcsolását"""
    ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
    )

def allow_sleep():
    """Visszaállítja az alapértelmezett alvási beállításokat"""
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)

if __name__ == "__main__":
    try:
        prevent_sleep()
        print("💡 A gép nem fog alvó módba menni, amíg ez a program fut.")
        print("Nyomj CTRL+C a kilépéshez.")
        while True:
            time.sleep(60)  # minden percben frissítjük az állapotot
    except KeyboardInterrupt:
        allow_sleep()
        print("\n✅ Alvó mód visszaengedve.")
