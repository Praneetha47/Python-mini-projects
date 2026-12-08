QUESTIONS = [
    {"q": "What does HTTP stand for?", "a": "hypertext transfer protocol"},
    {"q": "Which data structure uses LIFO?", "a": "stack"},
    {"q": "What keyword defines a function in Python?", "a": "def"},
]

if __name__ == "__main__":
    correct = 0
    for item in QUESTIONS:
        ans = input(item["q"] + " ").strip().lower()
        if ans == item["a"]:
            print("Correct!\n")
            correct += 1
        else:
            print(f"Wrong. Answer: {item['a']}\n")
    pct = (correct / len(QUESTIONS)) * 100
    print(f"Final Score: {correct}/{len(QUESTIONS)} ({pct:.0f}%)")
