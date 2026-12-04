import sqlite3
import pandas as pd
DB_NAME = "bizassist.db"
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            service TEXT,
            budget TEXT,
            description TEXT,
            status TEXT DEFAULT 'New',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def add_lead(name, email, phone, service, budget, description):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leads
        (name, email, phone, service, budget, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        email,
        phone,
        service,
        budget,
        description
    ))

    conn.commit()
    conn.close()

def get_leads():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM leads ORDER BY id DESC",
        conn
    )

    conn.close()

    return df


def update_status(lead_id, status):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE leads SET status = ? WHERE id = ?",
        (status, lead_id)
    )

    conn.commit()
    conn.close()


def delete_lead(lead_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = ?",
        (lead_id,)
    )

    conn.commit()
    conn.close()

def get_leads_by_email(email):

    conn = sqlite3.connect(DB_NAME)

    query = """
        SELECT id, service, created_at
        FROM leads
        WHERE LOWER(email) = LOWER(?)
        ORDER BY created_at DESC
    """

    df = pd.read_sql_query(
        query,
        conn,
        params=(email.strip(),)
    )

    conn.close()

    return df

def get_lead_by_id(inquiry_id):

    conn = sqlite3.connect(DB_NAME)

    query = """
        SELECT id, name, email, phone, service,
               budget, description, status, created_at
        FROM leads
        WHERE id = ?
    """

    df = pd.read_sql_query(
        query,
        conn,
        params=(inquiry_id,)
    )

    conn.close()

    return df

def request_cancellation_by_id(inquiry_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT status FROM leads WHERE id = ?",
        (inquiry_id,)
    )

    result = cursor.fetchone()

    if result is None:
        conn.close()
        return "not_found"

    status = result[0]

    if status == "New":

        cursor.execute(
            "DELETE FROM leads WHERE id = ?",
            (inquiry_id,)
        )

        conn.commit()
        conn.close()
        return "deleted"

    elif status in ["Cancelled", "Cancellation Requested"]:
        conn.close()
        return "already_processed"

    else:

        cursor.execute(
            "UPDATE leads SET status = ? WHERE id = ?",
            ("Cancellation Requested", inquiry_id)
        )

        conn.commit()
        conn.close()
        return "requested"
