import csv

with open("students.csv", "r") as file:
    students = csv.DictReader(file)

    with open("results.csv", "w", newline="") as result_file:
        writer = csv.writer(result_file)

        writer.writerow(["Name", "Average", "Result"])

        for student in students:
            name = student["Name"]

            python = int(student["Python"])
            sql = int(student["SQL"])
            linux = int(student["Linux"])

            average = (python + sql + linux) / 3

            if python < 40 or sql < 40 or linux < 40:
                result = "FAIL"
            else:
                result = "PASS"

            writer.writerow([name, f"{average:.2f}", result])

print("Student Assessment Report Generated Successfully")