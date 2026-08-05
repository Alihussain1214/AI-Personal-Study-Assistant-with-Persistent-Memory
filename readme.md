# AI Personal Study Assistant with Persistent Memory

An AI-powered Study Assistant built with **Streamlit** and **Google Gemini API** that remembers important information about the user across multiple sessions. The assistant stores long-term memories such as study subjects, weak topics, exam dates, deadlines, and study goals to provide personalized study recommendations.

---

## Features

- AI-powered chatbot using Google Gemini
- Persistent memory across sessions
- Automatically remembers:
  - Study subjects
  - Weak topics
  - Strong topics
  - Exam dates
  - Assignment deadlines
  - Study goals
  - Preferred study time
- Updates memories when information changes
- Retrieves relevant memories before generating responses
- Interactive chat interface built with Streamlit
- JSON-based persistent storage
- Clean and modular Python code

---

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- JSON (Persistent Memory Storage)
- python-dotenv

---

## Project Structure

```
AI-Personal-Study-Assistant-with-Persistent-Memory/
│
├── app.py                 # Streamlit user interface
├── llm.py                 # Gemini API integration
├── memory.py              # Memory storage functions
├── memory_handler.py      # Memory extraction and update logic
├── prompts.py             # Prompt templates
├── memories.json          # Persistent memory database
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Alihussain1214/AI-Personal-Study-Assistant-with-Persistent-Memory.git
```

### Move into the project

```bash
cd AI-Personal-Study-Assistant-with-Persistent-Memory
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## How It Works

1. The user enters a message in the Streamlit chat interface.
2. The assistant identifies important long-term information (such as subjects, deadlines, or weak topics).
3. Important information is stored in `memories.json`.
4. Before answering a new question, the assistant searches for relevant memories.
5. Stored memories are included as context when generating a response.
6. Gemini generates a personalized answer based on both the user's question and stored memories.

---

## Memory Strategy

### Stored Information

- Name
- Age
- Location
- Study Subjects
- Weak Topics
- Strong Topics
- Exam Dates
- Assignment Deadlines
- Study Goals
- Preferred Study Time

### Memory Update

If the user changes previously stored information, the old memory is replaced with the latest value.

Example:

**User**

```
My exam is on August 15.
```

Stored Memory

```
Exam Date: August 15
```

Later...

**User**

```
My exam has been moved to August 20.
```

Updated Memory

```
Exam Date: August 20
```

---

## Example Conversation

### User

```
I am studying Artificial Intelligence.
```

Memory Saved

```
Subject: Artificial Intelligence
```

---

### User

```
I am weak in Machine Learning.
```

Memory Saved

```
Weak Topic: Machine Learning
```

---

### User

```
My exam is next Monday.
```

Memory Saved

```
Exam Date: Next Monday
```

---

### Next Day

**User**

```
What should I study today?
```

**Assistant**

```
Since you are studying Artificial Intelligence and Machine Learning is one of your weak topics, I recommend revising Machine Learning first because your exam is approaching.
```

---

## Future Improvements

- SQLite database support
- Vector database integration
- Semantic memory retrieval
- Multiple user accounts
- Study reminders
- Calendar integration
- Progress tracking dashboard
- Voice interaction

---

## Learning Outcomes

This project demonstrates:

- Streamlit application development
- Google Gemini API integration
- Persistent memory implementation
- Prompt engineering
- JSON data storage
- Modular Python programming
- Context-aware AI conversations

---

## Author

**Ali Hussain**

BS Artificial Intelligence

AIR University Islamabad

GitHub: https://github.com/Alihussain1214

---

## License

This project is developed for educational and internship purposes.Task 5  https://github.com/Alihussain1214/AI-Personal-Study-Assistant-with-Persistent-Memory                                                                                                                                                  
