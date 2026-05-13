import os


class FileManager:
    def __init__(self, filepath):
        self.filepath = filepath

    def check_file(self):
        if os.path.exists(self.filepath):
            print(f"File found: {self.filepath}")
        else:
            raise FileNotFoundError(f"File not found: {self.filepath}")

    def create_output_folder(self):
        if not os.path.exists("output"):
            os.makedirs("output")
            print("Output folder created.")
        else:
            print("Output folder already exists.")
