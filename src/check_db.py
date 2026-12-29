from sqlalchemy import text
from gms.app.config.database import engine

try:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        
        print("Database connected Successfully")
        
except Exception as e:
    print("Database connection is Failed")