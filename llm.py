import os
from dotenv import load_dotenv
import google.generativeai as genai

from prompts import SYSTEM_PROMPT

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.6-flash")


def generate_response(user_message, memories):
    """
    Generate a response using Gemini with memory context.
    """

    memory_context = "\n".join(memories) if memories else "No memories found."

    prompt = f"""
{SYSTEM_PROMPT}

=========================
MEMORIES
=========================
{memory_context}

=========================
USER MESSAGE
=========================
{user_message}
"""

    response = model.generate_content(prompt)

    return response.text

def extract_memory(user_message):
    """
    Extract important long-term facts from the user's message.
    """

    prompt = f"""
You are a memory extraction system.

Extract ONLY important long-term facts.

Remember:

- Name
- Age
- Location
- Subject
- Weak Topic
- Strong Topic
- Exam Date
- Deadline
- Study Goal
- Preferred Study Time

Return ONLY ONE fact.

Format exactly like these examples.

Examples

User:
I am studying Artificial Intelligence.

Output:
Subject: Artificial Intelligence

----------------

User:
I am weak in Python.

Output:
Weak Topic: Python

----------------

User:
My exam is on August 20.

Output:
Exam Date: August 20

----------------

User:
I live in Lahore.

Output:
Location: Lahore

----------------

User:
Hello

Output:
NONE

----------------

User:
Thanks

Output:
NONE

----------------

User Message:

{user_message}
"""

    response = model.generate_content(prompt)

    return response.text.strip()