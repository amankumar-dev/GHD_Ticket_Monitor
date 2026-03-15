# 📊 GHD Ticket Monitor

A CLI-based IT Support Ticket Monitoring System built using **Python, PostgreSQL, NumPy, and Pandas**.  
This project simulates a real-world helpdesk environment with authentication, ticket tracking, SLA monitoring, and ETL processing.

---

## 🚀 Features

- 🔐 Role-based Authentication (Admin / User)
- 🔑 Secure password hashing using bcrypt
- 🗄 PostgreSQL database integration
- 📊 SLA tracking and ticket status monitoring
- 📥 ETL pipeline for ticket data processing
- 📈 Data transformation using NumPy & Pandas
- 🌱 Environment variable management using .env
- 🧩 Modular and scalable architecture

---

## 🏗 Project Structure

```
GHD_Ticket_Monitor/
│
├── app.py              # Main CLI application entry point
├── auth.py             # Authentication & password hashing logic
├── db.py               # Database connection & queries
├── etl.py              # ETL processing logic
├── requirements.txt    # Project dependencies
├── .env.example        # Sample environment configuration
├── .gitignore
└── README.md
```

---

## 🛠 Tech Stack

- Python 3.x
- PostgreSQL
- psycopg2
- bcrypt
- python-dotenv
- NumPy
- Pandas

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/amankumar-dev/GHD_Ticket_Monitor.git
cd GHD_Ticket_Monitor
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup PostgreSQL Database

Create database:

```sql
CREATE DATABASE ghd_ticket_monitor;
```

Create a `.env` file in root folder:

```
DB_NAME=ghd_ticket_monitor
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

### 5️⃣ Run the Application

```bash
python app.py
```

---

## 🔐 Authentication Flow

- Passwords are securely hashed using bcrypt
- Role-based system:
  - Admin → Manage users & tickets
  - User → Create & track tickets

---

## 📊 SLA Monitoring

The system calculates SLA based on:

- Created time
- Resolved time
- Issue type
- Ticket status

SLA Output:
- ✅ Within SLA
- ❌ Breached

---

## 📥 ETL Pipeline

`etl.py` handles:

- Data extraction from database
- Transformation using Pandas & NumPy
- SLA computation
- Clean formatted output

---

## 🎯 Learning Outcomes

This project demonstrates:

- Database schema design
- Secure authentication handling
- Environment configuration management
- Modular Python architecture
- Data processing with Pandas & NumPy
- Real-world SLA monitoring logic
- Clean CLI system design

---

## 🚀 Future Improvements

- REST API version (FastAPI)
- Dashboard UI (React)
- Docker containerization
- Logging system
- Unit testing with pytest
- CI/CD pipeline

---

## 👨‍💻 Author

Aman Kumar  
Portfolio: https://portfolioamankumar.vercel.app

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and feel free to fork or contribute!
