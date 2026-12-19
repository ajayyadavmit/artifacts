import json
import random
import secrets
import string
from datetime import datetime, timezone
from pathlib import Path


def generate_password(length=16):
    if length < 8:
        raise ValueError("Password length must be at least 8 characters")

    characters = string.ascii_letters + string.digits + "@#$%&*!?"
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("@#$%&*!?"),
    ]
    password.extend(secrets.choice(characters) for _ in range(length - len(password)))

    # Shuffling prevents the required character types from having fixed positions.
    random.SystemRandom().shuffle(password)
    return "".join(password)


def main():
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    random_numbers = [random.SystemRandom().randint(1000, 9999) for _ in range(10)]
    passwords = [generate_password() for _ in range(5)]

    result = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "random_numbers": random_numbers,
        "passwords": passwords,
    }

    txt_path = output_dir / "random_password.txt"
    with txt_path.open("w", encoding="utf-8") as file:
        file.write("RANDOM NUMBER AND PASSWORD GENERATION\n")
        file.write("====================================\n")
        file.write(f"Generated (UTC): {result['generated_at_utc']}\n\n")
        file.write("Random Numbers:\n")
        for number in random_numbers:
            file.write(f"- {number}\n")
        file.write("\nGenerated Passwords:\n")
        for password in passwords:
            file.write(f"- {password}\n")

    json_path = output_dir / "random_password.json"
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)
        file.write("\n")

    log_path = output_dir / "random_password.log"
    with log_path.open("w", encoding="utf-8") as file:
        file.write("Random number and password generation completed successfully.\n")
        file.write(f"Generated {len(random_numbers)} random numbers.\n")
        file.write(f"Generated {len(passwords)} passwords.\n")

    print("Random number and password generation completed!")
    print(f"Generated files: {txt_path}, {json_path}, {log_path}")


if __name__ == "__main__":
    main()
