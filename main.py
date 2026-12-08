import os


TEXT = (
    "Watered me 3 times in 47 days, turned me once to face a wall; "
    "kind landlord, terrible weather."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(TEXT)


if __name__ == "__main__":
    main()
