class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            valid_students = list(
                filter(
                    lambda s: s.get("final_exam_score", "").strip() != "",
                    self.students
                )
            )

            sorted_students = sorted(
                valid_students,
                key=lambda s: float(s["final_exam_score"]),
                reverse=True
            )

            top_10 = []

            for student in sorted_students[:10]:
                top_10.append({
                    "student_id": student.get("student_id", "N/A"),
                    "country": student.get("country", "N/A"),
                    "final_exam_score": float(student["final_exam_score"])
                })

            self.result = {
                "total_students": len(self.students),
                "top_10": top_10
            }

        except Exception as e:
            print(f"Analysis error: {e}")

    def print_results(self):
        print("=" * 40)
        print("TOP STUDENTS ANALYSIS REPORT")
        print("=" * 40)

        super().print_results()

        print("=" * 40)

    def __str__(self):
        return f"TopStudentsAnalyser: Top Students Analysis, {len(self.students)} students"
