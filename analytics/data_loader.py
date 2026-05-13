import csv


class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.students = []

    def load(self):
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print(f"{len(self.students)} students loaded.")

        except Exception as e:
            print(f"Error loading CSV: {e}")

    def preview(self):
        print("Preview:")
        for student in self.students[:5]:
            print(student)