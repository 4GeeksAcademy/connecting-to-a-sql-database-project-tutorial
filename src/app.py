# John Fredy Beltran Cuellar
# date 08/30/2025
# goal: coneccting to a SQL database project

import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
# 1) Connect to the database with SQLAlchemy
engine = create_engine(f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}", isolation_level="AUTOCOMMIT")
# 2) Create the tables
with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS directors (
        director_id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL
    );
    CREATE TABLE IF NOT EXISTS movies (
        movie_id SERIAL PRIMARY KEY,
        title VARCHAR(255) NOT NULL,
        year INT,
        director_id INT,
        CONSTRAINT fk_director FOREIGN KEY (director_id) REFERENCES directors(director_id) ON DELETE SET NULL
    );
    """))

# 3) Insert data
with engine.connect() as conn:
    conn.execute(text("""
    INSERT INTO directors (director_id, name) VALUES
        (1, 'John Lasseter'),
        (2, 'Pete Docter')
    ON CONFLICT (director_id) DO NOTHING;

    INSERT INTO movies (movie_id, title, year, director_id) VALUES
        (1, 'Toy Story', 1995, 1),
        (2, 'Monsters, Inc.', 2001, 2)
    ON CONFLICT (movie_id) DO NOTHING;
    """))

# 4) Use Pandas to read and display 
df = pd.read_sql("SELECT * FROM movies;", engine)
print(df)