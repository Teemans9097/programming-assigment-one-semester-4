# 📚 Async Library Management System

## 📌 Project Description

This project is a Library Management System built using Python and asyncio. It simulates how a real API works by handling multiple user requests concurrently without using FastAPI.

The system allows students to register, request books, and return them, while an admin manages approvals. It also handles situations where books are limited by using a waiting list.

---

## 🚀 Features

* User Registration
* Book Management (Add/View Books)
* Borrow Request System
* Admin Approval System
* Book Return Functionality
* Waiting List for Unavailable Books
* JSON File Storage
* Asynchronous Request Handling using asyncio

---

## 🧠 Technologies Used

* Python
* asyncio
* JSON (for data storage)

---

## 📂 Project Structure

* users.json → stores user data
* books.json → stores book records
* requests.json → stores borrow requests
* main.py → main system code

---

## ▶️ How to Run

1. Install Python (3.8 or above)
2. Save the code as main.py
3. Open terminal in the project folder
4. Run:
   python main.py

---

## ⚙️ How the System Works

* Users register into the system
* Admin adds books
* Users request books
* If available → request is sent for approval
* If not available → user joins waiting list
* Admin approves request → book is issued
* When returned → next user in queue gets priority

---

## 🌍 SDG Integration

This project supports **Quality Education (SDG 4)** by improving access to learning materials through an efficient digital library system.

---

## 🧩 Future Improvements

* Web interface (frontend)
* Database integration (MySQL/PostgreSQL)
* Authentication system with passwords
* Email notification for approvals

---

## 👤 Author

Samba Mansaray
