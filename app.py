import streamlit as st
import sqlite3
import pandas as pd
import datetime
import time
import plotly.express as px

# --- 1. APP CONFIGURATION ---
st.set_page_config(
    page_title="SpendScout", 
    page_icon="🟣", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. CUSTOM CSS (Dark Theme) ---
st.markdown("""
    <style>
    /* Global Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"], div, h1, h2, h3, p, span, label {
        font-family: 'Poppins', sans-serif;
    }

    /* Card Styling */
    div[data-testid="stMetric"] {
        background-color: #1E1E1E; 
        border: 1px solid #333;
        border-left: 5px solid #BB86FC;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
    }
    
    /* Button Styling */
    div.stButton > button {
        background-color: #BB86FC;
        color: #000000;
        border-radius: 8px;
        font-weight: 700;
        border: none;
    }
    div.stButton > button:hover {
        background-color: #9955EE;
        color: #FFFFFF;
    }

    /* Footer Styling */
    .footer {
        position: fixed; left: 0; bottom: 0; width: 100%;
        background-color: #121212; color: #888; text-align: center;
        padding: 10px; border-top: 1px solid #333; z-index: 999;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. DATABASE FUNCTIONS ---
def init_db():
    conn = sqlite3.connect('my_expenses.db')
    c = conn.cursor()
    
    # 1. Expenses Table
    c.execute('''CREATE TABLE IF NOT EXISTS expenses 
                 (id INTEGER PRIMARY KEY, date TEXT, category TEXT, amount REAL, description TEXT)''')
    
    # 2. Settings Table (To store Budget)
    c.execute('''CREATE TABLE IF NOT EXISTS settings 
                 (key TEXT PRIMARY KEY, value REAL)''')
    
    # Set default budget (5000) if it doesn't exist
    c.execute("INSERT OR IGNORE INTO settings (key, value) VALUES ('budget', 5000.0)")
    
    conn.commit()
    conn.close()

def get_budget():
    conn = sqlite3.connect('my_expenses.db')
    c = conn.cursor()
    c.execute("SELECT value FROM settings WHERE key='budget'")
    result = c.fetchone()
    conn.close()
    return result[0] if result else 5000.0

def update_budget(new_budget):
    conn = sqlite3.connect('my_expenses.db')
    c = conn.cursor()
    c.execute("UPDATE settings SET value=? WHERE key='budget'", (new_budget,))
    conn.commit()
    conn.close()

def load_data():
    conn = sqlite3.connect('my_expenses.db')
    df = pd.read_sql_query("SELECT * FROM expenses", conn)
    conn.close()
    return df

# --- THIS WAS MISSING IN YOUR CODE ---
def update_expense(id, date, category, amount, description):
    conn = sqlite3.connect('my_expenses.db')
    c = conn.cursor()
    c.execute("UPDATE expenses SET date=?, category=?, amount=?, description=? WHERE id=?", 
              (date, category, amount, description, id))
    conn.commit()
    conn.close()
# -------------------------------------

# Initialize DB on app start
init_db()

# --- 4. HEADER ---
col1, col2 = st.columns([1, 10])
with col1:
    st.image("https://img.icons8.com/?size=100&id=vkqHkGuYM8l3&format=png&color=000000", width=90)
with col2:
    st.title("SpendScout")
    st.caption("Your AI-Powered Financial Companion")

st.divider()

# --- 5. SIDEBAR (CONTROL PANEL) ---
df = load_data()
st.sidebar.markdown("### ⚙️ Control Panel")

# SAVED BUDGET LOGIC
current_budget = get_budget()
new_budget = st.sidebar.number_input("Monthly Budget (₹)", min_value=0.0, value=current_budget, step=500.0)

# If user changes the input, save it to DB immediately
if new_budget != current_budget:
    update_budget(new_budget)
    st.rerun() 

st.sidebar.divider()

# Date Filters
if not df.empty:
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.strftime('%Y-%m')
    unique_months = sorted(df['month'].unique(), reverse=True)
    
    selected_month = st.sidebar.selectbox("📅 Select Period", ["All Time"] + unique_months)
    if selected_month != "All Time":
        df = df[df['month'] == selected_month]

# --- 6. MAIN TABS ---
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "➕ Add Transaction", "📝 History"])

# === TAB 1: DASHBOARD ===
with tab1:
    if df.empty:
        st.info("No data yet. Add a transaction!")
    else:
        # Use the SAVED budget
        BUDGET = new_budget
        total_spent = df['amount'].sum()
        remaining = BUDGET - total_spent
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Spent", f"₹{total_spent:,.0f}")
        c2.metric("Budget", f"₹{BUDGET:,.0f}")
        c3.metric("Remaining", f"₹{remaining:,.0f}", delta=remaining)
        
        st.markdown("<br>", unsafe_allow_html=True) 

        col_chart1, col_chart2 = st.columns(2)
        with col_chart1:
            st.markdown("##### 🟣 By Category")
            category_totals = df.groupby("category", as_index=False)["amount"].sum()
            fig1 = px.pie(category_totals, values='amount', names='category', hole=0.5,
                          color_discrete_sequence=px.colors.sequential.RdPu_r)
            fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", 
                               font=dict(color="white"), margin=dict(t=0, b=0, l=0, r=0))
            st.plotly_chart(fig1, use_container_width=True)
            
        with col_chart2:
            st.markdown("##### 📈 Daily Trend")
            daily_trend = df.groupby("date", as_index=False)["amount"].sum()
            fig2 = px.line(daily_trend, x='date', y='amount', markers=True)
            fig2.update_traces(line_color='#BB86FC', line_width=3)
            fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", 
                               font=dict(color="white"), xaxis=dict(showgrid=False), 
                               yaxis=dict(gridcolor='#333'), margin=dict(t=20, b=20, l=0, r=0))
            st.plotly_chart(fig2, use_container_width=True)

# === TAB 2: ADD TRANSACTION ===
with tab2:
    st.markdown("### 💳 New Expense")
    with st.container():
        c1, c2 = st.columns(2)
        with c1:
            new_date = st.date_input("Date", datetime.date.today())
            new_cat = st.selectbox("Category", ["Food", "Travel", "Bills", "Shopping", "Entertainment", "Other"])
        with c2:
            new_amount = st.number_input("Amount (₹)", min_value=0.0, step=50.0)
            new_desc = st.text_input("Description", placeholder="e.g. Uber to College")

        if st.button("Save Transaction", use_container_width=True):
            if new_amount > 0:
                conn = sqlite3.connect('my_expenses.db')
                c = conn.cursor()
                c.execute("INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)", 
                          (new_date, new_cat, new_amount, new_desc))
                conn.commit()
                conn.close()
                st.toast("✅ Expense Saved!")
                time.sleep(0.5)
                st.rerun()
            else:
                st.error("Invalid amount")

# === TAB 3: HISTORY (UPDATED WITH EXPORT & EDIT) ===
with tab3:
    st.markdown("### 📜 Logs")
    if not df.empty:
        # Search Bar
        search_term = st.text_input("🔍 Search", "")
        if search_term:
            df = df[df['description'].str.contains(search_term, case=False)]
        
        # Display Table
        st.dataframe(df[['id', 'date','category','amount','description']], use_container_width=True, hide_index=True)
        
        st.divider()
        
        # 1. DOWNLOAD CSV
        st.subheader("📥 Export Data")
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="⬇️ Download as CSV",
            data=csv,
            file_name='my_expenses.csv',
            mime='text/csv',
        )
        
        st.divider()
        
        # 2. EDIT TRANSACTION
        col_edit, col_del = st.columns(2)
        
        with col_edit:
            with st.expander("✏️ Edit Transaction"):
                id_to_edit = st.selectbox("Select ID to Edit", df['id'])
                if not df[df['id'] == id_to_edit].empty:
                    curr_row = df[df['id'] == id_to_edit].iloc[0]
                    
                    with st.form("edit_form"):
                        e_date = st.date_input("New Date", pd.to_datetime(curr_row['date']))
                        
                        cat_list = ["Food", "Travel", "Bills", "Shopping", "Entertainment", "Other"]
                        curr_cat_index = cat_list.index(curr_row['category']) if curr_row['category'] in cat_list else 0
                        
                        e_cat = st.selectbox("New Category", cat_list, index=curr_cat_index)
                        e_amount = st.number_input("New Amount", value=float(curr_row['amount']), min_value=0.0)
                        e_desc = st.text_input("New Description", value=curr_row['description'])
                        
                        if st.form_submit_button("💾 Update Transaction"):
                            update_expense(id_to_edit, e_date, e_cat, e_amount, e_desc)
                            st.success("Transaction Updated!")
                            time.sleep(0.5)
                            st.rerun()
        
        # 3. DELETE TRANSACTION
        with col_del:
            with st.expander("🗑️ Delete Transaction"):
                del_id = st.selectbox("Select ID to Delete", df['id'])
                if st.button("❌ Delete Permanently"):
                    conn = sqlite3.connect('my_expenses.db')
                    c = conn.cursor()
                    c.execute("DELETE FROM expenses WHERE id=?", (del_id,))
                    conn.commit()
                    conn.close()
                    st.success("Deleted!")
                    time.sleep(0.5)
                    st.rerun()

# --- FOOTER ---
st.markdown("""
    <div class="footer">
        <p>Developed by <b>Jay Pandya</b></p>
    </div>
    """, unsafe_allow_html=True)