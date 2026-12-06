"""
WEEKLY STUDY TIME TRACKER
A beginner-friendly, menu-driven Python project.

Required libraries:
    pip install numpy pandas matplotlib

Keep this file and study_log.csv in the same folder.
"""

import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"

DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


class StudySession:
    """Stores one study session."""

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes


def create_csv_if_needed():
    """Create the CSV file with column headings if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["day", "subject", "minutes"])


def load_sessions():
    """Read saved sessions. Handle a missing file clearly."""
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            sessions = []
            for row in reader:
                sessions.append(
                    StudySession(
                        int(row["day"]),
                        row["subject"],
                        int(row["minutes"])
                    )
                )
            return sessions
    except FileNotFoundError:
        print("\nNo CSV file was found yet.")
        print("A new file will be created when you add your first session.")
        return []
    except (ValueError, KeyError) as error:
        print("The CSV file contains invalid data:", error)
        return []


def add_session():
    """Take input, validate it, and append one session to the CSV file."""
    try:
        day = int(input("Enter day (1=Monday ... 7=Sunday): "))
        if day not in DAYS:
            print("Invalid day. Enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))
        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)
        create_csv_if_needed()

        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([session.day, session.subject, session.minutes])

        print("Study session saved successfully.")

    except ValueError:
        print("Invalid input. Day and minutes must be whole numbers.")
    except OSError as error:
        print("File error while saving the session:", error)


def view_sessions():
    """Display all records saved in the CSV file."""
    sessions = load_sessions()

    if not sessions:
        print("\nNo study sessions are saved.")
        return

    print("\nSAVED STUDY SESSIONS")
    print("-" * 48)
    print("{:<8} {:<20} {:>12}".format("Day", "Subject", "Minutes"))
    print("-" * 48)

    for session in sessions:
        print("{:<8} {:<20} {:>12}".format(
            DAYS[session.day], session.subject, session.minutes
        ))

    print("-" * 48)


def show_summary():
    """Use NumPy for statistics and Pandas for grouped totals."""
    try:
        data = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("\nCannot show summary: study_log.csv was not found.")
        return
    except pd.errors.EmptyDataError:
        print("\nThe CSV file is empty.")
        return

    if data.empty:
        print("\nNo study records are available for analysis.")
        return

    minutes_array = np.array(data["minutes"], dtype=int)

    total_time = np.sum(minutes_array)
    average_time = np.mean(minutes_array)
    longest_session = np.max(minutes_array)

    print("\nSTUDY TIME SUMMARY")
    print("Total study time       :", total_time, "minutes")
    print("Average per session   :", round(average_time, 2), "minutes")
    print("Longest study session :", longest_session, "minutes")

    print("\nTotal minutes by subject:")
    print(data.groupby("subject")["minutes"].sum().sort_values(ascending=False))

    print("\nTotal minutes by day:")
    day_totals = data.groupby("day")["minutes"].sum().reindex(range(1, 8), fill_value=0)
    day_totals.index = [DAYS[number] for number in day_totals.index]
    print(day_totals)


def display_charts():
    """Create a subject bar chart and a day-wise line chart."""
    try:
        data = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("\nCannot create charts: study_log.csv was not found.")
        return
    except pd.errors.EmptyDataError:
        print("\nThe CSV file is empty. No charts can be created.")
        return

    if data.empty:
        print("\nNo data is available to create charts.")
        return

    # Bar chart: total minutes for each subject
    subject_totals = data.groupby("subject")["minutes"].sum().sort_values(
        ascending=False
    )
    plt.figure(figsize=(8, 5))
    subject_totals.plot(kind="bar")
    plt.title("Total Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Total Minutes")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("subject_study_chart.png")
    plt.show()

    # Line chart: total minutes for each day, in Monday-to-Sunday order
    day_totals = data.groupby("day")["minutes"].sum().reindex(
        range(1, 8), fill_value=0
    )
    day_names = [DAYS[number] for number in day_totals.index]

    plt.figure(figsize=(8, 5))
    plt.plot(day_names, day_totals.values, marker="o")
    plt.title("Total Study Time by Day")
    plt.xlabel("Day of the Week")
    plt.ylabel("Total Minutes")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("day_study_chart.png")
    plt.show()

    print("Charts saved as subject_study_chart.png and day_study_chart.png.")


def show_menu():
    """Main menu. The loop continues until the user chooses Exit."""
    while True:
        print("\n========== WEEKLY STUDY TIME TRACKER ==========")
        print("1. Add a study session")
        print("2. View saved sessions")
        print("3. Show study summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    show_menu()
