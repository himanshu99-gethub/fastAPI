students = {
    "S001": {
        "name": "Aarav Sharma",
        "age": 20,
        "email": "aarav.sharma@example.com",
        "course": "Python",
        "marks": 92
    },
    "S002": {
        "name": "Priya Nair",
        "age": 21,
        "email": "priya.nair@example.com",
        "course": "Data Science",
        "marks": 88
    },
    "S003": {
        "name": "Rohan Verma",
        "age": 22,
        "email": "rohan.verma@example.com",
        "course": "Frontend Development",
        "marks": 85
    },
    "S004": {
        "name": "Ananya Gupta",
        "age": 20,
        "email": "ananya.gupta@example.com",
        "course": "FastAPI",
        "marks": 90
    },
    "S005": {
        "name": "Kabir Singh",
        "age": 23,
        "email": "kabir.singh@example.com",
        "course": "Digital Marketing",
        "marks": 79
    },
    "S006": {
        "name": "Meera Iyer",
        "age": 21,
        "email": "meera.iyer@example.com",
        "course": "Machine Learning",
        "marks": 95
    },
    "S007": {
        "name": "Dev Patel",
        "age": 22,
        "email": "dev.patel@example.com",
        "course": "Finance & Python",
        "marks": 84
    },
    "S008": {
        "name": "Sara Khan",
        "age": 21,
        "email": "sara.khan@example.com",
        "course": "Backend Development",
        "marks": 91
    }
}

for student_id, info in students.items():
    if info["course"]=="Python":
        print(info)
        