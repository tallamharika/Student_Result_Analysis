import csv

topper = ""
highest_avg = 0

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = int(row['Maths']) + int(row['Python']) + int(row['DS'])
        avg = total / 3

        status = "Pass" if avg >= 40 else "Fail"

        print(f"{row['Name']} | Average: {avg:.2f} | {status}")

        if avg > highest_avg:
            highest_avg = avg
            topper = row['Name']

print("\nTopper:", topper)
