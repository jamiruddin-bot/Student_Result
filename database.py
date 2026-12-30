
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL ="postgresql+psycopg2://student_result_db_zl6a_user:Indxt5UNPBXtvhqFijNMgV5b6lLJ1Ic6@dpg-dcqbt9p42hec73b7gftg-a.singapore-postgres.render.com/student_result_db_zl6ait

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()