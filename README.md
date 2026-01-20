
# 🎓 Campus Event Hub

## 📌 Overview

**Campus Event Hub** is a web-based platform built using **Django** that allows colleges to manage, publish, and participate in campus events digitally. The system provides role-based access for users, enabling smooth event creation, browsing, and participation.

This project aims to centralize all campus-related events into one platform, improving communication between students and organizers.

---

## 🚀 Features

* 👤 **User Authentication**

  * Student & organizer registration and login
  * Secure authentication system

* 📅 **Event Management**

  * Create, update, and delete campus events
  * Event details including title, description, date, and venue

* 📢 **Event Discovery**

  * Students can browse and view upcoming events
  * Organized event listing

* 🗂 **Role-Based Access**

  * Event creation restricted to authorized users
  * Students can only view and participate

* 🎨 **Static & Template Support**

  * Django templates for frontend
  * Static files for styling and assets

---

## 🏗 Project Structure

```
campus_eventhub/
│
├── eventhub/          # Main Django project configuration
│
├── events/            # App handling event-related logic
│
├── users/             # App handling user authentication & profiles
│
├── templates/         # HTML templates
│
├── static/            # CSS, JS, images
│
├── db.sqlite3         # SQLite database
│
├── manage.py          # Django project runner
│
├── requirements.txt   # Project dependencies
│
├── Procfile           # Deployment configuration
│
└── .gitignore
```

---

## ⚙️ Technologies Used

* **Backend:** Python, Django
* **Frontend:** HTML, CSS (Django Templates)
* **Database:** SQLite
* **Deployment Ready:** Procfile included
* **Version Control:** Git

---

## 🔧 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd campus_eventhub
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Run the Server

```bash
python manage.py runserver
```

Open browser and visit:

```
http://127.0.0.1:8000/
```

---

## 🧪 Default Admin Access

Create a superuser to access Django admin:

```bash
python manage.py createsuperuser
```

Admin panel:

```
http://127.0.0.1:8000/admin/
```
