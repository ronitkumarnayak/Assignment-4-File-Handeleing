try:

    with open("sample.txt", "r", encoding="utf-8") as file:
        print("Reading file content:")

        # Print content line by line
        for line_number, line in enumerate(file, start=1):
            print(f"Line {line_number}: {line.strip()}")

except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")