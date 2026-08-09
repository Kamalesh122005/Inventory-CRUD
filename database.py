from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

#postgre is uname, revon is passowrd , this is default url
db_url="postgresql://postgres:Yourpassword@localhost:5432/kamalesh"
#create engine for connecting db 
engine=create_engine(db_url)
#bind=engine is used for db connection
Session=sessionmaker(autocommit=False,autoflush=False,bind=engine)
