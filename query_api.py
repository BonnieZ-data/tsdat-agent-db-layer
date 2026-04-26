import sqlite3


DB_NAME = "tsdat_agent.db"


def get_variables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT variable_name, unit, description
        FROM variables
    """)

    results = cursor.fetchall()
    conn.close()

    return results


def get_observations(variable_name, limit=5):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT observations.time, observations.value
        FROM observations
        JOIN variables ON observations.variable_id = variables.id
        WHERE variables.variable_name = ?
        LIMIT ?
    """, (variable_name, limit))

    results = cursor.fetchall()
    conn.close()

    return results


def get_summary(variable_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            MIN(observations.value),
            MAX(observations.value),
            AVG(observations.value)
        FROM observations
        JOIN variables ON observations.variable_id = variables.id
        WHERE variables.variable_name = ?
    """, (variable_name,))

    result = cursor.fetchone()
    conn.close()

    return result


if __name__ == "__main__":
    print("Variables:")
    print(get_variables())

    print("\nTemperature observations:")
    print(get_observations("temperature"))

    print("\nTemperature summary:")
    print(get_summary("temperature"))