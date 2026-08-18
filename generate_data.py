import json
import os
import random

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)


def save_json(filename, data):
    """Save Python data as formatted JSON."""
    with open(f"data/{filename}", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# Step 1: Generate course data

UNIVERSITY = "Crescent Valley University"

# Programs offered at the university
PROGRAMS = [
    "BS Computer Science",
    "BS Software Engineering",
    "BS Electrical Engineering",
    "BS Biotechnology",
    "Bachelor of Business Administration"
]

# Faculty members for courses
ADVISORS = {
    "BS Computer Science": [
        "Dr. Ahmed Malik",
        "Dr. Sarah Khan"
    ],
    "BS Software Engineering": [
        "Dr. Hamza Siddiqui",
        "Dr. Sana Farooq"
    ],
    "BS Electrical Engineering": [
        "Dr. Bilal Hassan",
        "Dr. Ayesha Noor"
    ],
    "BS Biotechnology": [
        "Dr. Usman Tariq",
        "Dr. Maryam Ali"
    ],
    "Bachelor of Business Administration": [
        "Dr. Sana Farooq",
        "Dr. Hamza Siddiqui"
    ]
}

# Generate course data
courses = [
    {
        "course_code": "CS101",
        "title": "Introduction to Programming",
        "department": "Computer Science",
        "credits": 3,
        "faculty": "Dr. Ahmed Malik",
        "available_seats": 35,
        "semester_offered": "Fall",
        "prerequisite": None
    },
    {
        "course_code": "CS201",
        "title": "Data Structures",
        "department": "Computer Science",
        "credits": 3,
        "faculty": "Dr. Sarah Khan",
        "available_seats": 30,
        "semester_offered": "Fall",
        "prerequisite": "CS101"
    },
    {
        "course_code": "CS301",
        "title": "Operating Systems",
        "department": "Computer Science",
        "credits": 3,
        "faculty": "Dr. Bilal Hassan",
        "available_seats": 20,
        "semester_offered": "Spring",
        "prerequisite": "CS201"
    },
    {
        "course_code": "CS305",
        "title": "Database Systems",
        "department": "Computer Science",
        "credits": 3,
        "faculty": "Dr. Maryam Ali",
        "available_seats": 25,
        "semester_offered": "Spring",
        "prerequisite": "CS201"
    },
    {
        "course_code": "CS401",
        "title": "Artificial Intelligence",
        "department": "Computer Science",
        "credits": 3,
        "faculty": "Dr. Usman Tariq",
        "available_seats": 15,
        "semester_offered": "Fall",
        "prerequisite": "CS301"
    },
    {
        "course_code": "SE201",
        "title": "Software Engineering",
        "department": "Software Engineering",
        "credits": 3,
        "faculty": "Dr. Sana Farooq",
        "available_seats": 30,
        "semester_offered": "Fall",
        "prerequisite": None
    },
    {
        "course_code": "SE301",
        "title": "Software Design",
        "department": "Software Engineering",
        "credits": 3,
        "faculty": "Dr. Hamza Siddiqui",
        "available_seats": 25,
        "semester_offered": "Spring",
        "prerequisite": "SE201"
    },
    {
        "course_code": "EE101",
        "title": "Circuit Analysis",
        "department": "Electrical Engineering",
        "credits": 3,
        "faculty": "Dr. Ayesha Noor",
        "available_seats": 35,
        "semester_offered": "Fall",
        "prerequisite": None
    },
    {
        "course_code": "EE201",
        "title": "Digital Logic",
        "department": "Electrical Engineering",
        "credits": 3,
        "faculty": "Dr. Ahmed Malik",
        "available_seats": 28,
        "semester_offered": "Spring",
        "prerequisite": "EE101"
    },
    {
        "course_code": "EE301",
        "title": "Embedded Systems",
        "department": "Electrical Engineering",
        "credits": 3,
        "faculty": "Dr. Sarah Khan",
        "available_seats": 20,
        "semester_offered": "Fall",
        "prerequisite": "EE201"
    },
    {
        "course_code": "BT101",
        "title": "Cell Biology",
        "department": "Biotechnology",
        "credits": 3,
        "faculty": "Dr. Bilal Hassan",
        "available_seats": 40,
        "semester_offered": "Fall",
        "prerequisite": None
    },
    {
        "course_code": "BT201",
        "title": "Genetics",
        "department": "Biotechnology",
        "credits": 3,
        "faculty": "Dr. Maryam Ali",
        "available_seats": 25,
        "semester_offered": "Spring",
        "prerequisite": "BT101"
    },
    {
        "course_code": "BT301",
        "title": "Molecular Biology",
        "department": "Biotechnology",
        "credits": 3,
        "faculty": "Dr. Usman Tariq",
        "available_seats": 18,
        "semester_offered": "Fall",
        "prerequisite": "BT201"
    },
    {
        "course_code": "BBA101",
        "title": "Principles of Management",
        "department": "Business",
        "credits": 3,
        "faculty": "Dr. Sana Farooq",
        "available_seats": 40,
        "semester_offered": "Fall",
        "prerequisite": None
    },
    {
        "course_code": "BBA201",
        "title": "Marketing Fundamentals",
        "department": "Business",
        "credits": 3,
        "faculty": "Dr. Hamza Siddiqui",
        "available_seats": 35,
        "semester_offered": "Spring",
        "prerequisite": "BBA101"
    }
]
 # Save courses data to JSON
save_json("courses.json", courses)
print("✅ courses.json created!")


#Step 2: Generate student data

STUDENT_PROFILES = [
    ("Ali", "Ahmed"),
    ("Fatima", "Khan"),
    ("Hassan", "Raza"),
    ("Ayesha", "Malik"),
    ("Zain", "Ali"),
    ("Maryam", "Noor"),
    ("Omar", "Sheikh"),
    ("Sara", "Iqbal"),
    ("Bilal", "Hussain"),
    ("Hina", "Ahmed"),
    ("Usman", "Farooq"),
    ("Iqra", "Hashmi"),
    ("Talha", "Butt"),
    ("Amna", "Aslam"),
    ("Daniyal", "Chaudhry"),
    ("Laiba", "Siddiqui"),
    ("Noor", "Khan"),
    ("Ahmed", "Malik"),
    ("Sana", "Raza"),
    ("Hamza", "Ali")
]

# Program Mapping

PROGRAM_COURSES = {
    "BS Computer Science": ["CS101", "CS201", "CS301", "CS305", "CS401"],
    "BS Software Engineering": ["SE201", "SE301", "CS101", "CS201"],
    "BS Electrical Engineering": ["EE101", "EE201", "EE301"],
    "BS Biotechnology": ["BT101", "BT201", "BT301"],
    "Bachelor of Business Administration": ["BBA101", "BBA201"]
}

COURSE_PROGRESS = {
    "BS Computer Science": {
        1: ["CS101"],
        2: ["CS101", "CS201"],
        3: ["CS101", "CS201", "CS301"],
        4: ["CS101", "CS201", "CS301", "CS305"],
        5: ["CS101", "CS201", "CS301", "CS305", "CS401"],
        6: ["CS101", "CS201", "CS301", "CS305", "CS401"],
        7: ["CS101", "CS201", "CS301", "CS305", "CS401"],
        8: ["CS101", "CS201", "CS301", "CS305", "CS401"],
    },

    "BS Software Engineering": {
        1: ["CS101"],
        2: ["CS101", "SE201"],
        3: ["CS101", "SE201", "SE301"],
        4: ["CS101", "SE201", "SE301", "CS201"],
        5: ["CS101", "SE201", "SE301", "CS201"],
        6: ["CS101", "SE201", "SE301", "CS201"],
        7: ["CS101", "SE201", "SE301", "CS201"],
        8: ["CS101", "SE201", "SE301", "CS201"],
    },

    "BS Electrical Engineering": {
        1: ["EE101"],
        2: ["EE101", "EE201"],
        3: ["EE101", "EE201", "EE301"],
        4: ["EE101", "EE201", "EE301"],
        5: ["EE101", "EE201", "EE301"],
        6: ["EE101", "EE201", "EE301"],
        7: ["EE101", "EE201", "EE301"],
        8: ["EE101", "EE201", "EE301"],
    },

    "BS Biotechnology": {
        1: ["BT101"],
        2: ["BT101", "BT201"],
        3: ["BT101", "BT201", "BT301"],
        4: ["BT101", "BT201", "BT301"],
        5: ["BT101", "BT201", "BT301"],
        6: ["BT101", "BT201", "BT301"],
        7: ["BT101", "BT201", "BT301"],
        8: ["BT101", "BT201", "BT301"],
    },

    "Bachelor of Business Administration": {
        1: ["BBA101"],
        2: ["BBA101", "BBA201"],
        3: ["BBA101", "BBA201"],
        4: ["BBA101", "BBA201"],
        5: ["BBA101", "BBA201"],
        6: ["BBA101", "BBA201"],
        7: ["BBA101", "BBA201"],
        8: ["BBA101", "BBA201"],
    }
}

STUDENT_PROGRAMS = [
    "BS Computer Science",
    "BS Computer Science",
    "BS Computer Science",
    "BS Computer Science",
    "BS Computer Science",
    "BS Computer Science",

    "BS Software Engineering",
    "BS Software Engineering",
    "BS Software Engineering",
    "BS Software Engineering",

    "BS Electrical Engineering",
    "BS Electrical Engineering",
    "BS Electrical Engineering",
    "BS Electrical Engineering",

    "BS Biotechnology",
    "BS Biotechnology",
    "BS Biotechnology",

    "Bachelor of Business Administration",
    "Bachelor of Business Administration",
    "Bachelor of Business Administration"
]

PHONE_PREFIXES = [
    "300", "301", "302", "303", "304",
    "305", "306", "307", "308", "309",
    "310", "311", "312", "313", "314",
    "315", "316", "317", "318", "319"
]

HOSTEL_STATUS = [
    "Allocated",
    "Pending",
    "Not Applied"
]
#Generate Students

students = []

for i, ((first, last), program) in enumerate(
    zip(STUDENT_PROFILES, STUDENT_PROGRAMS),
    start=1):

    semester = random.randint(1, 8)
    current_year = 2026
    year_of_admission = current_year - ((semester - 1) // 2)
    phone = f"+92-{PHONE_PREFIXES[i-1]}-{random.randint(1000000,9999999)}"
    registered_courses = COURSE_PROGRESS[program][semester]

    student = {
        "student_id": f"S{i:03}",
        "name": f"{first} {last}",
        "email": f"{first.lower()}.{last.lower()}{i:03}@cvu.edu",
        "phone": phone,
        "program": program,
        "semester": semester,
        "year_of_admission": year_of_admission,
        "cgpa": round(random.uniform(2.2, 4.0), 2),
        "advisor": random.choice(ADVISORS[program]),
        "registered_courses": registered_courses,
        "hostel_status": random.choices(
    HOSTEL_STATUS,
    weights=[8, 3, 9],
    k=1
)[0]
    }

    students.append(student)

# Save students data to JSON
save_json("students.json", students)
print("✅ students.json created!")

# Step 3: Generate fees data

with open("data/students.json", "r", encoding="utf-8") as f:
    students = json.load(f)
fees = []

PROGRAM_FEES = {
    "BS Computer Science": 190000,
    "BS Software Engineering": 185000,
    "BS Electrical Engineering": 180000,
    "BS Biotechnology": 200000,
    "Bachelor of Business Administration": 170000
}

# Generate fees data for each student
for student in students:

    total_fee = PROGRAM_FEES[student["program"]]

    payment_status = random.choices(
        ["Paid", "Partial", "Pending"],
        weights=[3, 5, 2],
        k=1
    )[0]

    if payment_status == "Paid":
        paid = total_fee

    elif payment_status == "Partial":
        paid = random.randint(
            int(total_fee * 0.40),
            int(total_fee * 0.90)
        )

    else:
        paid = 0

    balance = total_fee - paid

    late_fee = 0

    if payment_status == "Pending":
     late_fee = 5000
    fees.append({
        "student_id": student["student_id"],
        "student_name": student["name"],
        "program": student["program"],
        "semester": student["semester"],
        "total_fee": total_fee,
        "paid": paid,
        "late_fee": late_fee,
        "due_date": "2026-09-15",
        "balance": balance,
        "status": payment_status
    })

# Save fees data to JSON
save_json("fees.json", fees)
print("✅ fees.json created!")

# Step 4: Generate Hostel Dataset

hostel = []

BUILDINGS = [
    "Maple Hall",
    "Oak Hall",
    "Cedar Hall",
    "Pine Hall"
]

for student in students:

    if student["hostel_status"] == "Not Applied":
        continue

    if student["hostel_status"] == "Allocated":

        room = f"{random.choice(['A','B','C'])}-{random.randint(101,320)}"

        building = random.choice(BUILDINGS)

    else:
        room = None
        building = None

    hostel.append({
        "student_id": student["student_id"],
        "student_name": student["name"],
        "building": building,
        "room": room,
        "status": student["hostel_status"]
    })

save_json("hostel.json", hostel)
print("✅ hostel.json created!")


# Step 5: Generate FAQ Dataset

faq = [
    {
        "question": "What are the library timings?",
        "keywords": ["library", "timings", "hours"],
        "answer": "The Central Library is open Monday to Saturday from 8:00 AM to 10:00 PM."
    },
    {
        "question": "How do I apply for hostel accommodation?",
        "keywords": ["hostel", "apply", "accommodation"],
        "answer": "Submit your hostel application through the student portal before the announced deadline."
    },
    {
        "question": "How can I pay my tuition fee?",
        "keywords": ["fee", "payment", "tuition"],
        "answer": "Fees can be paid through bank transfer or the CVU online student portal."
    },
    {
        "question": "What is the minimum attendance requirement?",
        "keywords": ["attendance", "classes"],
        "answer": "Students must maintain at least 75% attendance to be eligible for final examinations."
    },
    {
        "question": "How do I request an official transcript?",
        "keywords": ["transcript", "documents"],
        "answer": "Transcript requests can be submitted through Student Affairs."
    },
    {
        "question": "When does course registration open?",
        "keywords": ["registration", "courses"],
        "answer": "Course registration opens two weeks before the start of each semester."
    },
    {
        "question": "How do I replace my student ID card?",
        "keywords": ["id", "student card"],
        "answer": "Visit Student Affairs with a valid ID and pay the replacement fee."
    },
    {
        "question": "Where is the Admissions Office?",
        "keywords": ["admissions", "office"],
        "answer": "The Admissions Office is located in the Administration Building, Ground Floor."
    },
    {
        "question": "How do I apply for a scholarship?",
        "keywords": ["scholarship", "financial aid"],
        "answer": "Scholarship applications are submitted online at the start of every academic year."
    },
    {
        "question": "What are the university office hours?",
        "keywords": ["office", "hours"],
        "answer": "Administrative offices operate Monday to Friday from 9:00 AM to 5:00 PM."
    }
]

save_json("faq.json", faq)

print("✅ faq.json created!")