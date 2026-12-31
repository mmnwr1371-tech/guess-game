import random
import time

def choose_level():
    print("Choose difficulty:")
    print("1) Easy   (1-50, unlimited tries)")
    print("2) Medium (1-100, 10 tries)")
    print("3) Hard   (1-500, 8 tries)")
    choice = input("Level: ").strip()
    if choice == "1":
        return 50, None
    if choice == "3":
        return 500, 8
    return 100, 10

def play():
    print("=" * 32)
    print("        KHAMENHA - خمّنها")
    print("=" * 32)
    max_number, max_tries = choose_level()
    secret = random.randint(1, max_number)
    attempts = 0
    start = time.time()
    print(f"\nI picked a number between 1 and {max_number}. Good luck!")

    while True:
        if max_tries and attempts >= max_tries:
            print(f"\nGame over! The number was {secret}.")
            break
        raw = input("Your guess: ").strip()
        if not raw.isdigit():
            print("Please enter a number.")
            continue
        guess = int(raw)
        attempts += 1
        left = f" ({max_tries - attempts} tries left)" if max_tries else ""
        if guess < secret:
            print("Too low!" + left)
        elif guess > secret:
            print("Too high!" + left)
        else:
            seconds = round(time.time() - start)
            print(f"\nYou got it in {attempts} attempts and {seconds} seconds!")
            break

while True:
    play()
    again = input("\nPlay again? (y/n): ").strip().lower()
    if again != "y":
        print("Thanks for playing Khamenha!")
        break
