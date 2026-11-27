# username_policy.py

MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return username stripped of whitespace and in lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return first character not a letter, digit, or '_', or ''."""
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""


def policy_problem(username):
    """Return the first policy violation for username, or ''."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return f"length must be {MIN_LENGTH} to {MAX_LENGTH}."

    if not username[0].isalpha():
        return "it must start with a letter."

    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."

    return ""


def main():
    """Run interactive username policy check."""
    raw = input("New username: ")
    user = clean(raw)
    problem = policy_problem(user)
    if problem == "":
        print(f"Accepted [{user}].")
    else:
        print(f"Rejected [{user}]: {problem}")


if __name__ == "__main__":
    main()

