from app.database import get_connection


def create_chat(title: str = "New Chat") -> int:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chats (title) VALUES (?)",
        (title,)
    )

    chat_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return chat_id


def get_chats():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, created_at
        FROM chats
        ORDER BY created_at DESC
    """)

    chats = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return chats


def get_messages(chat_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, content, created_at
        FROM messages
        WHERE chat_id = ?
        ORDER BY created_at ASC
    """, (chat_id,))

    messages = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return messages


def add_message(chat_id: int, role: str, content: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO messages (chat_id, role, content)
        VALUES (?, ?, ?)
    """, (chat_id, role, content))

    conn.commit()
    conn.close()


def update_chat_title(chat_id: int, title: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE chats
        SET title = ?
        WHERE id = ?
    """, (title, chat_id))

    conn.commit()
    conn.close()