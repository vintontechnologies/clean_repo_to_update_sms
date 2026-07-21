# 🎓 Matanomane School Management System

A modern, comprehensive, and scalable School Management System built with **Django**. The system streamlines school administration, student management, academic records, examinations, reporting, and student self-service through a secure portal.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Django](https://img.shields.io/badge/Django-6.0-success)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 📖 Overview

The **Matanomane School Management System** is designed to simplify day-to-day school operations by providing a centralized platform for administrators, teachers, accountants, parents, and students.

The system offers role-based access, academic management, examination processing, student report generation, and a dedicated student portal.

---

## ✨ Features

### 👨‍💼 Administration

- Student Admission Management
- Teacher Management
- Class & Stream Management
- Subject Management
- Academic Year & Term Management
- User Account Management
- School Settings
- Role-based Access Control

### 👨‍🏫 Teachers

- Subject Allocation
- Class Allocation
- Student Assessment
- Result Entry
- Performance Tracking

### 👨‍🎓 Students

- Secure Student Login
- Personal Dashboard
- View Subjects
- View Examination Results
- View Report Cards
- Change Password
- Download Academic Reports *(In Progress)*

### 📚 Academic Management

- Subject Allocation
- Teacher Allocation
- Examination Management
- Result Processing
- Automatic Grade Calculation
- Position Calculation
- Student Result Summary

### 📊 Reports

- Student Report Cards
- Examination Reports
- Academic Performance Summary
- Printable Reports
- PDF Export *(Coming Soon)*

### 💰 Finance *(Upcoming)*

- Fee Structures
- Student Fee Statements
- Payment Tracking
- Outstanding Balances

### 📅 Attendance *(Upcoming)*

- Daily Attendance
- Attendance Analytics
- Attendance Reports
- Student Attendance Portal

---

# 🏗 Project Structure

```
matanomane_school_management_system/
│
├── accounts/
├── students/
├── teachers/
├── classes/
├── subjects/
├── examinations/
├── attendance/
├── fees/
├── reports/
├── communications/
├── parents/
├── dashboard/
├── student_portal/
├── core/
├── templates/
├── media/
├── static/
└── manage.py
```

---

# 🛠 Technology Stack

- Python 3.14
- Django 6
- SQLite *(Development)*
- MySQL *(Production Ready)*
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Django ORM
- Pillow
- WeasyPrint *(Planned)*
- Git & GitHub

---

# 🔐 User Roles

- Super Administrator
- School Administrator
- Teacher
- Student
- Parent *(Upcoming)*
- Accountant *(Upcoming)*

---

# 📸 Student Portal

Students can:

- Login using Admission Number
- View Dashboard
- View Subjects
- View Examination Results
- View Academic Report Cards
- Change Password
- Logout Securely

---

# 📊 Examination Module

Supports:

- Multiple Exam Types
- Academic Year & Term
- Subject Results
- Automatic Grade Generation
- Remarks
- Position Calculation
- Student Result Summary

---

# 📄 Report Cards

The system generates professional report cards containing:

- School Information
- Student Information
- Subject Results
- Total Marks
- Average Marks
- Grade
- Position
- Teacher Remarks
- Headteacher Remarks
- Promotion Status

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/Vinnie-kyalo/school_management_SAAS.git
```

```bash
cd school_management_SAAS
```

---

## Create Virtual Environment

```bash
python -m venv vinnie_venv
```

Linux

```bash
source vinnie_venv/bin/activate
```

Windows

```bash
vinnie_venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run Server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

# 📌 Current Progress

### ✅ Completed

- Authentication
- Student Admission
- Teacher Management
- Class Management
- Subject Allocation
- Teacher Allocation
- Student Dashboard
- Student Subjects
- Examination Module
- Student Results
- Report Cards
- School Settings
- Professional UI
- Print-ready Reports

### 🚧 In Progress

- PDF Report Generation
- Attendance System
- Fee Management
- Parent Portal
- Notifications
- SMS & Email Integration
- Performance Analytics

---

# 📅 Roadmap

- PDF Report Cards
- Attendance Dashboard
- Fee Payment Portal
- Parent Portal
- Timetable Module
- Library Management
- SMS Notifications
- Email Notifications
- REST API
- Mobile Application
- Multi-School SaaS Deployment

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Developer

**Vincent Kyalo**

Software Engineer | Full Stack Django Developer

GitHub:
https://github.com/Vinnie-kyalo

---

## ⭐ Support

If you like this project, don't forget to ⭐ star the repository!

It helps others discover the project and motivates continued development.

---

## 🚀 Future Vision

The long-term goal is to transform this project into a **cloud-based multi-tenant School Management SaaS** where multiple schools can securely manage their operations from a single platform.

This includes:

- Multi-school support
- Online admissions
- Parent & student mobile apps
- Online fee payments
- AI-powered academic analytics
- Real-time notifications
- Cloud deployment
- REST APIs
- Enterprise-grade security

**Building the future of digital education management.**
