from sqlalchemy import create_engine, Column, Integer, String , Float
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///school.db') #echo = True
engine.connect()

Base = declarative_base()

class Teacher(Base):

    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    filed = Column(String)
    gpa = Column(Float)

Base.metadata.create_all(engine)

session = sessionmaker(bind=engine)
sessionlocal = session()

# teacher1 = Teacher(name = 'nima', filed = 'computer', gpa = 17.36)
# teacher2 = Teacher(name = 'sara', filed = 'IT', gpa = 16.32) 
# sessionlocal.add_all([teacher1, teacher2])
# sessionlocal.commit()
