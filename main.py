import asyncio
import json
import os
from datetime import datetime

#  FILE HANDLING 


USERS_FILE = "users.json"
BOOKS_FILE = "books.json"
REQUESTS_FILE = "requests.json"

def load_data(file):
    if not os.path.exists(file):
        return {}
    with open(file, "r") as f:
        return json.load(f)

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


#  MODELS 
class User:
    def __init__(self, username, role="student"):
        self.username = username
        self.role = role


class Book:
    def __init__(self, book_id, title, copies):
        self.book_id = book_id
        self.title = title
        self.copies = copies
        self.available = copies
        self.waiting_list = []


#  LIBRARY SYSTEM 
class LibrarySystem:

    def __init__(self):
        self.users = load_data(USERS_FILE)
        self.books = load_data(BOOKS_FILE)
        self.requests = load_data(REQUESTS_FILE)

    #  USER 
    async def register_user(self, username):
        await asyncio.sleep(1)
        if username in self.users:
            print("❌ User already exists")
            return
        self.users[username] = {"role": "student"}
        save_data(USERS_FILE, self.users)
        print(f"✅ {username} registered successfully")

    #  BOOK 
    async def add_book(self, book_id, title, copies):
        await asyncio.sleep(1)
        if book_id in self.books:
            print("❌ Book already exists")
            return
        self.books[book_id] = {
            "title": title,
            "copies": copies,
            "available": copies,
            "waiting_list": []
        }
        save_data(BOOKS_FILE, self.books)
        print(f"📚 Book '{title}' added")

    async def view_books(self):
        await asyncio.sleep(1)
        print("\n📚 Available Books:")
        for book_id, book in self.books.items():
            print(f"{book_id} | {book['title']} | Available: {book['available']}")

    #  BORROW 
    async def request_book(self, username, book_id):
        await asyncio.sleep(2)

        if book_id not in self.books:
            print("❌ Book not found")
            return

        book = self.books[book_id]

        if book["available"] > 0:
            request_id = f"REQ{len(self.requests)+1}"
            self.requests[request_id] = {
                "user": username,
                "book_id": book_id,
                "status": "pending",
                "date": str(datetime.now())
            }
            save_data(REQUESTS_FILE, self.requests)
            print(f"⏳ Request sent for approval (ID: {request_id})")
        else:
            book["waiting_list"].append(username)
            save_data(BOOKS_FILE, self.books)
            print("⚠️ Book unavailable. Added to waiting list")

    #  ADMIN 
    async def approve_request(self, request_id):
        await asyncio.sleep(1)

        if request_id not in self.requests:
            print("❌ Request not found")
            return

        request = self.requests[request_id]
        book = self.books[request["book_id"]]

        if book["available"] > 0:
            book["available"] -= 1
            request["status"] = "approved"

            save_data(BOOKS_FILE, self.books)
            save_data(REQUESTS_FILE, self.requests)

            print(f"✅ Request {request_id} approved")
        else:
            print("❌ No books available")

    #  RETURN 
    async def return_book(self, username, book_id):
        await asyncio.sleep(1)

        if book_id not in self.books:
            print("❌ Book not found")
            return

        book = self.books[book_id]
        book["available"] += 1

        # Give book to next person in waiting list
        if book["waiting_list"]:
            next_user = book["waiting_list"].pop(0)
            print(f"📢 Book reserved for {next_user}")

        save_data(BOOKS_FILE, self.books)
        print(f"🔄 {username} returned {book_id}")


#  DEMO RUN 
async def main():
    system = LibrarySystem()

    # Register users
    await system.register_user("Samba")
    await system.register_user("John")

    # Add book
    await system.add_book("B001", "Python Basics", 1)

    # View books
    await system.view_books()

    # Multiple users request same book (async simulation)
    await asyncio.gather(
        system.request_book("Samba", "B001"),
        system.request_book("John", "B001")
    )

    # Admin approves first request
    await system.approve_request("REQ1")

    # Return book
    await system.return_book("Samba", "B001")

    # View again
    await system.view_books()


if __name__ == "__main__":
    asyncio.run(main())