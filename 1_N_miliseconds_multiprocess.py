import multiprocessing
import time

def print_text(text, interval, stop_event):
    while not stop_event.is_set():
        print(text)
        time.sleep(interval)

if __name__ == '__main__':
    stop_event = multiprocessing.Event()
    t1 = multiprocessing.Process(target = print_text, args=("ALA", 0.1, stop_event))
    t2 = multiprocessing.Process(target = print_text, args = ("MA", 0.35, stop_event))
    t3 = multiprocessing.Process(target = print_text, args = ("KOTA", 0.66, stop_event))

    t1.start()
    t2.start()
    t3.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClosing processes")
        stop_event.set()
        t1.join(timeout=0.5)
        t2.join(timeout=0.5)
        t3.join(timeout=0.5)

