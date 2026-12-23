# Exercicio 10 - FastAPI 404 tratado
# GET /itens/{item_id}, HTTPException 404 se item_id > 100
from fastapi import FastAPI, HTTPException
app = FastAPI()
