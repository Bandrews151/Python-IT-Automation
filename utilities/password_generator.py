#!/usr/bin/env python3

"""
Secure Password Generator - Security Utility

Generates cryptographically secure random passwords using Python's
secrets module. Supports configurable password length and selectable
character categories, including uppercase letters, lowercase letters,
digits, and special characters.
"""

import argparse
import secrets
import string


def generate_password(length, use_uppercase=True, use_lowercase=True,
                      use_digits=True, use_symbols=True):
    """Generate a cryptographically secure random password."""

    character_sets = []

    if use_uppercase:
        character_sets.append(string.ascii_uppercase)

    if use_lowercase:
        character_sets.append(string.ascii_lowercase)

    if use_digits:
        character_sets.append(string.digits)

    if use_symbols:
        character_sets.append("!@#$%^&*()-_=+[]{};:,.?")

    if not character_sets:
        raise ValueError("At least one character category must be selected.")

    if length < len(character_sets):
        raise ValueError(
            f"Password length must be at least {len(character_sets)} "
            "to include every selected character category."
        )

    # Guarantee at least one character from each selected category.
    password_characters = [
        secrets.choice(characters)
        for characters in character_sets
    ]

    # Combine all selected character categories.
    all_characters = "".join(character_sets)

    # Fill the remaining password length.
    for _ in range(length - len(password_characters)):
        password_characters.append(secrets.choice(all_characters))

    # Randomize character positions.
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


def main():
    parser = argparse.ArgumentParser(
        description="Secure Password Generator - IT Utility"
    )

    parser.add_argument(
        "-l", "--length",
        type=int,
        default=16,
        help="Password length (default: 16)"
    )

    parser.add_argument(
        "--no-uppercase",
        action="store_true",
        help="Exclude uppercase letters"
    )

    parser.add_argument(
        "--no-lowercase",
        action="store_true",
        help="Exclude lowercase letters"
    )

    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Exclude numbers"
    )

    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Exclude special characters"
    )

    args = parser.parse_args()

    if args.length < 1:
        parser.error("Password length must be greater than zero.")

    try:
        password = generate_password(
            length=args.length,
            use_uppercase=not args.no_uppercase,
            use_lowercase=not args.no_lowercase,
            use_digits=not args.no_digits,
            use_symbols=not args.no_symbols
        )

    except ValueError as error:
        parser.error(str(error))

    print("\nSECURE PASSWORD GENERATOR")
    print("=" * 32)
    print(f"Generated password: {password}")
    print(f"Password length: {len(password)}")
    print("=" * 32)


if __name__ == "__main__":
    main()
