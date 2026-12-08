# Student Revision Planner 
This student revision planner is designed to help students organise their revision, manage subjects and topics 
and also prepare for upcoming exams.
It has personalised revision priorities based on the difficulty of certain topics, 
students confidence and how urgent an exam is. 
There are also two versions a text-based application and a GUI, both versions use shared core functionality to remain consistent.
Git and GitHub were used throughout development to manage the source code, feature branches, pull requests and issues.

## Key features:
- Able to add, view, edit and delete subjects and topics
- Can give topics a difficulty and confidence rating
- Priority rankings can be calculated and shown
- Generate personal revision timetables
- Dashboard provides revision statistics such as total subjects, topics, next coming exam and highest priority topic to revise
- Saving and loading revision data with CSV files
- Input validation and error handling
- Text and GUI interfaces
  
## Requirements
- Python 3.15.0 version
- Tkinter for GUI
- VSCode
standard python library modules such as csv, datetime and tkinter are used.

## Installation
1. Clone the repo using the command git clone https://github.com/joeladdai-17/student-revision-planner.git
2. Download the repo as a ZIP file and then extract
   
## Running Applications
When opening the project folder in VSCode, both versions can be run in 2 ways.
1. For the text version navigate to 03_Application/text_version/main.py and click the run python file button. Or from the
   directory run "python 03_Application/text_version/main.py"
2. Similar for GUI, run 03_Application/gui_version/main.py via button or from directory "python 03_Application/gui_version/main.py"

## Structure of project
- 03_Application/core/ - contains all the shared classes, algorithm for priority rankings and the data management functionality
- 03_Application/text_version/ - Text-based version
- 03_Application/gui_version/ - GUI version
- 04_Testing/ - testing for the core application functionality
