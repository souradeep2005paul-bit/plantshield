import os
import sqlite3

from config import DB_PATH


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    if os.path.exists(DB_PATH):
        return
    conn = get_db()
    conn.executescript("""
    CREATE TABLE issues(
        id INTEGER PRIMARY KEY,
        name TEXT,
        description TEXT
    );

    CREATE TABLE symptoms(
        id INTEGER PRIMARY KEY,
        issue_id INTEGER,
        text TEXT
    );

    CREATE TABLE treatments(
        id INTEGER PRIMARY KEY,
        issue_id INTEGER,
        step TEXT
    );

    INSERT INTO issues(name,description) VALUES
    ('Early Blight','Brown fungal spots on leaves'),
    ('Nitrogen Deficiency','Leaves become yellow'),
    ('Leaf Burn','Leaf edges become dry and brown');

    INSERT INTO symptoms(issue_id,text) VALUES
    (1,'brown spots'),
    (2,'yellowing'),
    (3,'dry edges');

    INSERT INTO treatments(issue_id,step) VALUES
    (1,'Remove infected leaves'),
    (1,'Apply fungicide'),
    (2,'Use nitrogen fertilizer'),
    (3,'Increase watering');
    """)
    conn.commit()
    conn.close()
