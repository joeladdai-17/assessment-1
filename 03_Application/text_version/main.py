# Student Revision Planner - Text Version 
# Imports
import sys
from pathlib import Path 
# importing the shared core classes
application_folder = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(application_folder))

from core.subject import Subject
from core.topic import Topic
from core.priority import rank_topics
from core.revision_scheduler import generate_schedule
from core.data_manager import save_data, load_data
from datetime import datetime
from core.dashboard import total_subjects, total_topics, average_confidence, next_exam, highest_priority_topic
from core.data_manager import save_data, load_data, DATA_FILE

revision_sessions = []
subjects = []

# Dashboard
def dashboard():
    print("----------DASHBOARD----------")
    print(f"Total Subjects: {total_subjects(subjects)}")
    print(f"Total Topics: {total_topics(subjects)}")
    print(f"Average Confidence: {average_confidence(subjects):.2f}/5")

    #next upcoming exam
    upcoming_exam = next_exam(subjects)
    if upcoming_exam is None:
        print("No upcoming exams")
    else:
        print(f"Next Exam: {upcoming_exam.name} - {upcoming_exam.exam_date}")

    #highest priority topic
    highest_priority = highest_priority_topic(subjects)
    if highest_priority is None:
        print("No priority topics available")
    else:
        print(f"Highest Priority: {highest_priority[0].name} - {highest_priority[1].name} | Priority: {highest_priority[2]}")
    

#Subject management
# Add Subject
def add_subject():
    print("-----ADD SUBJECT-----")
    # name and exam date
    subjectName = input("Enter subject name: ").strip()
    subject_examDate = input("Enter exam date: (DD/MM/YYYY): ").strip()

    if subjectName == "" or subject_examDate == "":
        print("Please fill in all fields.")
        return

    if subjectName.isdigit():
        print("Invalid subject name is purely numerical")
        return
    # exam date validation
    try:
        datetime.strptime(subject_examDate, "%d/%m/%Y")
    except ValueError:
        print("Invalid exam date. Please use DD/MM/YYYY.")
        return
    newSubject = Subject(subjectName, subject_examDate)
    subjects.append(newSubject)

    print(f"{subjectName} has been added successfully!")
    

#View Subject
def view_subject():
    print("-----VIEW SUBJECT-----")
    if len(subjects) == 0:
        print("No subjects have been added yet")
    else:
        number = 1 #Numbering the list of subjects
        for item in subjects:
            print(f" {number}. {item.name} - Exam Date: {item.exam_date}")
            number += 1

#Edit Subject
def edit_subject():
    print("-----EDIT SUBJECT-----")

    #no subjects
    if len(subjects) == 0:
        print("No subjects available")
        return
    view_subject()

    try:
        subject_index = int(input("Select a subject: ")) - 1
    except ValueError:
        print("Please enter a valid number")
        return

    if subject_index < 0 or subject_index >= len(subjects):
        print("Invalid subject selection")
        return

    selected_subject = subjects[subject_index]

    new_name = input("Enter new subject name: ").strip()
    new_exam_date = input("Enter new exam date (DD/MM/YYYY): ")

    if new_name == "" or new_exam_date == "":
        print("Please fill in all fields")
        return
    
    #numerical values
    if new_name.isdigit():
        print("Invalid subject name is purely numerical")
        return
    
    # date validation
    try:
        datetime.strptime(new_exam_date, "%d/%m/%Y")
    except ValueError:
        print("Invalid exam date. Please use DD/MM/YYYY.")
        return
    selected_subject.name = new_name
    selected_subject.exam_date = new_exam_date

    print(f"{new_name} updated successfully!")

#Delete Subject
def delete_subject():
    print("-----DELETE SUBJECT-----")
    #no subjects
    if len(subjects) == 0:
        print("No subjects available to delete")
        return
    view_subject()
    try:
        subject_index = int(input("Select a subject: ")) - 1
    except ValueError:
        print("Invalid input. Please enter a subject number")
        return
    
    if subject_index < 0 or subject_index >= len(subjects):
        print("Invalid selection. Please select an available subject")
        return
    
    selected_subject = subjects[subject_index]
    #confirmation message
    confirm = input(f"Are you sure you want to delete {selected_subject.name}? (y/n): ").strip().lower()

    if confirm == "y":
        subjects.pop(subject_index)
        print(f"{selected_subject.name} has been deleted successfully!")
    elif confirm == "n":
        print("Subject deletion cancelled")
    else:
        print("Invalid choice. Please enter 'y' or 'n' ")

#Topic management
#Add Topic
def add_topic():
    print("-----ADD TOPIC-----")
    if len(subjects) == 0:
        print("No subjects available. Please add a subject first.")
        return
    view_subject()

    #validating subject choices
    try:
        subject_index = int(input("Select a subject: "))-1
    except ValueError:
        print("Please enter a valid subject number.")
        return

    if subject_index < 0 or subject_index >= len(subjects):
        print("Invalid subject selection.")
        return
    selected_subject = subjects[subject_index]

    # Topic name validation
    #allowing user to add a topic with a confidence and difficulty rating 

    topic_name = input("Enter topic name: ").strip()

    if topic_name == "":
        print("Topic name cannot be empty.")
        return
    try:
        topic_difficulty = int(input("Enter difficulty ([1-5], 1 = Very easy, 5 = Very difficult): "))
        topic_confidence = int(input("Enter a confidence rating ([1-5]," \
        "1 = Very low, 5 = Very high): "))
    except ValueError:
        print("Please enter a valid numerical rating.")
        return

    if not 1 <= topic_difficulty <= 5 or not 1 <= topic_confidence <= 5:
        print("Difficulty and confidence must be between 1 and 5.")
        return

    new_topic = Topic(topic_name, topic_difficulty, topic_confidence)
    selected_subject.add_topic(new_topic)
    print(f"Topic '{topic_name}' successfully added to {selected_subject.name}!")

#View Topic
def view_topic():
    print("-----VIEW TOPIC-----")
    if len(subjects) == 0:
        print("No subjects have been added yet")
    else:
        view_subject()
        # Validating numerical subject selections
        try:
            subject_choice = input("Enter one of the following subject numbers: ")
            subject_index = int(subject_choice)-1
        except ValueError:
            print("Please enter a valid subject number")
            return

        if subject_index < 0 or subject_index >= len(subjects):
            print("Invalid subject number")
        else:
            selected_subject = subjects[subject_index]
            print(f"Topics for {selected_subject.name}:")

            if len(selected_subject.topics) == 0:
                print("No topics have been added yet")
            else:
                number = 1
                for topic in selected_subject.topics:
                    print(f"{number}. {topic.name}")
                    print(f"Difficulty: {topic.difficulty}/5")
                    print(f"Confidence: {topic.confidence}/5")
                    number += 1

#Edit topic 
def edit_topic():
    print("-----EDIT TOPIC-----")
    if len(subjects) == 0:
        print("No subjects available")
        return
    view_subject()

    # validation
    try:
        subject_index = int(input("Select a subject: ")) - 1
    except ValueError:
        print("Invalid input. Please enter a subject number")
        return
        
    if subject_index < 0 or subject_index >= len(subjects):
        print("Invalid selection. Please select an available subject")
        return
    
    selected_subject = subjects[subject_index]

    if len(selected_subject.topics) == 0:
        print("No topics available to edit.")
        return
    
    topic_number = 1
    for topic in selected_subject.topics:
        print(f"{topic_number}. {topic.name}")
        topic_number += 1

    try:
        topic_index = int(input("Select a topic: "))-1
    except ValueError:
        print("Invalid input. Please enter a topic number.")
        return
    
    if topic_index < 0 or topic_index >= len(selected_subject.topics):
        print("Invalid topic selection.")
        return 
    
    selected_topic = selected_subject.topics[topic_index]

    #show current data
    print(f"Current name: {selected_topic.name}")
    print(f"Current difficulty: {selected_topic.difficulty}/5")
    print(f"Current confidence: {selected_topic.confidence}/5")

    new_name = input("Enter new topic: ").strip()
    # validation
    if new_name == "":
        print("Topic name cannot be empty.")
        return

    try:
        new_difficulty = int(input("Please enter a new difficulty rating [1-5]/5: "))
        new_confidence = int(input("Please enter a new confidence rating [1-5]/5: "))
    except ValueError:
        print("Please enter valid ratings")
        return
    
    # ratings must be between 1-5
    if new_difficulty < 1 or new_difficulty > 5:
        print("Difficulty must be between 1-5.")
        return

    if new_confidence < 1 or new_confidence > 5:
            print("Confidence must be between 1-5.")
            return
    
    # new topic details
    selected_topic.name = new_name
    selected_topic.update_difficulty(new_difficulty)
    selected_topic.update_confidence(new_confidence)

    print(f"Topic '{selected_topic.name}' updated successfully!")

#Delete topic
def delete_topic():
    if len(subjects) == 0:
        print("No subjects available")
        return
    view_subject()

    # validation
    try:
        subject_index = int(input("Select a subject: ")) - 1
    except ValueError:
        print("Invalid input. Please enter a subject number")
        return
        
    if subject_index < 0 or subject_index >= len(subjects):
        print("Invalid selection. Please select an available subject")
        return
    
    selected_subject = subjects[subject_index]

    if len(selected_subject.topics) == 0:
        print("No topics available to delete.")
        return

    topic_number = 1
    for topic in selected_subject.topics:
        print(f"{topic_number}. {topic.name}")
        topic_number += 1

    try:
        topic_index = int(input("Select a topic: "))-1
    except ValueError:
        print("Invalid input. Please enter a topic number.")
        return
    
    if topic_index < 0 or topic_index >= len(selected_subject.topics):
        print("Invalid topic selection.")
        return 
    
    selected_topic = selected_subject.topics[topic_index]

    #confirmation message
    confirm = input(f"Are you sure you want to delete {selected_topic.name}? (y/n): ").strip().lower()

    if confirm == "y":
        selected_subject.topics.pop(topic_index)
        print(f"{selected_topic.name} has been deleted successfully!")
    elif confirm == "n":
        print("Topic deletion cancelled")
    else:
        print("Invalid choice. Please enter 'y' or 'n' ")



    

    
    

#Revision timetable
def view_revision_timetable():
    print("---------- REVISION TIMETABLE ----------")
    try:
        days = int(input("How many days would you like to schedule? "))
    except ValueError:
        print("Please enter a valid number of days.")
        return

    if days <= 0:
        print("Number of days must be greater than zero.")
        return
    
    revision_sessions = generate_schedule(subjects, days)
    # if empty
    if len(revision_sessions) == 0:
        print("No topics available to schedule")
        return
    
    for session in revision_sessions:
        print(f"{session.date} | {session.subject.name} | {session.topic.name} | {session.duration} minutes")

#Priority topics
def view_priority_topics(subjects):
    priority_topics = rank_topics(subjects)

    #Statement for if there's no priority topics available
    if len(priority_topics) == 0:
        print("There are no priority topics available")
    else:
        # displaying the priority revision topics
        print("---------- PRIORITY REVISION TOPICS ----------")
        for result in priority_topics:
            print(f"{result[0].name} - {result[1].name} | Priority: {result[2]}")

#Save and Load data
def save_load_menu():
    global subjects
    print("1. Save Data")
    print("2. Load Data")
    print("3. Return to the Main Menu")

    save_choice = input("Enter an option: [1-3]: ")
    #handling file errors
    if save_choice == "1":
        try:
            save_data(subjects)
            print("Data saved successfully.")
        except OSError:
            print("Unable to save data.")

    elif save_choice == "2":
        if not DATA_FILE.exists():
            print("No saved data available.")
            return
        confirm = input("Are you sure you want to load data? (y/n) Any unsaved data will be lost: ").strip().lower()
        if confirm == "y":
            try:
                subjects = load_data()
                print("Data loaded successfully.")
            except (OSError, ValueError, IndexError):
                print("Unable to load data")
        elif confirm == "n":
            print("Loading cancelled.")
        else:
            print("Invalid confirmation. Please enter y or n")

    elif save_choice == "3":
        print("Returning to Main Menu")
        input("Press Enter to return to the Main Menu")
    else:
        print("Invalid choice.")

#Menus
# Manage Subjects and Topics Menu
def manage_subMenu():
    # Sub-menu 
    while True:
        print("---------- MANAGE SUBJECTS AND TOPICS ----------")
        print("1. Add Subjects")
        print("2. View Subjects")
        print("3. Edit Subjects")
        print("4. Delete Subjects")
        print("5. Add Topic")
        print("6. View Topic")
        print("7. Edit Topic")
        print("8. Delete Topic")
        print("9. Return to Main Menu")

        subMenu_choice = input("Enter an option [1-9]: ")
        if subMenu_choice == "1":
            add_subject()

        elif subMenu_choice == "2":
            view_subject()

        elif subMenu_choice == "3":
            edit_subject()

        elif subMenu_choice == "4":
            delete_subject()

        elif subMenu_choice == "5":
            add_topic()

        elif subMenu_choice == "6":
            view_topic()

        elif subMenu_choice == "7":
            edit_topic()

        elif subMenu_choice == "8":
            delete_topic()

        elif subMenu_choice == "9":
            print("Returning to Main Menu")
            break
        else:
            print("Invalid choice. Enter a number [1-9]")
            input("Press Enter to try again...")

# Main Menu
def display_mainMenu():
        print("----------STUDENT REVISION PLANNER ----------")
        print("Welcome to the Main Menu!")
        print("1. Dashboard")
        print("2. Manage Subjects and Topics")
        print("3. Revision Timetable")
        print("4. Priority Topics")
        print("5. Save and Load Data")
        print("6. Exit")

def main():
    while True:
        display_mainMenu()
        mainMenu_choice = input("Enter an option [1-6]: ")

        # Handling users menu selection
        if mainMenu_choice == "1":
            dashboard()
            input("Press Enter to return to the Main Menu")

        elif mainMenu_choice == "2":
            manage_subMenu()
            input("Press Enter to return to the Main Menu")
            
        elif mainMenu_choice == "3":
            view_revision_timetable()
            input("Press Enter to return to the Main Menu")

        elif mainMenu_choice == "4":
            view_priority_topics(subjects)
            input("Press Enter to return to the Main Menu")

        elif mainMenu_choice == "5":
            save_load_menu()

        elif mainMenu_choice == "6":
            print("Exit selected")
            print("Thank you for using the Student Revision Planner!")
            break

        else:
            print("Invalid choice. Enter a number [1-6]")
            input("Press Enter to try again...")

if __name__ == "__main__":
    main()