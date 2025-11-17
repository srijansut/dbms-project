# 📘 Student Attendance Management System

A simple **Student Attendance Management System** built as a DBMS project.  
The system allows faculty to manage student records and mark/view attendance in an organized way.

---

## ✨ Features

- 👨‍🏫 **Admin / Teacher Login**
  - Secure login for teacher/admin accounts.
  - Only authenticated users can access attendance pages.

- 🎓 **Student Management**
  - Add new students with details (Name, Roll No, Branch, Semester, Section).
  - View list of all registered students.
  - Update or delete student details.

- ✅ **Attendance Management**
  - Mark daily attendance (Present/Absent) for a selected class.
  - Store attendance date-wise in the database.
  - Prevent duplicate attendance entries for the same date.

- 📊 **Reports & View**
  - View attendance of a particular student over a date range.
  - View class-wise attendance for a specific date.
  - Percentage calculation (Total classes vs Present).

- 🗄️ **Database-Backed**
  - Proper use of tables, primary keys, foreign keys and constraints.
  - Demonstrates DBMS concepts like normalization, relationships, and querying.

---

## 🧱 Tech Stack (Customise as per your project)

- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Backend:**  
  - Option 1: Python (Flask)  
  - Option 2: PHP  
  - Option 3: Node.js (Express)
- **Database:** MySQL / PostgreSQL / SQLite
- **Platform (for development/demo):** Replit / Localhost (XAMPP / WAMP / etc.)

> ✏️ _Update this section according to what you actually used in your project._

---

## 📂 Project Structure (Example)

```bash
student-attendance-management-system/
├─ README.md
├─ requirements.txt / package.json / composer.json   # depends on tech stack
├─ app.py / index.php / server.js                    # main server file
├─ /templates or /views
│   ├─ login.html
│   ├─ dashboard.html
│   ├─ students.html
│   ├─ mark_attendance.html
│   └─ view_attendance.html
├─ /static
│   ├─ css/
│   ├─ js/
│   └─ images/
└─ /database
    └─ attendance_db.sql
