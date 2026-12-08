
import hashlib
import json
import os
from datetime import datetime

# ==============================
# FILE INTEGRITY MONITOR
# ==============================

FILES = ["sample.txt", "important.txt", "notes.txt"]

HASH_FILE = "hashes.json"
LOG_FILE = "activity.log"


# Calculate SHA-256 hash
def calculate_hash(filename):

    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


# Save events in log file
def write_log(message):

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as file:
        file.write(f"[{current_time}] {message}\n")


# Display project header
def display_header():

    print("\n" + "=" * 55)
    print("          FILE INTEGRITY MONITOR")
    print("              Version 1.0")
    print("=" * 55)

    print("Security Tool  : File Integrity Monitoring")
    print("Algorithm      : SHA-256")
    print("Scan Date      :", datetime.now().strftime("%d-%m-%Y"))
    print("Scan Time      :", datetime.now().strftime("%H:%M:%S"))

    print("=" * 55)


# Main function
def main():

    display_header()

    # Create baseline
    if not os.path.exists(HASH_FILE) or os.path.getsize(HASH_FILE) == 0:

        baseline = {}

        for filename in FILES:

            if os.path.exists(filename):
                baseline[filename] = calculate_hash(filename)

        with open(HASH_FILE, "w") as file:
            json.dump(baseline, file, indent=4)

        print("\nBASELINE CREATED SUCCESSFULLY!")
        print("Run the program again to scan files.")

        write_log("Baseline created successfully.")
        return

    # Load baseline
    try:

        with open(HASH_FILE, "r") as file:
            baseline = json.load(file)

        if not isinstance(baseline, dict):
            raise ValueError("Invalid baseline format")

    except (json.JSONDecodeError, OSError, ValueError):

        print("\nERROR: Unable to read valid baseline.")
        write_log("ERROR: Unable to read valid baseline.")
        return

    # Scan files
    safe_count = 0
    warning_count = 0
    missing_count = 0

    print("\nSTARTING SECURITY SCAN...\n")

    for filename in FILES:

        if not os.path.exists(filename):

            print(f"[MISSING] {filename}")
            write_log(f"MISSING FILE: {filename}")
            missing_count += 1
            continue

        try:
            current_hash = calculate_hash(filename)

        except OSError:

            print(f"[ERROR] Cannot read {filename}")
            write_log(f"READ ERROR: {filename}")
            continue

        original_hash = baseline.get(filename)

        if original_hash is None:

            print(f"[NEW FILE] {filename}")
            write_log(f"NEW FILE DETECTED: {filename}")
            warning_count += 1

        elif current_hash == original_hash:

            print(f"[SAFE] {filename}")
            safe_count += 1

        else:

            print(f"[WARNING] {filename} - Modified!")
            write_log(f"MODIFICATION DETECTED: {filename}")
            warning_count += 1

    # Scan summary
    print("\n" + "=" * 55)
    print("                 SCAN SUMMARY")
    print("=" * 55)

    print("Total Files     :", len(FILES))
    print("Safe Files      :", safe_count)
    print("Modified/New    :", warning_count)
    print("Missing Files   :", missing_count)

    print("=" * 55)

    if warning_count > 0 or missing_count > 0:

        print("SECURITY STATUS : WARNING")
        print("ALERT           : File integrity issues detected!")

        write_log("SECURITY ALERT: File integrity issues detected.")

    else:

        print("SECURITY STATUS : SAFE")
        print("MESSAGE         : All monitored files match baseline.")

        write_log("All monitored files match their baseline.")

    print("=" * 55)
    print("              SCAN COMPLETED")
    print("=" * 55)

    write_log("Scan completed.")


if __name__ == "__main__":
    main()
