# from urllib import 
from fastapi import FastAPI, Response
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class employee(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    salary: int
