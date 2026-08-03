RED = "\033[31m"
RESET = "\033[0m"

def print_line_lengths(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line_length = len(line.rstrip().lstrip())
                text = f"Line {line_number}: {line_length} characters"

                if line_length % 2 == 0:
                    print(f"{RED}{text}{RESET}")
                else:
                    print(text)

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except OSError as e:
        print(f"Error reading file: {e}")


if __name__ == "__main__":
    filename = "datasektionen copy.txt"
    print(f"Reading lens of file: {filename}")
    print_line_lengths(filename)