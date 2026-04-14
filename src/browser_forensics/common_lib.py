import sqlite3, platform, os

def fetch_db(db, command):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    cursor.execute(command)
    return cursor.fetchall()


def GetOSType():
    platform_type = platform.system()
    match platform_type:
        case "Darwin":
            return "osx"
        case _:
            return "windows"


def select_profile(profiles):
    """Given a list of (name, path) tuples, prompt the user to select one if multiple exist."""
    if not profiles:
        raise RuntimeError("No browser profiles found.")

    if len(profiles) == 1:
        return profiles[0][1]

    print("Multiple profiles found:")
    for i, (name, _) in enumerate(profiles):
        print(f"  [{i + 1}] {name}")

    while True:
        try:
            choice = int(input("Select profile: ")) - 1
            if 0 <= choice < len(profiles):
                return profiles[choice][1]
        except ValueError:
            pass
        print(f"Please enter a number between 1 and {len(profiles)}.")
