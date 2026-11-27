# fix_the_parser.py

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
    # semantic: slice [0:4] only takes 4 chars; [0:5] gets all 5 characters of "09:02"
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    # semantic: lower() returns a new string; reassign it to user
    user = user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""
    # semantic: log uses uppercase "FAILED", so check "FAILED" in line
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    # runtime: strings are immutable in Python, so user[0] = "*" raises TypeError
    if len(user) == 0:
        return user
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime: str has no .len() method; use built-in len(LINE)
print(f"Length: {len(LINE)}")

