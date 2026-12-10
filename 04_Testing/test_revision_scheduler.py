import sys
from pathlib import Path 
from datetime import date, timedelta
# importing the shared core classes
application_folder = Path(__file__).resolve().parent.parent / "03_Application"
sys.path.insert(0, str(application_folder))

#Testing revision generator
from core.subject import Subject
from core.topic import Topic
from core.revision_scheduler import generate_schedule

exam_date = (date.today() + timedelta(days=10)).strftime("%d/%m/%Y")
subject1 = Subject("Mathematics", exam_date)
topic1 = Topic("Algebra", 4, 2)
topic2 = Topic("Matrices", 5, 1)
topic3 = Topic("Vectors", 2, 4)
subject1.add_topic(topic1)
subject1.add_topic(topic2)
subject1.add_topic(topic3)
subjects = [subject1]

# Test 1: 3 topics distributed across 3 days
sessions = generate_schedule(subjects, 3)
print("Test 1 - Equally distributed topics")
print("Expected: 3 sessions")
print("Actual:", len(sessions))

for session in sessions:
    print(session.subject.name, session.topic.name, session.date, session.duration)

# Test 2: Empty subject list
print("Test 2 - Empty subjects:")
print("Expected: 0")
print("Actual:", len(generate_schedule([], 3)))

# Test 3: Invalid number of days
print("Test 3 - Zero days:")
print("Expected: 0")
print("Actual:", len(generate_schedule(subjects, 0)))

# Test 4: Uneven share of topics
exam_date = (date.today() + timedelta(days=10)).strftime("%d/%m/%Y")
subject1 = Subject("Mathematics", exam_date)
topic1 = Topic("Algebra", 4, 2)
topic2 = Topic("Matrices", 5, 1)
topic3 = Topic("Vectors", 2, 4)
subject1.add_topic(topic1)
subject1.add_topic(topic2)
subject1.add_topic(topic3)

# adding 5 more topics
topic4 = Topic("Statistics", 4, 1)
topic5 = Topic("Calculus", 3, 2)
topic6 = Topic("Probability", 5, 2)
topic7 = Topic("Integration", 4, 3)
topic8 = Topic("Differentiation", 2, 3)

subject1.add_topic(topic4)
subject1.add_topic(topic5)
subject1.add_topic(topic6)
subject1.add_topic(topic7)
subject1.add_topic(topic8)

subjects = [subject1]

# Test 4: 8 topics distributed across 3 days
sessions = generate_schedule(subjects, 3)
print("Test 4 - Unevenly distributed topics")
print("Expected: 8 sessions")
print("Actual:", len(sessions))

for session in sessions:
    print(session.subject.name, session.topic.name, session.date, session.duration)