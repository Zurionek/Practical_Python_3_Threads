import time

texts_and_intervals = [("ALA", 0.1), ("MA", 0.35), ("KOTA", 0.66)]

def print_at_intervals(texts_and_intervals):
    next_prints = [(text, interval, time.time() + interval) for text, interval in texts_and_intervals]

    try:
        while True:
            now = time.time()
            for i, (text, interval, next_time) in enumerate(next_prints):
                if now >= next_time:
                    print(text)
                    next_prints[i] = (text, interval, now + interval)
            time.sleep(0.01)
    except KeyboardInterrupt:
        print("\nClosing program")

print_at_intervals(texts_and_intervals)
