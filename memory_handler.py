from llm import extract_memory
from memory import add_memory, get_all_memories, update_memory


def process_user_message(user_message):
    """
    Extract important facts from the user's message
    and store/update them.
    """

    extracted_memory = extract_memory(user_message)

    # Ignore if nothing important
    if extracted_memory == "NONE":
        return

    memories = get_all_memories()

    # Categories that should replace previous values
    replace_categories = [
        "Name:",
        "Age:",
        "Location:",
        "Subject:",
        "Weak Topic:",
        "Strong Topic:",
        "Exam Date:",
        "Deadline:",
        "Study Goal:",
        "Preferred Study Time:"
    ]

    for category in replace_categories:

        if extracted_memory.startswith(category):

            for memory in memories:

                if memory.startswith(category):
                    update_memory(memory, extracted_memory)
                    return

    # Otherwise add as a new memory
    add_memory(extracted_memory)