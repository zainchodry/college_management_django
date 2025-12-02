
# College Management System (Django + Templates)

A complete **College Management System** built using **Django**, featuring roles for **Students** and **Teachers**, with full admission workflow, course application, approval system, templates, authentication, and dashboard functionality.

---

## 🚀 Features

### 🔐 Accounts App
- User registration (Student/Teacher)
- Login / Logout
- Role-based redirection
- Custom login view with `get_success_url()`
- Protected views using role-based checks

### 🎓 Student Features
- Student admission form
- Student dashboard
- View all available courses
- Apply for courses
- Track application status
- Edit/Delete their own applications (optional)

### 👨‍🏫 Teacher Features
- Teacher dashboard
- View all course applications
- Approve or reject student applications
- Edit student applications
- Delete student applications

### 📚 Courses App
- Add courses
- Edit courses
- Delete courses
- List courses

### 🖥 Templates (HTML)
- Base template with Bootstrap
- Dynamic navbar based on user role
- Login & Register pages
- Student dashboard
- Teacher dashboard
- Admission form
- Apply course page
- Course list & forms

---

## 🏗 Project Structure

```
college_management/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── templates/accounts/
│
├── students/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/students/
│
├── teachers/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/teachers/
│
├── courses/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/courses/
│
├── templates/
│   ├── base.html
│
├── static/
│
├── manage.py
└── requirements.txt
```

---

## ⚙ Installation Instructions

### 1️⃣ Clone the Project
```
git clone https://github.com/zainchodry/college_management_django.git
cd college_management_django
```

### 2️⃣ Create Virtual Environment
```
python3 -m vvenv venv
source venv/bin/activate     # Linux/macOS
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies
```
pip install -r requirements.txt
```

Or manually install:
```
pip install django
```

### 4️⃣ Apply Migrations
```
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser
```
python manage.py createsuperuser
```

### 6️⃣ Run Server
```
python manage.py runserver
```

---

## 🔐 User Roles

### Student
- Registers as Student
- Fills admission form
- Views dashboard
- Applies for courses

### Teacher
- Registers as Teacher
- Views student applications
- Approves / Rejects / Edits / Deletes applications

---

## 🔁 Authentication Flow

### **Login Redirect Logic**
Handled via:
```python
def get_success_url(self):
    user = self.request.user
    if user.role == 'student':
        return reverse_lazy('student_dashboard')
    return reverse_lazy('teacher_dashboard')
```

In **settings.py**, keep:
```python
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/accounts/login/'
```

---

## 📝 Admin Panel

Visit:
```
http://127.0.0.1:8000/admin/
```

You can manage:
- Users
- Courses
- Student admission records
- Applications

---

## 📂 Templates Included

- `base.html`
- `login.html`
- `register.html`
- `student_dashboard.html`
- `teacher_dashboard.html`
- `admission_form.html`
- `apply_course.html`
- `course_list.html`
- `course_form.html`
- `edit_application.html`

---

## 🧪 API / URL Endpoints

### Accounts
```
/register
/accounts/login/
/logout
```

### Students
```
/student/admission/
/student/dashboard/
/student/apply-course/
```

### Teachers
```
/teacher/dashboard/
/teacher/approve/<id>/
/teacher/reject/<id>/
/teacher/edit_application/<id>/
/teacher/delete_application/<id>/
```

### Courses
```
/courses/
/courses/add/
/courses/edit/<id>/
/courses/delete/<id>/
```

---

## 📦 Requirements File

```
Django==5.0
```

---

## 🧑‍💻 Author

**Zain Razzaq**  
Feel free to modify and expand this project.

---

## 📄 License

This project is free to use for learning and college purposes.

---
