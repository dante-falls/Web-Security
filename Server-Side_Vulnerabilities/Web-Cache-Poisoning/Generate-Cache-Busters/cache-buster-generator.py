import argparse
import secrets
import string


OUTPUT_FILE = "cache-busters.txt"
CHARACTERS = string.ascii_letters + string.digits
CACHE_BUSTER_LENGTH = 16


def generate_cache_busters(count):
    cache_busters = set()

    while len(cache_busters) < count:
        cache_busters.add(
            "".join(secrets.choice(CHARACTERS) for _ in range(CACHE_BUSTER_LENGTH))
        )

    return cache_busters


def main():
    parser = argparse.ArgumentParser(
        description="Generate unique alphanumeric cache busters."
    )

    parser.add_argument(
        "-n",
        "--number",
        type=int,
        required=True,
        help="Number of unique cache busters to generate",
    )

    args = parser.parse_args()

    if args.number <= 0:
        parser.error("The number of cache busters must be greater than 0.")

    cache_busters = generate_cache_busters(args.number)

    with open(OUTPUT_FILE, "w") as f:
        for cache_buster in cache_busters:
            f.write(cache_buster + "\n")

    print(f"Generated {len(cache_busters)} unique cache busters.")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
