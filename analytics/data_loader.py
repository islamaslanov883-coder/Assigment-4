import csv

class DataLoader:
    def __init__(self, filename="students.csv"):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = [row for row in reader]
            print(f"Total students: {len(self.students)}")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")

    def preview(self, n=5):
        if not self.students: return
        print(f"First {n} rows:-----------------------------")
        for row in self.students[:n]:
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | "
                  f"{row['country']} | GPA: {row['GPA']}")
        print("-----------------------------------------------------------")
