# fix_the_accounts.py
EVENTS = [
    ("sara", "OK"),
    ("admin", "FAILED"),
    ("root", "FAILED"),
    ("admin", "FAILED"),
    ("sara", "FAILED"),
    ("admin", "OK"),
    ("omar", "OK"),
]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    # semantic: the dictionary must start before the loop so counts are not reset every iteration
    counts = {}
    for user, status in events:
        if status == "FAILED":
            # runtime: user may not be in counts yet on the first failure, causing KeyError
            if user in counts:
                counts[user] = counts[user] + 1
            else:
                counts[user] = 1
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
        # semantic: use >= because the requirement is at least limit failures
        if counts[user] >= limit:
            locked.append(user)
    # semantic: list.sort() mutates in place and returns None, so use sorted()
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""
    # semantic: event[0] is the user name, event[1] is the status
    users = set()
    for event in events:
        users.add(event[0])
    return users


def main():
    """Run the account failure report."""
    counts = count_failures(EVENTS)
    for user in sorted(counts):
        print(f"{user}: {counts[user]} failed")
    print("Locked:", ", ".join(locked_users(counts)))
    users = all_users(EVENTS)
    print("Users:", len(users))
    # semantic: subtract failed users from all users in events, not from failed users only
    never_failed = sorted(users - set(counts.keys()))
    print("Never failed:", ", ".join(never_failed))


main()

