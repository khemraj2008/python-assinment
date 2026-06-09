print("=== Library Book Search ===")
books = ["Python", "Java", "C++", "Data Science"]

book = input("Enter book name: ")

if book in books:
    print("✅ Book is available in library")
else:
    print("❌ Book is not available")