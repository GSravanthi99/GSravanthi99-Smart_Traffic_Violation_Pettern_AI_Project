
import psycopg2

def connect_db():
    connection = psycopg2.connect(
        host="localhost",
        database="traffic_db",
        user="postgres",
        password="your_password"
    )
    return connection
