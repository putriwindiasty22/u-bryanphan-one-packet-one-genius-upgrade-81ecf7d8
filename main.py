import os

SENTENCE = (
    "Whisk white miso and a knob of cold butter into the steaming broth until "
    "glossy and silk-smooth, then finish with spring onion, black pepper and "
    "a squeeze of lime."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"Characters: {len(SENTENCE)}")


if __name__ == "__main__":
    main()
