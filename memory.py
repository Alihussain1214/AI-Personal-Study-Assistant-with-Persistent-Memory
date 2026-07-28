import json
import os

MEMORY_FILE = "memories.json"


def load_memories():
    """
    Load all memories from the JSON file.
    """

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []


def save_memories(memories):
    """
    Save memories to the JSON file.
    """

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4)


def add_memory(memory):
    """
    Add or update a memory.
    """

    memories = load_memories()

    # Avoid duplicates
    if memory not in memories:
        memories.append(memory)

    save_memories(memories)


def search_memory(query):
    """
    Return memories related to the user's query.
    Simple keyword matching.
    """

    memories = load_memories()

    query = query.lower()

    relevant = []

    for memory in memories:

        text = memory.lower()

        # Direct match
        if query in text:
            relevant.append(memory)
            continue

        # Keyword match
        query_words = query.split()

        for word in query_words:
            if word in text:
                relevant.append(memory)
                break

    return relevant


def update_memory(old_memory, new_memory):
    """
    Replace an old memory with a new one.
    """

    memories = load_memories()

    if old_memory in memories:
        index = memories.index(old_memory)
        memories[index] = new_memory
    else:
        memories.append(new_memory)

    save_memories(memories)


def delete_memory(memory):
    """
    Delete a memory.
    """

    memories = load_memories()

    if memory in memories:
        memories.remove(memory)

    save_memories(memories)


def get_all_memories():
    """
    Return all stored memories.
    """

    return load_memories()


def clear_memory():
    """
    Remove all memories.
    """

    save_memories([])