import sys
from pathlib import Path
from datetime import date, timedelta

application_folder = Path(__file__).resolve().parent.parent / "03_Application"
sys.path.insert(0, str(application_folder))

from core.subject import Subject
from core.topic import Topic
from core.dashboard import total_subjects, total_topics
from core.dashboard import average_confidence, next_exam
from core.dashboard import highest_priority_topic

# Test 1: Dashboard statistics
exam_date1 = (date.today() + timedelta(days=5)).strftime("%d/%m/%Y")
exam_date2 = (date.today() + timedelta(days=10)).strftime("%d/%m/%Y")

subject1 = Subject("Mathematics", exam_date1)
subject2 = Subject("Computing", exam_date2)

topic1 = Topic("Algebra", 4, 2)
topic2 = Topic("Calculus", 3, 4)
topic3 = Topic("Python", 3, 3)

subject1.add_topic(topic1)
subject1.add_topic(topic2)
subject2.add_topic(topic3)

subjects = [subject1, subject2]

print("Test 1 - Dashboard statistics:")
print("Expected: 2 subjects, 3 topics, 3.0 average confidence")
print("Actual:", total_subjects(subjects), total_topics(subjects),
      average_confidence(subjects))

print("Expected next exam: Mathematics")
print("Actual:", next_exam(subjects).name)

print("Expected highest priority topic: Algebra")
print("Actual:", highest_priority_topic(subjects)[1].name)

# Test 2: Empty dataset
subjects = []

print("\nTest 2 - Empty dataset:")
print("Expected: 0 subjects, 0 topics, 0 average confidence")
print("Actual:", total_subjects(subjects), total_topics(subjects),
      average_confidence(subjects))

print("Expected next exam: None")
print("Actual:", next_exam(subjects))

print("Expected highest priority topic: None")
print("Actual:", highest_priority_topic(subjects))