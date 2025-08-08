#1 Multithreading
import threading
import time
import sys

stop_event = threading.Event() #flag to be able to abort the process

def print_text(text,interval):
    while not stop_event.is_set():
        print(text)
        time.sleep(interval)

t1 = threading.Thread(target=print_text,args = ("ALA", 0.1))
t2 = threading.Thread(target=print_text, args = ("MA", 0.35))
t3 = threading.Thread(target=print_text, args = ("KOTA", 0.66))

t1.start()
t2.start()
t3.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nClosing threads")
    stop_event.set()
    t1.join(timeout=0.5)
    t2.join(timeout=0.5)
    t3.join(timeout=0.5)
    sys.exit()