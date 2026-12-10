# ip_counter.py

def count_ips(ips):
    """Return a dictionary: IP -> how many times it appears."""
    counts = {}
    for ip in ips:
        if ip in counts:
            counts[ip] = counts[ip] + 1
        else:
            counts[ip] = 1
    return counts


def most_frequent(counts):
    """Return a tuple (ip, count) with sorted keys; on a tie, keep the first."""
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_count = counts[ip]
            best_ip = ip
    return (best_ip, best_count)


def main():
    """Ask for IP addresses and print counts and most frequent IP."""
    line = input("IP addresses: ").strip()
    if line == "":
        print("No addresses.")
        return

    ips = line.split()
    counts = count_ips(ips)

    print("Total:", len(ips))
    print("Unique:", len(counts))
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    top_ip, top_count = most_frequent(counts)
    print(f"Most frequent: {top_ip} ({top_count})")


main()
