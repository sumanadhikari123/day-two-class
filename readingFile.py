class FileProcessor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.content = ""

    def read_file(self):
        """
        Reads the file using multiple encodings to avoid Unicode errors.
        Stores the content in self.content.
        """
        encodings = ["utf-8", "utf-8-sig", "latin-1"]

        for enc in encodings:
            try:
                with open(self.file_path, "r", encoding=enc) as file:
                    self.content = file.read()
                    return self.content
            except UnicodeDecodeError:
                continue

        raise ValueError("Unable to decode file using the available encodings.")

    def print_content(self):
        """
        Prints the content of the file.
        """
        if not self.content:
            self.read_file()
        print("\n===== FILE CONTENT =====\n")
        print(self.content)

    def count_asterisks(self):
        """
        Counts the number of '*' characters in the file content.
        """
        if not self.content:
            self.read_file()
        return self.content.count('*')



if __name__ == "__main__":
    # Update your file path here
    file_path = r"C:\Users\N I T R O 5\Downloads\demo_file.txt"

    processor = FileProcessor(file_path)

    # Read and print content
    processor.print_content()

    # Count '*' characters
    star_count = processor.count_asterisks()
    print("\n===== COUNT RESULTS =====")
    print(f"Total '*' characters found: {star_count}")
