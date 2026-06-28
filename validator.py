import sqlparse

FORBIDDEN = [
    "DELETE",
    "DROP",
    "UPDATE",
    "INSERT",
    "ALTER",
    "TRUNCATE",
    "CREATE"
]

def validate(sql):

    upper = sql.upper()

    for word in FORBIDDEN:

        if word in upper:

            return False

    return True