import random

CHOICES = ("rock", "paper", "scissors")
WIN_MAP = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

if __name__ == "__main__":
    score = {"user": 0, "cpu": 0}
    while True:
        user = input("Choose rock, paper, scissors (or 'quit'): ").lower().strip()
        if user == "quit":
            break
        if user not in CHOICES:
            continue
        cpu = random.choice(CHOICES)
        print(f"CPU chose: {cpu}")
        if user == cpu:
            print("Tie!")
        elif WIN_MAP[user] == cpu:
            print("You win this round!")
            score["user"] += 1
        else:
            print("CPU wins this round!")
            score["cpu"] += 1
        print(f"Score -> You: {score['user']} | CPU: {score['cpu']}\n")
