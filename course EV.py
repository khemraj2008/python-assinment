print("=== Course Enrollment Verification ===")
courses = ["Math", "Physics", "Chemistry", "Biology"]

course = input("Enter course name: ")

if course in courses:
    print("✅ You are enrolled in this course")
else:
    print("❌ Course not found")