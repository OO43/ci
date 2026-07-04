from fastapi import FastAPI, Depends, BackgroundTasks
from typing import Annotated
from pydantic import BaseModel
from sqlalchemy import Column, String, Integer, Boolean
from sqlalchemy.orm import declarative_base, Session, sessionmaker

app = FastAPI()

DATABASE_URL = ""
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread" : False})
SessionLocal = sessionmaker(autoflush= False, autocommit= False, bind=engine)
Base = declarative_base()

