from fastapi import FastAPI
import psycopg

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from my Linux development setup!"}


@app.get("/db-check")
def db_check():
    # Connects to the 'myapp' database using your Linux username
    with psycopg.connect("dbname=myapp") as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()[0]
    return {"database": "connected", "version": version}