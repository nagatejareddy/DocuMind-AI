import sqlite3

class ChatDatabase:

    def __init__(self):

        self.conn = sqlite3.connect(

            "chat_history.db",

            check_same_thread=False

        )

        self.cursor = self.conn.cursor()

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS chats(

            id INTEGER PRIMARY KEY,

            question TEXT,

            answer TEXT,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

        )

        """)

        self.conn.commit()

    def save(self, question, answer):

        self.cursor.execute(

            """

            INSERT INTO chats(question,answer)

            VALUES(?,?)

            """,

            (question, answer)

        )

        self.conn.commit()