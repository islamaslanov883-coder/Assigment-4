import os

class FileManager:
    def __init__(self, filename="students.csv", output_dir="output"):
        self.filename = filename
        self.output_dir = output_dir

    def check_file(self):
        print("Checking file...")
        if not os.path.exists(self.filename):
            print(f"Error: {self.filename} not found. Please download the file from LMS.")
            return False
        print(f"File found: {self.filename}")
        return True

    def create_output_folder(self):
        print("Checking output folder...")
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            print(f"Output folder created: {self.output_dir}/")
        else:
            print(f"Output folder already exists: {self.output_dir}/")
