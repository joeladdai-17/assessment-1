import sys
from pathlib import Path
from datetime import date, timedelta

# importing the shared core classes
application_folder = Path(__file__).resolve().parent.parent / "03_Application"
sys.path.insert(0, str(application_folder))

# quick test for the priority calculations
from core.subject import Subject
from core.topic import Topic
from core.priority import calc_priority, rank_topics

# Test 1: A future exam
exam_date = (date.today() + timedelta(days=5)).strftime("%d/%m/%Y")
subject = Subject("Biology", exam_date)
topic = Topic("Evolution", 4, 2)
score = calc_priority(subject, topic)

print("Test 1 - Future exam:", score)
print("Expected: 12")
print("Actual:", score)
print("Passed:", score == 12)

# Test 2: Exam has expired
exam_date = (date.today() - timedelta(days=1)).strftime("%d/%m/%Y")
subject = Subject("Maths", exam_date)
topic = Topic("Algebra", 4, 2)
score = calc_priority(subject, topic)

print("Test 2 - Expired exam:")
print("Expected: None")
print("Actual:", score)
print("Passed:", score is None)

# Test 3: Future exam with two topics
exam_date = (date.today() + timedelta(days=5)).strftime("%d/%m/%Y")
subject = Subject("Maths", exam_date)
topic1 = Topic("Algebra", 4, 2)
topic2 = Topic("Calculus", 2, 4)

subject.add_topic(topic1)
subject.add_topic(topic2)

rankings = rank_topics([subject])
print("Test 3 - Priority rankings:")
print("Expected: Algebra 12, Calculus 8")

for item in rankings:
    print(item[1].name, item[2])

# Test 4: Maximum priority score of 15
exam_date = (date.today() + timedelta(days=0)).strftime("%d/%m/%Y")
subject = Subject("Biology", exam_date)
topic = Topic("Evolution", 5, 1)
score = calc_priority(subject, topic)

print("Test 4 - Maximum priority", score)
print("Expected: 15")
print("Actual:", score)
print("Passed:", score == 15)

# Test 5: Minimum priority score of 3
exam_date = (date.today() + timedelta(days=31)).strftime("%d/%m/%Y")
subject = Subject("Biology", exam_date)
topic = Topic("Evolution", 1, 5)
score = calc_priority(subject, topic)

print("Test 5 - Minimum priority", score)
print("Expected: 3")
print("Actual:", score)
print("Passed:", score == 3)

# Test 6: 3 day boundary
exam_date = (date.today() + timedelta(days=3)).strftime("%d/%m/%Y")
subject = Subject("Biology", exam_date)
topic = Topic("Evolution", 4, 2)
score = calc_priority(subject, topic)

print("Test 6 - 3 day boundary", score)
print("Expected: 13")
print("Actual:", score)
print("Passed:", score == 13)

# Test 7: 4 day boundary
exam_date = (date.today() + timedelta(days=4)).strftime("%d/%m/%Y")
subject = Subject("Biology", exam_date)
topic = Topic("Evolution", 4, 2)
score = calc_priority(subject, topic)

print("Test 7 - 4 day boundary", score)
print("Expected: 12")
print("Actual:", score)
print("Passed:", score == 12)

#Test 8: Empty subject list
rankings= rank_topics([])
print("Test 8 - Empty subject list:")
print("Expected: []")
print("Actual:", rankings)
print("Passed:", rankings == [])
