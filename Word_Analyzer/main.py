
from analyser import (
    read_file,
    generate_report,
    search_word,
    export_report
)


def main():

    print("=" * 40)
    print("     TEXT & MANUSCRIPT ANALYSER")
    print("=" * 40)

    while True:

        filepath = input("\nEnter file path: ").strip()

        try:
            text = read_file(filepath)

            if not text.strip():
                print("Error: File is empty.")
                continue

        except FileNotFoundError:
            print("Error: File not found.")
            continue

        except PermissionError:
            print("Error: Permission denied.")
            continue

        except UnicodeDecodeError:
            print("Error: Unable to decode file.")
            continue

        except OSError as error:
            print(f"Error: {error}")
            continue

        print("\nFile successfully loaded.")

        report = generate_report(text)
        print(report)

        while True:

            print("\n1. Search a word")
            print("2. Export report")
            print("3. Analyse another file")
            print("4. Exit")

            choice = input("\nEnter choice: ")

            if choice == "1":

                word = input("Enter word: ").strip()

                frequency = search_word(text, word)

                print(f"'{word}' occurs {frequency} times.")

            elif choice == "2":

                try:
                    export_report(report)
                    print("Report saved to report.txt")

                except OSError as error:
                    print(f"Unable to export report: {error}")

            elif choice == "3":
                break

            elif choice == "4":
                print("Exiting application...")
                return

            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    '''
    This statement ensures that the main() function runs only when the Python file is executed directly, not when it is imported into another file.
    __name__ is a special variable that Python automatically creates for every module (Python file).

    Its value depends on how the file is used.
    How the file is used	     Value of __name__
    Executed directly	         """__main__"""
    Imported into another file	 Name of the module

    Python automatically assigns "__main__" to __name__.

    Therefore, the condition becomes:

    The condition is True, so main() is executed.

    __name__ == "__main__" essentially asks Python, "Is this the file being executed directly?"
    '''
    main()

