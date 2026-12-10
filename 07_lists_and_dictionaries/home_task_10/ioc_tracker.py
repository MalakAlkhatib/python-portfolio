# ioc_tracker.py
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of FAILED tuples from LOG."""
    result = []
    for event in LOG:
        if event[1] == "FAILED":
            result.append(event)
    return result


def count_by_ip(events):
    """Return a dictionary: IP -> number of events."""
    counts = {}
    for event in events:
        ip = event[3]
        if ip in counts:
            counts[ip] = counts[ip] + 1
        else:
            counts[ip] = 1
    return counts


def users_of(events):
    """Return the set of user names in events."""
    users = set()
    for event in events:
        users.add(event[2])
    return users


def group_by_user(events):
    """Return a dictionary: user -> list of IPs."""
    grouped = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in grouped:
            grouped[user] = []
        if ip not in grouped[user]:
            grouped[user].append(ip)
    for user in grouped:
        grouped[user] = sorted(grouped[user])
    return grouped


def top_ip(counts):
    """Return a tuple (ip, count) with sorted keys; on a tie, keep the first."""
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_count = counts[ip]
            best_ip = ip
    return (best_ip, best_count)


def show_summary():
    """Print summary counts and users with failures."""
    failed = failed_events()
    unique_ips = set()
    for event in LOG:
        unique_ips.add(event[3])

    print("Events:", len(LOG))
    print("Failed:", len(failed))
    print("Unique IPs:", len(unique_ips))
    print("Users with failures:", ", ".join(sorted(users_of(failed))))


def show_counts():
    """Print failures per IP with ALERT when >= ALERT_LIMIT, then Top."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")


def show_user(user):
    """Print one user's failures and IPs."""
    failed = failed_events()
    grouped = group_by_user(failed)
    target = user.lower()

    matched_user = None
    for u in grouped:
        if u.lower() == target:
            matched_user = u
            break

    if matched_user is None:
        print(f"No failures for {user}.")
        return

    fail_total = 0
    for event in failed:
        if event[2].lower() == target:
            fail_total = fail_total + 1

    ips_text = ", ".join(sorted(grouped[matched_user]))
    print(f"{user}: {fail_total} failures from {ips_text}")


def show_blocked():
    """Print block-listed IPs seen in LOG."""
    seen = set()
    for event in LOG:
        ip = event[3]
        if ip in BLOCKLIST:
            seen.add(ip)
    print("Block-listed IPs seen:", ", ".join(sorted(seen)))


def watch(ip):
    """Add ip to watchlist if not already watched, then show counts and watchlist."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        ip_counts = count_by_ip(failed_events())
        total = ip_counts.get(ip, 0)
        print(f"Watching {ip}: {total} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Print the main menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


def main():
    """Run the IOC Tracker menu loop."""
    show_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        if choice == "1":
            show_summary()
        elif choice == "2":
            show_counts()
        elif choice == "3":
            user = input("User: ").strip()
            show_user(user)
        elif choice == "4":
            show_blocked()
        elif choice == "5":
            ip = input("IP: ").strip()
            watch(ip)
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")


main()

