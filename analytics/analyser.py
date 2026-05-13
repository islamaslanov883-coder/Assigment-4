class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"

class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        low_sleep_gpas = []
        high_sleep_gpas = []

        for s in self.students:
            try:
                sleep = float(s['sleep_hours'])
                gpa = float(s['GPA'])
                if sleep < 6:
                    low_sleep_gpas.append(gpa)
                else:
                    high_sleep_gpas.append(gpa)
            except (ValueError, KeyError):
                continue

        avg_low = round(sum(low_sleep_gpas) / len(low_sleep_gpas), 2) if low_sleep_gpas else 0
        avg_high = round(sum(high_sleep_gpas) / len(high_sleep_gpas), 2) if high_sleep_gpas else 0
        diff = round(abs(avg_high - avg_low), 2)

        self.result = {
            "total_students": len(low_sleep_gpas) + len(high_sleep_gpas),
            "low_sleep": {"students": len(low_sleep_gpas), "avg_gpa": avg_low},
            "high_sleep": {"students": len(high_sleep_gpas), "avg_gpa": avg_high},
            "gpa_difference": diff
        }

    def print_results(self):
        print("==============================")
        print("SLEEP VS GPA ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return f"SleepAnalyser: Sleep vs GPA Analysis, {len(self.students)} students"

class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = []
        for s in self.students:
            try:
                gpas.append(float(s['GPA']))
            except (ValueError, KeyError):
                continue
        
        avg_gpa = round(sum(gpas) / len(gpas), 2) if gpas else 0
        self.result = {
            "total_students": len(gpas),
            "average_gpa": avg_gpa,
            "max_gpa": max(gpas) if gpas else 0,
            "min_gpa": min(gpas) if gpas else 0
        }

    def print_results(self):
        print("==============================")
        print("GENERAL GPA ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"
