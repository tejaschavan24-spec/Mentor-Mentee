import csv
import os

CSV_FILE = "mentees_data.csv"

# Headers: 10th, 12th, semesters (3 subjects each, up to 8), cultural, sports
HEADERS = ["Name", "Roll No", "10th Marks", "12th Marks", "Current Semester"]
for sem in range(1, 9):
    for sub in range(1, 4):
        HEADERS.append(f"Sem{sem}_Sub{sub}")
HEADERS.extend(["Cultural Activity", "Sports Played"])

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(HEADERS)


def calculate_progress(row):
    """Calculate semester percentages, overall progress %, and CGPA."""
    current_sem = int(row["Current Semester"])
    sem_percentages = []

    for sem in range(1, current_sem + 1):
        marks = [float(row[f"Sem{sem}_Sub{sub}"]) for sub in range(1, 4)]
        sem_percentage = sum(marks) / len(marks)
        sem_percentages.append(sem_percentage)

    overall_progress = sum(sem_percentages) / len(sem_percentages)  # 0-100%
    cgpa = overall_progress / 10  # CGPA out of 10

    return sem_percentages, round(overall_progress, 2), round(cgpa, 2)


def collect_mentee_data():
    print("\nEnter Mentee Details:")
    name = input("Name: ").strip()
    roll_no = input("Roll Number: ").strip()

    # Check if Roll Number already exists
    with open(CSV_FILE, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll_no:
                print(f"\n❌ Error: Roll Number {roll_no} already exists!")
                return  # Stop adding

    cultural = input("Cultural Activity you are involved in: ").strip()
    sports = input("Sports Played: ").strip()

    # Validate marks input
    while True:
        try:
            marks_10th = float(input("10th Marks (out of 100): "))
            marks_12th = float(input("12th Marks (out of 100): "))
            if 0 <= marks_10th <= 100 and 0 <= marks_12th <= 100:
                break
            else:
                print("Marks should be between 0 and 100. Try again.")
        except ValueError:
            print("Please enter valid numbers for marks.")

    # Current semester
    while True:
        try:
            current_sem = int(input("Which semester is the mentee currently in? (1-8): "))
            if 1 <= current_sem <= 8:
                break
            else:
                print("Semester must be between 1 and 8.")
        except ValueError:
            print("Enter a valid integer for semester.")

    # Collect semester-wise marks
    sem_marks = []
    for sem in range(1, current_sem + 1):
        print(f"\nEntering marks for Semester {sem}:")
        for sub in range(1, 4):
            while True:
                try:
                    mark = float(input(f"Subject {sub} marks (out of 100): "))
                    if 0 <= mark <= 100:
                        sem_marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Enter a valid number.")

    # Fill remaining semesters with empty strings
    total_sem_marks = 8 * 3
    while len(sem_marks) < total_sem_marks:
        sem_marks.append("")

    # Save to CSV
    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([name, roll_no, marks_10th, marks_12th, current_sem] + sem_marks + [cultural, sports])

    print(f"\n✅ Data for {name} saved successfully!")


def update_mentee_data():
    roll_no = input("\nEnter the Roll Number of the mentee to update: ").strip()
    updated_rows = []
    found = False

    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll_no:
                found = True
                print(f"\nUpdating details for {row['Name']} (Roll No: {roll_no})")

                row["Name"] = input(f"Name [{row['Name']}]: ") or row["Name"]
                row["10th Marks"] = input(f"10th Marks [{row['10th Marks']}]: ") or row["10th Marks"]
                row["12th Marks"] = input(f"12th Marks [{row['12th Marks']}]: ") or row["12th Marks"]
                row["Current Semester"] = input(f"Current Semester [{row['Current Semester']}]: ") or row[
                    "Current Semester"]

                # Update semester-wise marks
                current_sem = int(row["Current Semester"])
                for sem in range(1, current_sem + 1):
                    print(f"\nUpdating Semester {sem} marks:")
                    for sub in range(1, 4):
                        key = f"Sem{sem}_Sub{sub}"
                        new_mark = input(f"{key} [{row[key]}]: ")
                        if new_mark != "":
                            row[key] = new_mark

                row["Cultural Activity"] = input(f"Cultural Activity [{row['Cultural Activity']}]: ") or row[
                    "Cultural Activity"]
                row["Sports Played"] = input(f"Sports Played [{row['Sports Played']}]: ") or row["Sports Played"]

            updated_rows.append(row)

    if found:
        with open(CSV_FILE, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(updated_rows)
        print("\n✅ Mentee data updated successfully!")
    else:
        print("\n⚠️ Mentee not found.")


def delete_mentee():
    roll_no = input("\nEnter the Roll Number of the mentee to delete: ").strip()
    updated_rows = []
    found = False

    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll_no:
                found = True
                print(f"\n🗑️ Deleting mentee: {row['Name']} (Roll No: {roll_no})")
                continue
            updated_rows.append(row)

    if found:
        with open(CSV_FILE, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(updated_rows)
        print("\n✅ Mentee deleted successfully!")
    else:
        print("\n⚠️ Mentee not found.")


def view_mentee_by_rollno():
    roll_no = input("\nEnter the Roll Number of the mentee to view: ").strip()
    found = False

    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll_no:
                found = True
                sem_percentages, overall_progress, cgpa = calculate_progress(row)

                print(f"\n📌 Progress for {row['Name']} (Roll No: {roll_no})\n")

                # Semester-wise table
                print(f"{'Semester':<10} | {'Percentage':<10}")
                print("-" * 25)
                for i, perc in enumerate(sem_percentages, start=1):
                    print(f"{i:<10} | {perc:<10.2f}")
                print("-" * 25)

                # Overall progress and CGPA
                print(f"Overall Progress: {overall_progress:.2f}%")
                print(f"CGPA: {cgpa}/10\n")
                break

    if not found:
        print("\n⚠️ Mentee not found.")


def list_mentees():
    print("\n📋 Mentees Progress Summary:")
    with open(CSV_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        # Updated header to include Cultural and Sports
        print(f"{'Roll No':<10} | {'Name':<20} | {'Current Sem':<12} | {'Progress %':<10} | {'CGPA':<5} | {'Cultural':<15} | {'Sports':<15}")
        print("-" * 100)
        for row in reader:
            sem_percentages, overall_progress, cgpa = calculate_progress(row)
            print(
                f"{row['Roll No']:<10} | {row['Name']:<20} | {row['Current Semester']:<12} | {overall_progress:<10.2f} | {cgpa:<5} | {row['Cultural Activity']:<15} | {row['Sports Played']:<15}"
            )
        print("-" * 100)



def main():
    print("=== Mentor-Mentee Backend System ===")

    while True:
        role = input("Are you a Mentor or a Mentee? (Enter 'Mentor' or 'Mentee'): ").strip().lower()
        if role not in ['mentor', 'mentee']:
            print("Invalid role. Please enter 'Mentor' or 'Mentee'.")
            continue

        if role == 'mentor':
            while True:
                print("\nMentor Options:")
                print("1. Add Mentee Data")
                print("2. Update Mentee Data")
                print("3. List All Mentees (Progress Summary)")
                print("4. Delete Mentee")
                print("5. View Mentee Progress by Roll No")
                print("6. Exit")
                choice = input("Choose an option: ").strip()

                if choice == "1":
                    collect_mentee_data()
                elif choice == "2":
                    update_mentee_data()
                elif choice == "3":
                    list_mentees()
                elif choice == "4":
                    delete_mentee()
                elif choice == "5":
                    view_mentee_by_rollno()
                elif choice == "6":
                    print("Exiting program. Goodbye!")
                    break
                else:
                    print("Invalid option. Please choose again.")

        elif role == 'mentee':
            print("\nMentee Access - View Your Progress")
            view_mentee_by_rollno()
            break  # Exit after viewing
if __name__ == "__main__":
    main()
