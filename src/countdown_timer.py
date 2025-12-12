import time

def to_int(prompt: str) -> int:
    while True:
        val = input(prompt).strip()
        try:
            i = int(val)
            if i < 0:
                print("Enter a non-negative integer.")
                continue
            return i
        except ValueError:
            print("Enter a valid integer.")

def format_time(seconds: int) -> str:
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02d}:{mins:02d}:{secs:02d}"

def countdown(total_seconds: int):
    try:
        while total_seconds > 0:
            print(f"\rTime remaining: {format_time(total_seconds)}", end="")
            time.sleep(1)
            total_seconds -= 1
        print("\rTime's up!               ")
    except KeyboardInterrupt:
        print("\nCountdown interrupted.")

def main():
    print("=== Countdown Timer ===")
    hours = to_int("Enter hours: ")
    minutes = to_int("Enter minutes: ")
    seconds = to_int("Enter seconds: ")

    total_seconds = hours*3600 + minutes*60 + seconds
    if total_seconds == 0:
        print("Duration cannot be zero!")
        return

    print(f"Starting countdown for {format_time(total_seconds)}...")
    countdown(total_seconds)

if __name__ == "__main__":
    main()
