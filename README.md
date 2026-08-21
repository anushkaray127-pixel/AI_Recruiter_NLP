#                        AI Recruitment Resume Extractor

## 1. Project Overview
The AI Recruitment Resume Extractor is a python based recruitment assistant that analyzes resume text and extracts important candidate information.The system identifies:
* Programming languages
* Technologies and frameworks
* Professional skills
The project uses text preprocessing, a knowledge base and regular expressions(regex) to detect relevant keywords from the resume.

## 2. Problem Statement
Recruiters often have to review a large number of resumes manually. Finding relevant technical skills, programming languages and technologies in each resume can be time consuming.Therefore,
the goal of this project is to develop a simple automated system that can analyze resume text and quickly identify important skills and technologies mentioned by a candidate.

## 3. Installation Instructions

### Requirements
* Python 3.x
* Visual studio code or any python supported IDE
* Streamlit
* SpaCy
No external Python libraries are required apart from Python's built-in re module.

### Steps
* Download or clone the project.
* Open the project folder in Visual Studio Code.
* Make sure these files are present:
-->Knowledge_base.py
-->Preprocessing.py
-->Extractor.py
-->main.py
-->dashboard.py
-->requirements.txt
-->README.md
* Open the terminal in the project folder.
* Install the required packages:
-->pip install -r requirements.txt
-->Run the web dashboard: streamlit run dashboard.py
* Open the local link shown in the terminal, usually:
http://localhost:8501
* Paste resume text into the dashboard and click Analyze Resume.

## 4. Dataset Used
This project does not use an external dataset.It uses a manually created knowledge base containing commonly used:
* Programming languages
* Technologies
* Frameworks
* AI/ML concepts
* Technical skills
* Professional skills
The knowledge base is stored in Knowledge_base.py using Python dictionaries.
Example:
LANGUAGES = {
    "python": "Python",
    "java": "Java",
    "c++": "C++"
}
This approach was chosen to create a lightweight prototype without requiring a large training dataset.

## 5. Methodology
The system follows the following pipeline:
Resume Text--> Text Preprocessing-->Normalization-->Keyword-->Matching-->Category-->Identification-->Duplicate Removal-->Final Results

### Step 1: Input
The user enters resume text through the terminal.
### Step 2: Preprocessing
The input text is cleaned using the preprocess_text() function.
The preprocessing stage:
* Converts text to lowercase
* Normalizes variations such as nodejs and node js
* Normalizes terms such as scikit learn
* Removes unnecessary characters
* Removes repeated spaces
### Step 3: Knowledge Base
The system contains three main categories:
LANGUAGES
TECHNOLOGIES
SKILLS
Each category contains keywords and their corresponding display names.
### Step 4: Keyword Matching
The RecruitmentExtractor searches the processed resume for keywords from the knowledge base.
Regular expressions are used to identify matching words and phrases.
### Step 5: Categorization
When a keyword is found, it is placed into the appropriate category:
Python-->Languages
TensorFlow-->Technologies
Machine Learning-->Skills
### Step 6: Duplicate Removal
Duplicate results are removed so that the same skill or technology is displayed only once.
### Step 7: Output
The final results are displayed as:
Languages:
[...]
Technologies:
[...]
Skills:
[...]
## 6. Technologies Used

### Programming Language
* Python
### Framework
* Streamlit - web dashboard interface
### Libraries
* spaCy - natural language processing support
* re - regular expressions
### Python Concepts
* Dictionaries
* Functions
* Classes and objects
* Loops
* Conditional statements
* Lists
* Regular expressions
* String processing

### Libraries
* re — Python's built in regular expression module

### Development Environment
* Visual Studio Code

## 7. Results

The system successfully extracts relevant information from the provided resume text.
For example, if input is:
I worked in the AI/ML department and developed CNN models using Python.I have experience with TensorFlow, NumPy and Pandas.I also have knowledge of machine learning, computer vision,problem solving and teamwork.

The system produces categorized results similar to:

Languages:
['Python']
Technologies:
['TensorFlow', 'NumPy', 'Pandas',
'Convolutional Neural Network']
Skills:
['AI/ML', 'Machine Learning',
 'Computer Vision', 'Problem Solving',
 'Teamwork']

The system therefore demonstrates the basic functionality of automated resume skill extraction.

## 8. Challenges Faced

### 1. Handling Different Representations of the Same Technology
The same technology can be written in different ways.
For example:
node js
nodejs
node.js

These variations are to be normalized so they can be recognized as the same technology.
### 2. Matching Multi Word Skills
Some skills contain multiple words such as:
machine learning
computer vision
data structures
object oriented programming

The extraction system needs to correctly identify these phrases.

### 3. Avoiding Duplicate Results
A keyword may appear multiple times in a resume.The system therefore removes duplicate results before displaying the final output.

### 4. Creating the Knowledge Base
Since no external dataset is used, the project requires a manually created knowledge base containing relevant languages, technologies and skills.

### 5. Limitations of Keyword Matching
The current system relies mainly on predefined keywords. Therefore, it may not recognize a skill if it is written in an unexpected form or is not present in the knowledge base.

## 9. Future Improvements
The current project can be expanded into a more advanced recruitment assistant.
Possible improvements include:
* Resume PDF and DOCX file support
* Automatic resume parsing
* Named Entity Recognition (NER)
* Machine Learning based skill extraction
* Job description analysis
* Candidate job matching
* Candidate ranking and scoring
* Education and experience extraction
* Database integration
* Web based interface
* More comprehensive knowledge base
* Use of advanced NLP models
* Semantic similarity between resumes and job descriptions

These improvements would make the system more flexible than simple keyword based extraction.

## Project Structure

AI_Recruitment_Extractor
--> Knowledge_base.py
--> Preprocessing.py
--> Extracter.py
--> main.py
--> README.md

### File Responsibilities
File                | Purpose                                   |
| Knowledge_base.py | Stores languages, technologies and skills |
| Preprocessing.py  | Cleans and normalizes input text          |
| Extracter.py      | Performs keyword extraction               |
| main.py           | Takes user input and displays results     |
| README.md         | Project documentation                     |

## Conclusion

The AI Recruitment Resume Extractor provides a simple foundation for automated resume screening.It demonstrates how Python, text preprocessing, regular expressions, dictionaries, and basic NLP techniques can be combined to extract useful information from resumes.

Although the current version uses predefined keyword matching, it can serve as a foundation for developing a more advanced AI-powered recruitment system.

## Screenshots
![alt text](image.png)

## Live Demo
[Open the AI Resume Analyzer](https://airecruiternlp-novkwskg7b2clcrrmet7r7.streamlit.app/)
