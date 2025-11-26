# 🟣 SpendScout - AI Expense Tracker

**SpendScout** is a modern, single-user expense tracking application built for the AI & Data Science curriculum. It helps users track daily spending, visualize financial habits, and manage monthly budgets efficiently without complex setup.

## 🚀 Key Features

### 📊 Data Visualization
* **Real-time Metrics:** Tracks Total Spent, Budget, and Remaining Balance.
* **Interactive Charts:** * **Donut Chart:** Spending by Category.
    * **Line Chart:** Daily spending trends.
* **Time Filters:** Filter data by specific months or view all-time history.

### 🛠️ Core Functionality
* **CRUD Operations:** Add, View, Edit, and Delete transactions easily.
* **Persistent Budget:** Set a monthly budget that is saved to the database automatically.
* **Data Export:** Download expense history as a **CSV file**.
* **Search:** Instantly search through transaction descriptions.

### 🎨 UI/UX
* **Dark Mode:** Custom "Cyberpunk" aesthetic with Neon Purple accents.
* **Responsive Dashboard:** Clean layout using Streamlit columns and tabs.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit (Python) |
| **Backend/DB** | SQLite3 |
| **Data Processing** | Pandas |
| **Visualization** | Plotly Express |

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Jay-176/SpendScout-Expense-Tracker.git](https://github.com/YourUsername/SpendScout-Expense-Tracker.git)


2. Install dependencies:

pip install -r requirements.txt


3. Run the app

python -m streamlit run app.py


Project Structure

SpendScout/
│
├── .streamlit/
│   └── config.toml      # Dark Theme Configuration
│
├── app.py               # Main Application Code
├── requirements.txt     # Python Dependencies
├── README.md            # Project Documentation
└── .gitignore           # Ignores database files

👨‍💻 Author
Jay Pandya AI & Data Science Student

Developed with ❤️ using Python & Streamlit.

