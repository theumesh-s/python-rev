
from organiser import (
    validate_directory,
    preview_changes,
    organise_files,
    generate_report
)


def main():
    print("=" * 40)
    print("       AUTOMATED FILE ORGANISER")
    print("=" * 40)

    path = input("\nEnter directory path: ").strip().strip('"')

    if not validate_directory(path):
        print("Error: Invalid directory.")
        return

    try:
        changes = preview_changes(path)

    except OSError as error:
        print(f"Error: {error}")
        return

    if not changes:
        print("No files found.")
        return

    print(f"\nTotal files detected: {len(changes)}")

    print("\nProposed changes:\n")

    for filename, category in changes:
        print(f"{filename:<25} -> {category}/")

    choice = input("\nProceed? (y/n): ").strip().lower()

    if choice != "y":
        print("Organisation cancelled.")
        return

    results = organise_files(path, changes)

    generate_report(results)

    print("\nOrganisation process finished.")


if __name__ == "__main__":
    main()
