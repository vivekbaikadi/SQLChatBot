from database import get_connection

def get_schema():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT TABLE_NAME,COLUMN_NAME

    FROM INFORMATION_SCHEMA.COLUMNS

    WHERE TABLE_SCHEMA=DATABASE()

    """)

    rows = cursor.fetchall()

    schema = {}

    for table,column in rows:

        schema.setdefault(table,[]).append(column)

    text=""

    for table,cols in schema.items():

        text += f"{table}({', '.join(cols)})\n"

    conn.close()

    return text