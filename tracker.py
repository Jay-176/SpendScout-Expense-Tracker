import sqlite3
import datetime

# --- 1. DATABASE SETUP ---
def init_db():
    # Connect to database (it creates the file if it doesn't exist)
    conn = sqlite3.connect('my_expenses.db')
    cursor = conn.cursor()
    
    # SQL Command to create table
    # We use IF NOT EXISTS so the code doesn't crash if you run it twice
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

# --- 2. ADD EXPENSE FUNCTION ---
def add_expense():
    date = datetime.date.today().strftime("%Y-%m-%d")
    category = input("Enter Category (Food, Travel, Bills): ")
    try:
        amount = float(input("Enter Amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    desc = input("Enter Description: ")

    conn = sqlite3.connect('my_expenses.db')
    cursor = conn.cursor()
    
    # SQL Injection Safe: Use ? as placeholders instead of f-strings
    cursor.execute('INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)', 
                   (date, category, amount, desc))
    
    conn.commit()
    conn.close()
    print("✅ Expense Added Successfully!")

# --- 3. VIEW SUMMARY (DATA ANALYSIS) ---
def view_summary():
    conn = sqlite3.connect('my_expenses.db')
    cursor = conn.cursor()
    
    print("\n--- 📊 SPENDING SUMMARY ---")
    
    # SQL Aggregation: Grouping data to find totals
    cursor.execute('''
        SELECT category, SUM(amount) 
        FROM expenses 
        GROUP BY category
    ''')
    
    results = cursor.fetchall() # Returns a list of tuples like [('Food', 500), ('Travel', 200)]
    
    if not results:
        print("No expenses recorded yet.")
    else:
        for row in results:
            print(f"Category: {row[0]} | Total Spent: ₹{row[1]}")
            
    conn.close()

# --- 4. MAIN MENU ---
def main():
    init_db() # Ensure DB exists
    while True:
        print("\n--- 💰 PERSONAL EXPENSE TRACKER ---")
        print("1. Add Expense")
        print("2. View Category Summary")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_summary()
        elif choice == '3':
            print("Exiting... Save money! 👋")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()