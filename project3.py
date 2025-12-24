import time

while True:
    user_input = input("Enter the timer duration in seconds: ")
    parts = user_input.split(":")

    if len(parts) != 3:
        print("Please enter time in format h:m:s")
        continue
    
    if not all(p.isdigit() for p in parts):
        print("Please enter only positive numbers")
        continue

    hours, minutes, seconds = map(int, parts)
    break

total = hours * 3600 + minutes * 60 + seconds

while total > 0:
    hrs = total // 3600
    mins = (total % 3600) // 60
    secs = total % 60
    print(f"{hrs:02d}:{mins:02d}:{secs:02d}")
    time.sleep(1)
    total -= 1

print("Time's up!")
