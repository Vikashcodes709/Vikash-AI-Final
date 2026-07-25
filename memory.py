import json
import os

MEMORY_FILE = "memory.json"


def load_memory():

    if os.path.exists(MEMORY_FILE):

        try:

            with open(MEMORY_FILE, "r", encoding="utf-8") as file:

                return json.load(file)

        except:

            return []

    return []


def save_memory(messages):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            messages,
            file,
            ensure_ascii=False,
            indent=4
        )