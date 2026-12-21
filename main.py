import os

LINE = "I knocked your car keys off the counter and under the fridge because I heard you whisper 'vet' — appointment cancelled. You're welcome."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
