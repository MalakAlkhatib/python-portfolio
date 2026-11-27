# ip_check.py

def is_valid_part(part):
    """Return True if part has only digits and is between 0 and 255."""
    if not part.isdigit():
        return False
    num = int(part)
    return 0 <= num <= 255


def ip_problem(address):
    """Return the first validation problem for an IPv4 address, or ''."""
    parts = address.split(".")
    if len(parts) - 1 != 3:
        return "it needs exactly 3 dots."

    for part in parts:
        if part == "":
            return "a part is empty."

    for part in parts:
        if not is_valid_part(part):
            return f"{part} is not a number from 0 to 255."

    return ""


def main():
    """Run interactive IPv4 address check."""
    addr = input("IPv4 address: ").strip()
    problem = ip_problem(addr)
    if problem == "":
        print(f"{addr} is valid.")
    else:
        print(f"Invalid: {problem}")


if __name__ == "__main__":
    main()
