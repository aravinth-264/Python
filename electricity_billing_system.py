import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import hashlib
import smtplib
from email.message import EmailMessage
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import matplotlib.pyplot as plt
from openpyxl import Workbook

# ================= CONFIG =================
SENDER_EMAIL = "appdevlop.py@gmail.com"
SENDER_PASSWORD = "yvwctmqgmxydpnxk"
UNIT_RATE = 5
COMPANY_NAME = "ABC ELECTRICITY BOARD"
# ==========================================

# ================= DATABASE =================
conn = sqlite3.connect("electricity_system.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT,
    role TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS consumers (
    con_no INTEGER PRIMARY KEY,
    name TEXT,
    address TEXT,
    email TEXT,
    pre_read INTEGER DEFAULT 0
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    con_no INTEGER,
    units INTEGER,
    amount REAL,
    date TEXT
)
""")

conn.commit()

# ================= PASSWORD =================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

for user, role in [("admin", "admin"), ("staff", "staff")]:
    cursor.execute("SELECT * FROM users WHERE username=?", (user,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO users VALUES (?, ?, ?)",
                       (user, hash_password("1234"), role))
conn.commit()

# ================= EMAIL =================
def send_email(receiver_email, pdf_file):
    try:
        msg = EmailMessage()
        msg["Subject"] = "Electricity Bill"
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email
        msg.set_content("Please find your electricity bill attached.")

        with open(pdf_file, "rb") as f:
            msg.add_attachment(f.read(),
                               maintype="application",
                               subtype="pdf",
                               filename=pdf_file)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        return True
    except Exception as e:
        print("Email Error:", e)
        return False

# ================= PDF =================
def generate_pdf(c_no, name, units, amount, date):
    filename = f"Bill_{c_no}_{date}.pdf"
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f"<b>{COMPANY_NAME}</b>", styles["Title"]))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"Consumer ID: {c_no}", styles["Normal"]))
    elements.append(Paragraph(f"Name: {name}", styles["Normal"]))
    elements.append(Paragraph(f"Date: {date}", styles["Normal"]))
    elements.append(Spacer(1, 20))

    data = [
        ["Units", "Rate", "Total"],
        [units, f"₹{UNIT_RATE}", f"₹{amount}"]
    ]

    table = Table(data, colWidths=[2*inch]*3)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.grey),
        ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("ALIGN", (1,1), (-1,-1), "CENTER")
    ]))

    elements.append(table)
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("<b>Thank You!</b>", styles["Normal"]))

    doc.build(elements)
    return filename

# ================= GUI =================
root = tk.Tk()
root.title("Electricity Billing System")
root.geometry("900x600")
root.configure(bg="#f4f6f9")

current_user = None
current_role = None

def styled_button(parent, text, command):
    return tk.Button(parent, text=text, command=command,
                     bg="#1f6aa5", fg="white",
                     font=("Segoe UI", 11, "bold"),
                     width=25, height=2)

# ================= ADD CONSUMER =================
def add_consumer():
    win = tk.Toplevel(root)
    win.title("Add Consumer")

    tk.Label(win, text="Name").pack()
    name = tk.Entry(win); name.pack()

    tk.Label(win, text="Address").pack()
    addr = tk.Entry(win); addr.pack()

    tk.Label(win, text="Email").pack()
    email = tk.Entry(win); email.pack()

    def save():
        name_val = name.get().strip()
        addr_val = addr.get().strip()
        email_val = email.get().strip()

        if not name_val or not addr_val or not email_val:
            messagebox.showerror("Error", "All fields required")
            return

        if "@" not in email_val:
            messagebox.showerror("Error", "Enter valid email")
            return

        cursor.execute("SELECT MAX(con_no) FROM consumers")
        last = cursor.fetchone()[0]
        new_id = last + 1 if last else 100

        cursor.execute("""
            INSERT INTO consumers (con_no, name, address, email, pre_read)
            VALUES (?, ?, ?, ?, ?)
        """, (new_id, name_val, addr_val, email_val, 0))

        conn.commit()
        messagebox.showinfo("Success", f"Consumer ID: {new_id}")
        win.destroy()

    tk.Button(win, text="Save", command=save).pack(pady=5)

# ================= GENERATE BILL (UPDATED FLOW) =================
def generate_bill():
    win = tk.Toplevel(root)
    win.title("Generate Bill")
    win.geometry("350x350")

    tk.Label(win, text="Consumer ID").pack(pady=5)
    cid_entry = tk.Entry(win)
    cid_entry.pack()

    previous_label = tk.Label(win, text="", fg="blue")
    previous_label.pack(pady=5)

    tk.Label(win, text="Current Reading").pack(pady=5)
    reading_entry = tk.Entry(win, state="disabled")
    reading_entry.pack()

    generate_btn = tk.Button(win, text="Generate", state="disabled")
    generate_btn.pack(pady=15)

    def check_consumer():
        consumer_id = cid_entry.get().strip()

        if not consumer_id.isdigit():
            messagebox.showerror("Error", "Enter valid Consumer ID")
            return

        cursor.execute(
            "SELECT name, pre_read, email FROM consumers WHERE con_no=?",
            (int(consumer_id),)
        )

        data = cursor.fetchone()

        if not data:
            messagebox.showerror("Error", "Consumer Not Found")
            return

        name, previous, email = data

        previous_label.config(
            text=f"Previous Reading: {previous}\nName: {name}"
        )

        reading_entry.config(state="normal")
        generate_btn.config(state="normal")

    def calculate():
        consumer_id = cid_entry.get().strip()
        current_reading = reading_entry.get().strip()

        if not current_reading.isdigit():
            messagebox.showerror("Error", "Enter valid numeric reading")
            return

        cursor.execute(
            "SELECT name, pre_read, email FROM consumers WHERE con_no=?",
            (int(consumer_id),)
        )

        name, previous, email = cursor.fetchone()

        previous = int(previous)
        current = int(current_reading)
        units = current - previous

        if units < 0:
            messagebox.showerror("Error",
                                 "Current reading must be greater than previous")
            return

        amount = units * UNIT_RATE
        date = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            "UPDATE consumers SET pre_read=? WHERE con_no=?",
            (current, int(consumer_id))
        )

        cursor.execute(
            "INSERT INTO bills (con_no, units, amount, date) VALUES (?, ?, ?, ?)",
            (int(consumer_id), units, amount, date)
        )

        conn.commit()

        pdf = generate_pdf(consumer_id, name, units, amount, date)
        send_email(email, pdf)

        messagebox.showinfo("Success",
                            f"Bill Generated\nUnits: {units}\nAmount: ₹{amount}")
        win.destroy()

    tk.Button(win, text="Check", command=check_consumer).pack(pady=5)
    generate_btn.config(command=calculate)

# ================= MANAGE CONSUMERS =================
def manage_consumers():
    win = tk.Toplevel(root)
    win.title("Manage Consumers")
    win.geometry("700x400")

    tree = ttk.Treeview(win, columns=("ID","Name","Email"), show="headings")
    tree.pack(fill="both", expand=True)

    tree.heading("ID", text="Consumer ID")
    tree.heading("Name", text="Name")
    tree.heading("Email", text="Email")

    def load():
        tree.delete(*tree.get_children())
        cursor.execute("SELECT con_no, name, email FROM consumers")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    load()

    def delete_consumer():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("Warning", "Select a consumer")
            return

        con_id = tree.item(selected)["values"][0]

        if messagebox.askyesno("Confirm", "Delete selected consumer?"):
            cursor.execute("DELETE FROM bills WHERE con_no=?", (con_id,))
            cursor.execute("DELETE FROM consumers WHERE con_no=?", (con_id,))
            conn.commit()
            load()

    tk.Button(win, text="Delete Selected", bg="red", fg="white",
              command=delete_consumer).pack(pady=5)

# ================= REVENUE CHART =================
def show_chart():
    cursor.execute("SELECT SUM(amount) FROM bills")
    total = cursor.fetchone()[0] or 0
    plt.bar(["Revenue"], [total])
    plt.title("Total Revenue")
    plt.show()

# ================= EXPORT EXCEL =================
def export_excel():
    wb = Workbook()
    ws = wb.active
    ws.append(["Consumer ID","Units","Amount","Date"])

    cursor.execute("SELECT con_no, units, amount, date FROM bills")
    for row in cursor.fetchall():
        ws.append(row)

    wb.save("billing_report.xlsx")
    messagebox.showinfo("Exported","Excel File Created")

# ================= DASHBOARD =================
def dashboard():
    dash = tk.Frame(root, bg="#f4f6f9")
    dash.pack(fill="both", expand=True)

    tk.Label(dash, text=f"Welcome {current_user} ({current_role})",
             font=("Segoe UI", 16, "bold"),
             bg="#f4f6f9", fg="#1f6aa5").pack(pady=20)

    styled_button(dash, "Add Consumer", add_consumer).pack(pady=10)
    styled_button(dash, "Generate Bill", generate_bill).pack(pady=10)
    styled_button(dash, "Manage Consumers", manage_consumers).pack(pady=10)
    styled_button(dash, "Revenue Dashboard", show_chart).pack(pady=10)
    styled_button(dash, "Export to Excel", export_excel).pack(pady=10)
    styled_button(dash, "Logout", root.destroy).pack(pady=20)

# ================= LOGIN =================
def login():
    global current_user, current_role
    user = entry_user.get()
    pwd = hash_password(entry_pass.get())

    cursor.execute("SELECT role FROM users WHERE username=? AND password=?",
                   (user, pwd))
    data = cursor.fetchone()

    if data:
        current_user = user
        current_role = data[0]
        login_frame.pack_forget()
        dashboard()
    else:
        messagebox.showerror("Login Failed", "Invalid Credentials")

login_frame = tk.Frame(root, bg="#f4f6f9")
login_frame.pack(pady=150)

tk.Label(login_frame, text="Electricity Billing System",
         font=("Segoe UI", 18, "bold"),
         bg="#f4f6f9", fg="#1f6aa5").pack(pady=10)

tk.Label(login_frame, text="Username", bg="#f4f6f9").pack()
entry_user = tk.Entry(login_frame); entry_user.pack()

tk.Label(login_frame, text="Password", bg="#f4f6f9").pack()
entry_pass = tk.Entry(login_frame, show="*"); entry_pass.pack()

styled_button(login_frame, "Login", login).pack(pady=15)

root.mainloop()
conn.close()
