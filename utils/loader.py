import json

def load_courses(path):
    with open(path, "r") as file:
        return json.load(file)


def load_student(path):
    with open(path, "r") as file:
        return json.load(file)