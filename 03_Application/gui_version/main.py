# GenAI Acknowledgement:
# I acknowledge the use of Claude (Sonnet 5.5, Anthrophic, https://claude.ai)
# to review a draft of my work and provide feedback on code structure and readability.
# GUI Version
# Importing modules
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from tkinter import messagebox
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
from core.data_manager import DATA_FILE
from core.dashboard import total_subjects, total_topics, average_confidence, next_exam, highest_priority_topic

subjects = []

#colours
sidebar_colour = "#17263C"
background_colour = "#F1F5F9"
card_colour = "#FFFFFF"
primary_colour = "#2563EB"
text_colour = "#17263C"
second_colour = "#64748B"
delete_colour = "#DC2626"

# Windows and frames
root = tk.Tk()
root.title("Student Revision Planner")
root.geometry("1100x700")
root.configure(bg=background_colour)

# shared tables for the revision timetable and priority topic pages
style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview", font=("Segoe UI", 11), rowheight=30, background=card_colour, 
                    foreground=text_colour,fieldbackground=card_colour)
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background=sidebar_colour, foreground=card_colour)

sidebar_frame = tk.Frame(root, bg=sidebar_colour, width=220)
sidebar_frame.grid(row=0, column=0, sticky="ns")
sidebar_frame.grid_rowconfigure(6, weight=1)

content_frame = tk.Frame(root, bg=background_colour)
content_frame.grid(row=0, column=1, sticky="nsew")

root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

# GUI Functions
# clears the content area
def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()

#labels for when subjects are empty
def show_no_subjects():
    no_subjects_label = tk.Label(content_frame,text="No subjects added yet",font=("Segoe UI", 14, "bold"), bg=background_colour, fg=text_colour)
    no_subjects_label.grid(row=2, column=0, columnspan=2, padx=30, pady=(20, 5), sticky="w")
    
    no_subjects_info = tk.Label(content_frame,text="Add a subject through the Subjects & Topics menu to get started",
                               font=("Segoe UI", 12), bg=background_colour, fg=second_colour)
    no_subjects_info.grid(row=3, column=0, columnspan=2, padx=30, pady=5, sticky="w")


# displaying dashboard
def show_dashboard():
    clear_content()
    content_frame.grid_columnconfigure(0, weight=1)
    content_frame.grid_columnconfigure(1, weight=1)
    content_frame.grid_columnconfigure(2, weight=1)

    dashboard_label = tk.Label(content_frame,text="Dashboard",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    dashboard_label.grid(row=0, column=0, columnspan=3, padx=30, pady=(25, 5), sticky="w")

    welcome_label = tk.Label(content_frame,text="Welcome to Student Revision Planner",font=("Segoe UI", 12, "bold"),bg=background_colour,fg=second_colour)
    welcome_label.grid(row=1, column=0, columnspan=3, padx=30, pady=(0, 20), stick="w")

    # dashboard functions
    subject_count = total_subjects(subjects)
    topic_count = total_topics(subjects)
    avg_confidence = average_confidence(subjects)
    upcoming_exam = next_exam(subjects)
    priority_topic = highest_priority_topic(subjects)

    # frames 
    subject_frame = tk.Frame(content_frame, bg=card_colour)
    subject_frame.grid(row=2, column=0, columnspan=1,padx=10, pady=10, sticky="nsew")

    topic_frame = tk.Frame(content_frame, bg=card_colour)
    topic_frame.grid(row=2, column=1, columnspan=1, padx=10, pady=10, sticky="nsew")

    confidence_frame = tk.Frame(content_frame, bg=card_colour)
    confidence_frame.grid(row=2, column=2, columnspan=1, padx=10, pady=10, sticky="nsew")

    exam_frame = tk.Frame(content_frame, bg=card_colour)
    exam_frame.grid(row=3, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

    priority_frame = tk.Frame(content_frame, bg=card_colour)
    priority_frame.grid(row=4, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

    # labels
    subject_label = tk.Label(subject_frame, text="Total Subjects", font=("Segoe UI", 12, "bold"),bg=card_colour, fg=second_colour)
    subject_label.grid(row=0, column=0, padx=15, pady=10)

    subject_count_label = tk.Label(subject_frame, text=subject_count, font=("Segoe UI", 28, "bold"),bg=card_colour, fg=text_colour)
    subject_count_label.grid(row=1, column=0, padx=15, pady=10)

    topic_label = tk.Label(topic_frame, text="Total Topics", font=("Segoe UI", 12, "bold"),bg=card_colour, fg=second_colour)
    topic_label.grid(row=0, column=0, padx=15, pady=10)

    topic_count_label = tk.Label(topic_frame, text=topic_count,font=("Segoe UI", 28, "bold"),bg=card_colour, fg=text_colour)
    topic_count_label.grid(row=1, column=0, padx=15, pady=10)

    confidence_label = tk.Label(confidence_frame, text="Average Confidence", font=("Segoe UI", 12, "bold"),bg=card_colour, fg=second_colour)
    confidence_label.grid(row=0, column=0, padx=15, pady=10)

    avg_confidence_label = tk.Label(confidence_frame,text=f"{avg_confidence:.2f}/5",font=("Segoe UI", 28, "bold"),bg=card_colour, fg=text_colour)
    avg_confidence_label.grid(row=1, column=0, padx=15, pady=10)

    exam_label = tk.Label(exam_frame, text="Next Upcoming Exam", font=("Segoe UI", 14, "bold"),bg=card_colour, fg=text_colour)
    exam_label.grid(row=0, column=0, padx=15, pady=10, sticky="w")

    if upcoming_exam is None:
        exam_text = "No upcoming exams"
    else:
        exam_text = f"{upcoming_exam.name} - {upcoming_exam.exam_date}"

    next_exam_label = tk.Label(exam_frame, text=exam_text,font=("Segoe UI", 12),bg=card_colour, fg=text_colour)
    next_exam_label.grid(row=1, column=0, padx=15, pady=10, sticky="w")

    priority_label = tk.Label(priority_frame, text="Highest Priority Topic",font=("Segoe UI", 14, "bold"),bg=card_colour, fg=text_colour)
    priority_label.grid(row=0, column=0, padx=15, pady=10, sticky="w")

    if priority_topic is None:
        priority_text = "No priority topics available"
    else:
        priority_text = f"{priority_topic[0].name} - {priority_topic[1].name} | Priority: {priority_topic[2]}"

    highest_priority_label = tk.Label(priority_frame, text=priority_text, font=("Segoe UI", 12),bg=card_colour, fg=primary_colour)
    highest_priority_label.grid(row=1, column=0, padx=15, pady=10, sticky="w")
    
# displaying subjects & topics window
def show_subjects_topics():
    clear_content()
    subject_topics_label = tk.Label(content_frame,text="Subjects & Topics",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    subject_topics_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky= "w")

    subject_topics_subtitle = tk.Label(content_frame,text="Manage your subjects and revision topics",font=("Segoe UI", 12, "bold"),
                                    bg=background_colour, fg=second_colour)
    subject_topics_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    # frames for buttons
    buttons_frame = tk.Frame(content_frame, bg="#F1F5F9")
    buttons_frame.grid(row=2, column=0, columnspan=2, padx=30, pady=10, sticky="ew")
    
    # creating add subject button 
    tk.Button(buttons_frame, text="Add Subject", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command= show_add_subject_form, 
              width=25, height=2).grid(row=0, column=0, padx=20, pady=10)

    # creating view subject button 
    tk.Button(buttons_frame, text="View Subjects", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command= show_view_subjects, 
              width=25, height=2).grid(row=1, column=0, padx=20, pady=10)

    # creating edit subject button 
    tk.Button(buttons_frame, text="Edit Subjects", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command= show_edit_subject_form, 
              width=25, height=2).grid(row=2, column=0, padx=20, pady=10)

    # creating delete subject button
    tk.Button(buttons_frame, text="Delete Subject", font=("Segoe UI", 11, "bold"),
              bg=delete_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command=show_delete_subject_form, 
              width=25, height=2).grid(row=3,column=0, padx=20, pady=10)
    
    # creating add topic button 
    tk.Button(buttons_frame, text="Add Topic", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command=show_add_topic_form, 
              width=25, height=2).grid(row=0, column=1, padx=20, pady=10)

    # creating view topic button
    tk.Button(buttons_frame, text="View Topics", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command=show_view_topic_form, 
              width=25, height=2).grid(row=1, column=1, padx=20, pady=10)

    #creating edit topic button 
    tk.Button(buttons_frame, text="Edit Topics", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command=show_edit_topic_form, 
              width=25, height=2).grid(row=2, column=1, padx=20, pady=10)

    #creating delete topic button 
    tk.Button(buttons_frame, text="Delete Topic", font=("Segoe UI", 11, "bold"),
              bg=delete_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour,
               activeforeground=card_colour, command=show_delete_topic_form, 
              width=25, height=2).grid(row=3, column=1, padx=20, pady=10)

   
# add subject form
def show_add_subject_form():
    clear_content()
    add_subject_label = tk.Label(content_frame,text="Add Subject",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    add_subject_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    # subtitle
    add_subject_subtitle = tk.Label(content_frame,text="Add a new subject and its upcoming exam date",font=("Segoe UI", 12, "bold"),
                           bg=background_colour, fg=second_colour)
    add_subject_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    # subject name
    subject_name_label = tk.Label(content_frame,text="Subject Name:",font=("Segoe UI", 11, "bold"),
                         bg=background_colour, fg=text_colour)
    subject_name_label.grid(row=2, column=0, padx=30, pady=12, sticky="w")

    # entry box
    subject_name_entry = tk.Entry(content_frame,font=("Segoe UI", 12),
                                  bg=card_colour, fg=text_colour, width=30)
    subject_name_entry.grid(row=2, column=1, padx=10, pady=12, sticky="w", ipady=5)

    # exam date 
    exam_date_label = tk.Label(content_frame,text="Exam Date (DD/MM/YYYY):", font=("Segoe UI", 11, "bold"),
                      bg=background_colour, fg=text_colour)
    exam_date_label.grid(row=3, column=0, padx=30, pady=12, sticky="w")

    exam_date_entry = tk.Entry(content_frame,font=("Segoe UI", 12),
                                  bg=card_colour, fg=text_colour, width=30)
    exam_date_entry.grid(row=3, column=1, padx=10, pady=12,  sticky="w", ipady=5)

# add subject
    def save_subject():
        name = subject_name_entry.get().strip()
        exam_date = exam_date_entry.get().strip()

        if name == "" or exam_date == "":
            messagebox.showerror("Error", "Please fill in all fields")
            return

        if name.isdigit():
            messagebox.showerror("Error", "Invalid subject name is purely numerical")
            return

        try:
            datetime.strptime(exam_date, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid date")
            return

        newSubject = Subject(name, exam_date)
        subjects.append(newSubject)
        messagebox.showinfo("Success", f"{name} added successfully!")

    tk.Button(content_frame,text="Save Subject",font=("Segoe UI", 11, "bold"), bg=primary_colour, fg=card_colour, relief="flat",
              activebackground=sidebar_colour, activeforeground=card_colour,command=save_subject, 
              width=20, height=2).grid(row=4, column=0, columnspan=2, padx=30, pady=20, sticky="w")

def show_view_subjects():
    clear_content()

    view_subject_label = tk.Label(content_frame,text="View Subjects",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    view_subject_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    view_subject_subtitle = tk.Label(content_frame,text="View your subjects and upcoming exam dates",font=("Segoe UI", 12, "bold"),
                                   bg=background_colour, fg=second_colour)
    view_subject_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    if len(subjects) == 0:
        show_no_subjects()
        return
    # column headings
    subject_heading = tk.Label(content_frame, text="Subject Name",font=("Segoe UI", 12, "bold"),bg=sidebar_colour, fg=card_colour)
    subject_heading.grid(row=2, column=0, padx=(30,2), pady=(10,2), ipady=10, sticky="ew")

    exam_heading = tk.Label(content_frame, text="Exam Date",font=("Segoe UI", 12, "bold"),bg=sidebar_colour, fg=card_colour)
    exam_heading.grid(row=2, column=1, padx=(2, 30), pady=(10,2), ipady=10, sticky="ew")
    
    row_number = 3

    for subject in subjects:
        subject_name_label = tk.Label(content_frame,text=subject.name,font=("Segoe UI", 12),
                             bg=card_colour, fg=text_colour)
        subject_name_label.grid(row=row_number, column=0, padx=(30,2), pady=2, ipady=10, sticky="ew")

        exam_date_label = tk.Label(content_frame,text=subject.exam_date,font=("Segoe UI", 12),
                          bg=card_colour, fg=text_colour)
        exam_date_label.grid(row=row_number, column=1, padx=(2,30), pady=2, ipady=10, sticky="ew")

        row_number += 1

def show_edit_subject_form():
    clear_content()
    edit_subject_label = tk.Label(content_frame,text="Edit Subject",font=("Segoe UI", 24, "bold"),
                         bg=background_colour, fg=text_colour)
    edit_subject_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    #subtitle
    edit_subject_subtitle = tk.Label(content_frame,text="Update the name or exam date of an existing subject",
                            font=("Segoe UI", 12, "bold"), bg=background_colour, fg=second_colour)
    edit_subject_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0, 20), sticky="w")

    if len(subjects) == 0:
        show_no_subjects()
        return
    
    subject_names = []

    for subject in subjects:
        subject_names.append(subject.name)
    #Select subject label
    select_subject_label = tk.Label(content_frame,text="Select Subject:",font=("Segoe UI", 11, "bold"),
                           bg=background_colour, fg=text_colour)
    select_subject_label.grid(row=2, column=0, padx=30, pady=12, sticky="w")

    #combobox
    subject_dropdown = ttk.Combobox(content_frame, values=subject_names, state="readonly", font=("Segoe UI", 12, "bold"))
    subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    #New subject name label and entry
    new_subject_label = tk.Label(content_frame,text="New Subject Name: ",font=("Segoe UI", 11, "bold"),
                        bg=background_colour, fg=text_colour)
    new_subject_label.grid(row=3, column=0, padx=30, pady=12, sticky="w")

    new_subject_entry = tk.Entry(content_frame, width=30, font=("Segoe UI", 12),
                        bg=card_colour, fg=text_colour)
    new_subject_entry.grid(row=3, column=1, padx=10, pady=12, ipady=5, sticky="w")

    #New exam date label and entry
    new_exam_date_label = tk.Label(content_frame,text="New Exam date (DD/MM/YYYY):", font=("Segoe UI", 11, "bold"),
                          bg=background_colour, fg=text_colour)
    new_exam_date_label.grid(row=4, column=0, padx=30, pady=12, sticky="w")
    
    new_exam_date_entry = tk.Entry(content_frame, width=30, font=("Segoe UI", 12),
                          bg=card_colour, fg=text_colour)
    new_exam_date_entry.grid(row=4, column=1, padx=10, pady=12, ipady=5, sticky="w")

    def populate_fields(event):
        selected_index = subject_dropdown.current()
        selected_subject = subjects[selected_index]

        new_subject_entry.delete(0, tk.END)
        new_subject_entry.insert(0, selected_subject.name)

        new_exam_date_entry.delete(0, tk.END)
        new_exam_date_entry.insert(0, selected_subject.exam_date)

    subject_dropdown.bind("<<ComboboxSelected>>", populate_fields)

    def save_changes():
        selected_index = subject_dropdown.current()
        if selected_index == -1:
            messagebox.showerror("Error", "Please select a subject")
            return
        selected_subject = subjects[selected_index]
        # collecting entries
        new_name = new_subject_entry.get().strip()
        new_exam_date = new_exam_date_entry.get().strip()

        if new_name == "" or new_exam_date == "":
            messagebox.showerror("Error", "Please fill in all fields")
            return

        if new_name .isdigit():
            messagebox.showerror("Error", "Invalid subject name is purely numerical")
            return
        
        try:
            datetime.strptime(new_exam_date, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid date")
            return
        
        selected_subject.name = new_name
        selected_subject.exam_date = new_exam_date

        subject_names[selected_index] = new_name
        subject_dropdown.configure(values=subject_names)
        subject_dropdown.current(selected_index)

        messagebox.showinfo("Success", f"{new_name} updated successfully!")

    #save button
    tk.Button(content_frame, text="Save Changes", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour, 
              activeforeground=card_colour, command=save_changes, 
              width=20, height=2).grid(row=5, column=0, padx=30, pady=20, sticky="w")

# delete subject
def show_delete_subject_form():
    clear_content()
    delete_subject_label = tk.Label(content_frame,text="Delete Subject",font=("Segoe UI", 24, "bold"),
                           bg=background_colour, fg=text_colour)
    delete_subject_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    delete_subject_subtitle = tk.Label(content_frame,text="Remove an existing subject and its associated topics",
                              font=("Segoe UI", 12, "bold"),
                               bg=background_colour, fg=second_colour)
    delete_subject_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0, 20), sticky="w")

    if len(subjects) == 0:
        show_no_subjects()
        return
    
    subject_names = []

    for subject in subjects:
        subject_names.append(subject.name) 

    subject_dropdown = ttk.Combobox(content_frame, values=subject_names, state="readonly", font=("Segoe UI", 12),
                    width=28)
    subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    tk.Label(content_frame, text="Select Subject:", font=("Segoe UI", 11, "bold"),
              bg=background_colour, fg=text_colour).grid(row=2, column=0, padx=30, pady=12, sticky="w")
    def delete_subject():
        selected_index = subject_dropdown.current()

        if selected_index == -1:
            messagebox.showerror("Error", "Please select a subject")
            return

        selected_subject = subjects[selected_index]

        #confirmation message
        confirm = messagebox.askyesno("Confirm Deletion",
                                       f"Are you sure you want to delete {selected_subject.name}?")

        if confirm:
            subjects.pop(selected_index)
            show_delete_subject_form()
            messagebox.showinfo("Success", f"You have successfully deleted {selected_subject.name}")

# delete button
    tk.Button(content_frame, text="Delete Subject",font=("Segoe UI", 11, "bold"),
              bg=delete_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour, 
              activeforeground=card_colour, command=delete_subject, 
              width=20, height=2).grid(row=3, column=0, padx=30, pady=20, sticky="w")  

# Topic
def show_add_topic_form():
    clear_content()
    add_topic_label = tk.Label(content_frame,text="Add Topic", font=("Segoe UI", 24, "bold"), bg=background_colour, fg=text_colour)
    add_topic_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25, 5), sticky="w")
    
    # subtitle
    add_topic_subtitle = tk.Label(content_frame,text="Add a new topic to an existing subject",font=("Segoe UI", 12, "bold"),
                            bg=background_colour, fg=second_colour)
    add_topic_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    # checking if theres no subjects available
    if len(subjects) == 0:
        show_no_subjects()
        return

    subject_names = []
    for subject in subjects:
        subject_names.append(subject.name)

    select_subject_dropdown = ttk.Combobox(content_frame, values=subject_names, state="readonly", font=("Segoe UI", 11, "bold"),
                                           width=28)
    select_subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    select_subject_label = tk.Label(content_frame,text="Select Subject: ", font=("Segoe UI", 11, "bold"),
                                    bg=background_colour, fg=text_colour)
    select_subject_label.grid(row=2, column=0, padx=30, pady=12, sticky="w")

    # topic name label and entry field
    topic_name_label = tk.Label(content_frame,text="Topic Name: ",font=("Segoe UI", 12, "bold"),
                                bg=background_colour, fg=text_colour)
    topic_name_label.grid(row=3, column=0, padx=30, pady=12, sticky="w")

    topic_name_entry = tk.Entry(content_frame, width=30, font=("Segoe UI", 12), bg=background_colour, fg=text_colour)
    topic_name_entry.grid(row=3, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # difficulty label and dropdown
    difficulty_label = tk.Label(content_frame,text="Difficulty (1-5): ",font=("Segoe UI", 12, "bold"),
                                bg=background_colour, fg=text_colour)
    difficulty_label.grid(row=4, column=0, padx=30, pady=12, sticky="w")
    
    difficulty_dropdown = ttk.Combobox(content_frame, values=[1, 2, 3, 4, 5], state="readonly",font=("Segoe UI", 12), width=28)
    difficulty_dropdown.grid(row=4, column=1, padx=10, pady=12, ipady=5, sticky="w")
    
    # confidence label and dropdown 
    confidence_label = tk.Label(content_frame,text="Confidence (1-5): ",font=("Segoe UI", 12, "bold"),
                                bg=background_colour, fg=text_colour)
    confidence_label.grid(row=5, column=0, padx=30, pady=12, sticky="w")

    confidence_dropdown = ttk.Combobox(content_frame, values=[1, 2, 3, 4, 5], state="readonly",font=("Segoe UI", 12), width=28)
    confidence_dropdown.grid(row=5, column=1, padx=10, pady=12, ipady=5, sticky="w")

    #add topic functionality
    def add_topic():
        select_subject = select_subject_dropdown.get()
        topic_name = topic_name_entry.get().strip()
        difficulty = difficulty_dropdown.get()
        confidence = confidence_dropdown.get()

        # making sure the user doesnt leave blank options
        if select_subject == "":
            messagebox.showerror("Error", "Please select a subject")
            return

        if topic_name == "":
            messagebox.showerror("Error", "Please enter the topic")
            return

        if difficulty == "":
            messagebox.showerror("Error", "Please select a difficulty rating [1-5]")
            return

        if confidence == "":
            messagebox.showerror("Error", "Please select a confidence rating [1-5]")
            return

        # converting difficulty and confidence selected ratings into integers
        difficulty = int(difficulty)
        confidence = int(confidence)

        for subject in subjects:
            if subject.name == select_subject:
                new_topic = Topic(topic_name, difficulty, confidence)
                subject.add_topic(new_topic)
                messagebox.showinfo("Success", f"{topic_name} added successfully!")
                return
            
    # add topic button
    tk.Button(content_frame, text="Add Topic", font=("Segoe UI", 11, "bold"), 
              bg=primary_colour, fg=card_colour, relief="flat", 
              activebackground=sidebar_colour, activeforeground=card_colour,
              command=add_topic, width=20, height=2).grid(row=6, column=0, padx=30, pady=20, sticky="w")

# view topics
def show_view_topic_form():
    clear_content()

    view_topic_label = tk.Label(content_frame,text="View Topics",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    view_topic_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25, 5), sticky="w")

    view_topic_subtitle = tk.Label(content_frame,text="View topics and their difficulty & confidence ratings",font=("Segoe UI", 12, "bold"),
                                    bg=background_colour, fg=second_colour)
    view_topic_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    if len(subjects) == 0:
        show_no_subjects()
        return

    subject_names = []
    for subject in subjects:
        subject_names.append(subject.name)
    
    select_subject_label = tk.Label(content_frame,text="Select Subject: ",font=("Segoe UI", 11, "bold"),
                                    bg=background_colour, fg=text_colour)
    select_subject_label.grid(row=2, column=0, padx=30, pady=12, sticky="w")

    select_subject_dropdown = ttk.Combobox(content_frame, values=subject_names, state="readonly",
                                            font=("Segoe UI", 12), width=28)
    select_subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    results_frame = tk.Frame(content_frame, bg=background_colour)
    results_frame.grid(row=4, column=0, columnspan=3, sticky="nsew")

    results_frame.columnconfigure(0, weight=2)
    results_frame.columnconfigure(1, weight=1)
    results_frame.columnconfigure(2, weight=1)

    #view topics functionality
    def view_topics():
        select_subject = select_subject_dropdown.get()
        if select_subject == "":
            messagebox.showerror("Error","Please select a subject")
            return
        for widget in results_frame.winfo_children():
            widget.destroy()

        for subject in subjects:
            if subject.name == select_subject:
                if len(subject.topics) == 0:
                    messagebox.showinfo("Information", "No topics available for this subject")
                    return

                #headings for topic name, difficulty and confidence
                topic_name_heading = tk.Label(results_frame,text="Topic Name",font=("Segoe UI", 12, "bold"),
                                              bg=sidebar_colour, fg=card_colour)
                topic_name_heading.grid(row=0, column=0, padx=(30,2), pady=(10,2), ipady=10, sticky="ew")

                difficulty_heading = tk.Label(results_frame,text="Difficulty",font=("Segoe UI", 12, "bold"),
                                              bg=sidebar_colour, fg=card_colour)
                difficulty_heading.grid(row=0, column=1, padx=2, pady=(10,2), ipady=10, sticky="ew")

                confidence_heading = tk.Label(results_frame,text="Confidence",font=("Segoe UI", 12, "bold"),
                                              bg=sidebar_colour, fg=card_colour)
                confidence_heading.grid(row=0, column=2, padx=(2,30), pady=(10,2), ipady=10, sticky="ew")

                row_number = 1
                for topic in subject.topics:
                    topic_name_label = tk.Label(results_frame,text=topic.name,font=("Segoe UI", 12),
                                                bg=card_colour, fg=text_colour)
                    topic_name_label.grid(row=row_number, column=0, padx=30, pady=2, ipady=10, sticky="ew")
                    
                    difficulty_label = tk.Label(results_frame,text=topic.difficulty,font=("Segoe UI", 12),
                                                bg=card_colour, fg=text_colour)
                    difficulty_label.grid(row=row_number, column=1, padx=2, pady=2, ipady=10, sticky="ew")

                    confidence_label = tk.Label(results_frame,text=topic.confidence,font=("Segoe UI", 12),
                                                bg=card_colour, fg=text_colour)
                    confidence_label.grid(row=row_number, column=2, padx=30, pady=2, ipady=10, sticky="ew")

                    row_number += 1
    #view button 
    tk.Button(content_frame, text="View Topics",font=("Segoe UI", 11, "bold"),bg=primary_colour, fg=card_colour,
              relief="flat", command=view_topics, activebackground=sidebar_colour, activeforeground=card_colour,
              width=20, height=2).grid(row=3, column=0, padx=30, pady=15, sticky="w")

 # edit topic
def show_edit_topic_form():
    clear_content()
    edit_topic_label = tk.Label(content_frame,text="Edit Topic",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    edit_topic_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    edit_topic_subtitle = tk.Label(content_frame,text="Update the details of an existing revision topic", font=("Segoe UI", 12, "bold"),
                                            bg=background_colour, fg=second_colour)
    edit_topic_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    if len(subjects) == 0:
        show_no_subjects()
        return

    subject_names = []
    for subject in subjects:
        subject_names.append(subject.name)

    # Select subject
    tk.Label(content_frame, text="Select Subject:",font=("Segoe UI", 11, "bold"),
             bg=background_colour, fg=text_colour).grid(row=2, column=0, padx=30, pady=12, sticky="w")

    subject_dropdown = ttk.Combobox(content_frame,values=subject_names,state="readonly", font=("Segoe UI", 12), width=28)
    subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # Select topic
    tk.Label(content_frame, text="Select Topic:",font=("Segoe UI", 11, "bold"),
             bg=background_colour, fg=text_colour).grid(row=3, column=0, padx=30, pady=12, sticky="w")

    topic_dropdown = ttk.Combobox(content_frame,values=[],state="readonly", font=("Segoe UI", 12), width=28)
    topic_dropdown.grid(row=3, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # Topic name
    tk.Label(content_frame, text="Topic Name:",font=("Segoe UI", 11, "bold"),
             bg=background_colour, fg=text_colour).grid(row=4, column=0, padx=30, pady=12, sticky="w")

    topic_name_entry = tk.Entry(content_frame, font=("Segoe UI", 12), width=30,
                                bg=background_colour, fg=text_colour)
    topic_name_entry.grid(row=4, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # Difficulty
    tk.Label(content_frame, text="Difficulty:",font=("Segoe UI", 11, "bold"), 
             bg=background_colour, fg=text_colour).grid(row=5, column=0, padx=30, pady=12, sticky="w")

    difficulty_dropdown = ttk.Combobox(content_frame,values=[1, 2, 3, 4, 5],state="readonly", font=("Segoe UI", 12), width=28)
    difficulty_dropdown.grid(row=5, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # Confidence
    tk.Label(content_frame, text="Confidence:",font=("Segoe UI", 11, "bold"),
             bg=background_colour, fg=text_colour).grid(row=6, column=0, padx=30, pady=12, sticky="w")

    confidence_dropdown = ttk.Combobox(content_frame,values=[1, 2, 3, 4, 5],state="readonly", font=("Segoe UI", 12), width=28)
    confidence_dropdown.grid(row=6, column=1, padx=10, pady=12, ipady=5, sticky="w")

    # Populate topic dropdown
    def populate_topics(event):
        selected_subject = subject_dropdown.get()

        topic_dropdown.set("")
        topic_name_entry.delete(0, tk.END)
        difficulty_dropdown.set("")
        confidence_dropdown.set("")

        topic_names = []

        for subject in subjects:
            if subject.name == selected_subject:
                for topic in subject.topics:
                    topic_names.append(topic.name)
                topic_dropdown.config(values=topic_names)

                if len(topic_names) == 0:
                    messagebox.showinfo("Information", "No topics available")
                return

    # Populate existing topic details
    def populate_topic_details(event):
        selected_subject = subject_dropdown.get()
        selected_topic = topic_dropdown.get()

        for subject in subjects:
            if subject.name == selected_subject:
                for topic in subject.topics:
                    if topic.name == selected_topic:
                        topic_name_entry.delete(0, tk.END)
                        topic_name_entry.insert(0, topic.name)

                        difficulty_dropdown.set(topic.difficulty)
                        confidence_dropdown.set(topic.confidence)
                        return

    # Save changes
    def save_changes():
        selected_subject = subject_dropdown.get()
        selected_topic = topic_dropdown.get()
        new_topic_name = topic_name_entry.get().strip()

        if selected_subject == "" or selected_topic == "":
            messagebox.showerror("Error", "Please select a subject and topic")
            return

        if new_topic_name == "":
            messagebox.showerror("Error","Topic name cannot be empty")
            return

        if difficulty_dropdown.get() == "" or confidence_dropdown.get() == "":
            messagebox.showerror("Error", "Please select difficulty and confidence")
            return

        new_difficulty = int(difficulty_dropdown.get())
        new_confidence = int(confidence_dropdown.get())

        for subject in subjects:
            if subject.name == selected_subject:
                for topic in subject.topics:
                    if topic.name == selected_topic:

                        topic.name = new_topic_name
                        topic.difficulty = new_difficulty
                        topic.confidence = new_confidence

                        messagebox.showinfo("Success", "Topic updated successfully")
                        show_edit_topic_form()
                        return

    subject_dropdown.bind("<<ComboboxSelected>>", populate_topics)
    topic_dropdown.bind("<<ComboboxSelected>>", populate_topic_details)

    tk.Button(content_frame, text="Save Changes", font=("Segoe UI", 11, "bold"), bg=primary_colour, fg=card_colour,
              relief="flat", width=20, height=2, activebackground=sidebar_colour,
              activeforeground=card_colour, command=save_changes).grid(row=7, column=0, padx=30, pady=20, sticky="w")

# delete topic
def show_delete_topic_form():
    clear_content()

    delete_topic_label = tk.Label(content_frame,text="Delete Topic",font=("Segoe UI", 24, "bold"),bg=background_colour, fg=text_colour)
    delete_topic_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    delete_topic_subtitle = tk.Label(content_frame,text="Remove an existing revision topic from a subject", 
                                     font=("Segoe UI", 12, "bold"),bg=background_colour, fg=second_colour)
    delete_topic_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")
    
    if len(subjects) == 0:
        show_no_subjects()
        return
    
    subject_names = []
    
    for subject in subjects:
        subject_names.append(subject.name) 
    
    tk.Label(content_frame, text="Select Subject:",font=("Segoe UI", 11, "bold"), 
             bg=background_colour, fg=text_colour).grid(row=2, column=0, padx=30, pady=12, sticky="w")
    
    subject_dropdown = ttk.Combobox(content_frame, values=subject_names, state="readonly", font=("Segoe UI", 12), width=28)
    subject_dropdown.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    tk.Label(content_frame, text="Select Topic:", font=("Segoe UI", 11, "bold"), 
             bg=background_colour, fg=text_colour).grid(row=3, column=0, padx=30, pady=12, sticky="w")

    topic_dropdown = ttk.Combobox(content_frame,values=[], state="readonly", font=("Segoe UI", 12), width=28)
    topic_dropdown.grid(row=3, column=1, padx=10, pady=12, ipady=5, sticky="w")


    def populate_topics(event):
        selected_subject = subject_dropdown.get()
        topic_dropdown.set("")
        topic_names = []

        for subject in subjects:
            if subject.name == selected_subject:
                for topic in subject.topics:
                    topic_names.append(topic.name)
                topic_dropdown.config(values=topic_names)
    subject_dropdown.bind("<<ComboboxSelected>>", populate_topics)

    def delete_topic():
        subject_index = subject_dropdown.current()
        topic_index = topic_dropdown.current()
        
        if subject_index == -1:
            messagebox.showerror("Error", "Please select a subject")
            return
        selected_subject = subjects[subject_index]

        if topic_index == -1:
                    messagebox.showerror("Error", "Please select a topic")
                    return
        selected_topic = selected_subject.topics[topic_index]

        #confirmation message
        confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete {selected_topic.name}?")

        if confirm:
            selected_subject.topics.pop(topic_index)
            show_delete_topic_form()
            messagebox.showinfo("Success", f"You have successfully deleted {selected_topic.name}")

    # delete button
    tk.Button(content_frame, text="Delete Topic", font=("Segoe UI", 11, "bold"),
              command=delete_topic, bg=delete_colour, fg=card_colour, relief="flat", 
              activebackground=sidebar_colour, activeforeground=card_colour, 
              width=20, height=2).grid(row=4, column=0, padx=30, pady=20, sticky="w")

def show_priority_topics():
    clear_content()
    
    priority_topics_label = tk.Label(content_frame, text="Priority Topics",font=("Segoe UI", 24, "bold"),
                                     bg=background_colour, fg=text_colour)
    priority_topics_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(25,5), sticky="w")

    priority_topic_subtitle = tk.Label(content_frame,text="View revision topics ranked by priority", font=("Segoe UI", 12, "bold"),
                            bg=background_colour, fg=second_colour)
    priority_topic_subtitle.grid(row=1, column=0, columnspan=2, padx=30, pady=(0,20), sticky= "w")

    if len(subjects) == 0:
        show_no_subjects()
        return
    
    priority_topics = rank_topics(subjects)

    if len(priority_topics) == 0:
        messagebox.showinfo("Information", "No priority topics available")
        return 

    #priority topics table
    priority_table = ttk.Treeview(content_frame, columns=("subject", "topic", "priority"), show="headings", height=12)
    priority_table.grid(row=2, column=0, padx=(30,0), pady=10, sticky="ew")

    priority_table.heading("subject", text="Subject")
    priority_table.heading("topic", text="Topic")
    priority_table.heading("priority", text="Priority")

    priority_table.column("subject", width=220, anchor="center")
    priority_table.column("topic", width=220, anchor="center")
    priority_table.column("priority", width=100, anchor="center")

    for subject, topic, priority in priority_topics:
        priority_table.insert("", "end", values=(subject.name, topic.name, priority))

    scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=priority_table.yview)
    scrollbar.grid(row=2, column=1, padx=(0,30), pady=10, sticky="ns")

    priority_table.configure(yscrollcommand=scrollbar.set)


# Creating the Revision Timetable
def show_revision_timetable():
    clear_content()
    revision_timetable_heading = tk.Label(content_frame, text="Revision Timetable", font=("Segoe UI", 24, "bold"),
                                bg=background_colour, fg=text_colour)
    revision_timetable_heading.grid(row=0, column=0,columnspan=4, padx=30, pady=(25,5), sticky="w")

    revision_subtitle = tk.Label(content_frame,text="Generate a personalised revision schedule", 
                    font=("Segoe UI", 12, "bold"),bg=background_colour, fg=second_colour)
    revision_subtitle.grid(row=1, column=0, columnspan=4, padx=30, pady=(0,20), sticky= "w")

    if len(subjects) == 0:
        show_no_subjects()
        return

    revision_days_heading = tk.Label(content_frame, text="Number of revision days: ", font=("Segoe UI", 11, "bold"),
                                bg=background_colour, fg=text_colour)
    revision_days_heading.grid(row=2, column=0, padx=30, pady=12, sticky="w")

    revision_days_entry = tk.Entry(content_frame, font=("Segoe UI", 12), width=15, bg=card_colour, fg=text_colour)
    revision_days_entry.grid(row=2, column=1, padx=10, pady=12, ipady=5, sticky="w")

    results_frame = tk.Frame(content_frame, bg=background_colour)
    results_frame.grid(row=4, column=0, columnspan=4, padx=30, pady=10, sticky="ew")

    def generate_timetable():
            #validation
            try:
                revision_days_number = int(revision_days_entry.get())
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number")
                return
            if revision_days_number <= 0:
                messagebox.showerror("Error", "Invalid please enter a positive number of revision days.")
                return
            #clearing previous timetable results
            for widget in results_frame.winfo_children():
                widget.destroy()
            sessions = generate_schedule(subjects, revision_days_number)

            # empty validation
            if len(sessions) == 0:
                messagebox.showinfo("Information", "There are no eligible topics to revise")
                return
            #displaying the timetable
            timetable = ttk.Treeview(results_frame, columns=("date", "subject", "topic", "duration"), show="headings", height=10)
            timetable.grid(row=0, column=0, sticky="ew")

            timetable.heading("date", text="Date")
            timetable.heading("subject", text="Subject")
            timetable.heading("topic", text="Topic")
            timetable.heading("duration", text="Duration")

            timetable.column("date", width=120, anchor="center")
            timetable.column("subject", width=180, anchor="center")
            timetable.column("topic", width=220, anchor="center")
            timetable.column("duration", width=120, anchor="center")

            for session in sessions:
                timetable.insert("", "end", values=(session.date, session.subject.name, session.topic.name,
                                f"{session.duration} minutes"))
            # scrollbars 
            scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=timetable.yview)
            scrollbar.grid(row=0, column=1, sticky="ns")
            timetable.configure(yscrollcommand=scrollbar.set)
            results_frame.grid_columnconfigure(0, weight=1)

    # generate schedule button
    tk.Button(content_frame, text="Generate Schedule", font=("Segoe UI", 11, "bold"), 
              bg=primary_colour, fg=card_colour, relief="flat", activebackground=sidebar_colour, activeforeground=card_colour, 
              command= generate_timetable,width=20, height=2).grid(row=3, column=0, padx=30, pady=(10,15), sticky="w")
# Save and Load Data
def show_save_load():
    clear_content()
    save_load_heading = tk.Label(content_frame, text="Save / Load Data", font=("Segoe UI", 24, "bold"), 
                        bg=background_colour, fg=text_colour)
    save_load_heading.grid(row=0, column=0, padx=30, pady=(25,5), sticky="w")

    save_load_subtitle = tk.Label(content_frame, text="Save and restore revision planner data", font=("Segoe UI", 12, "bold"), 
                            bg=background_colour, fg=second_colour)
    save_load_subtitle.grid(row=1, column=0, padx=30, pady=(0,20), sticky="w")

    def save_gui():
        # File handling 
        try:
            save_data(subjects)
            messagebox.showinfo("Success", "Revision data saved successfully")
        except OSError:
            messagebox.showerror("Error", "Unable to save revision data. Please try again.")
    def load_gui():
        global subjects
        if not DATA_FILE.exists():
            messagebox.showerror("Error", "No revision data found")
            return
        # confirmation message
        confirm_load = messagebox.askyesno("Confirm Load", "Loading saved data will " \
        "replace your current revision data. Any unsaved changes will be lost. Do you "\
        "want to continue?")
        if not confirm_load:
            return
        try:
            subjects = load_data()
            messagebox.showinfo("Success", "Revision data loaded successfully")
        except (OSError, ValueError, IndexError):
            messagebox.showerror("Error", "Unable to load revision data. Please check the saved file")

    tk.Button(content_frame, text="Save Data", font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", width=20, height=2,
               activebackground=sidebar_colour, activeforeground=card_colour,
                 command=save_gui).grid(row=4, column=0, padx=30, pady=10, sticky="w")
    
    tk.Button(content_frame, text="Load Data", command=load_gui,font=("Segoe UI", 11, "bold"),
              bg=primary_colour, fg=card_colour, relief="flat", width=20, height=2,
               activebackground=sidebar_colour, activeforeground=card_colour).grid(row=8, column=0, padx=30, pady=10, sticky="w")

#Side Buttons
tk.Button(sidebar_frame, text="Dashboard", font=("Segoe UI", 11, "bold"), bg=sidebar_colour, fg=card_colour, relief="flat", 
          activebackground=primary_colour, activeforeground=card_colour, command=show_dashboard, 
          width=20, height=2).grid(row=0, column=0, padx=10, pady=5, sticky="ew")

tk.Button(sidebar_frame, text="Subjects & Topics", font=("Segoe UI", 11, "bold"),bg=sidebar_colour, fg=card_colour, relief="flat", 
          activebackground=primary_colour, activeforeground=card_colour, command =show_subjects_topics, 
          width=20, height=2).grid(row=1, column=0, padx=10, pady=5, sticky="ew")

tk.Button(sidebar_frame, text="Revision Timetable", font=("Segoe UI", 11, "bold"), bg=sidebar_colour, fg=card_colour, relief="flat",
          activebackground=primary_colour, activeforeground=card_colour, command=show_revision_timetable, 
          width=20, height=2).grid(row=2, column=0, padx=10, pady=5, sticky="ew")

tk.Button(sidebar_frame, text="Priority Topics", font=("Segoe UI", 11, "bold"),bg=sidebar_colour, fg=card_colour, relief="flat",
          activebackground=primary_colour, activeforeground=card_colour, command=show_priority_topics, 
          width=20, height=2).grid(row=3, column=0, padx=10, pady=5, sticky="ew")

tk.Button(sidebar_frame, text="Save / Load", font=("Segoe UI", 11, "bold"),bg=sidebar_colour, fg=card_colour, relief="flat",
          activebackground=primary_colour, activeforeground=card_colour, command=show_save_load, 
          width=20, height=2).grid(row=4, column=0, padx=10, pady=5, sticky="ew")

tk.Button(sidebar_frame, text="Exit", font=("Segoe UI", 11, "bold"),bg=sidebar_colour, fg=card_colour, relief="flat",
          activebackground=primary_colour, activeforeground=card_colour, command = root.destroy, 
          width=20, height=2).grid(row=7, column=0, padx=10, pady=5, sticky="ew")

# Running application
show_dashboard()
root.mainloop()