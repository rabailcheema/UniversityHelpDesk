import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def load_json(filename):
    filepath = os.path.join(DATA_DIR, filename)

    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def load_students():
    return load_json("students.json")


def load_courses():
    return load_json("courses.json")


def load_fees():
    return load_json("fees.json")


def load_hostels():
    return load_json("hostel.json")


def load_faqs():
    return load_json("faq.json")