# GenAI Acknowledgement:
# I acknowledge the use of Claude (Sonnet 5.5, Anthrophic, https://claude.ai)
# to review a draft of my work and provide feedback on code structure and readability.

from datetime import datetime
from core.priority import rank_topics
# Calculating the total number of subjects
def total_subjects(subjects):
    return len(subjects)

# Calculating the total number of topics
def total_topics(subjects):
    total = 0
    for subject in subjects:
        total += len(subject.topics)
    return total

# Average confidence rating
def average_confidence(subjects):
    total_confidence = 0
    topic_number = total_topics(subjects)

    if topic_number == 0:
        return 0
    for subject in subjects:
        for topic in subject.topics:
            total_confidence += topic.confidence
    average = total_confidence / topic_number
    return average

# Displaying upcoming exams
def next_exam(subjects):
    today = datetime.today().date()
    closest_exam = None
    closest_date = None

    for subject in subjects:
        exam_date = datetime.strptime(subject.exam_date, "%d/%m/%Y").date()
        if exam_date >= today:
            if closest_date is None or exam_date < closest_date:
                closest_date = exam_date
                closest_exam = subject
    return closest_exam

def highest_priority_topic(subjects):
    ranked_topics = rank_topics(subjects)
    if len(ranked_topics) == 0:
        return None
    else:
        return ranked_topics[0]

