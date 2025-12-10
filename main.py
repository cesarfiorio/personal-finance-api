from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from contextlib import asynccontextmanager
from typing import List
import pandas as pd

from database import create_db_and_tables, get_session
import models 
import schemas 

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🔄 Iniciando servidor e verificando banco de dados...")
    await create_db_and_tables() 
    print("✅ Banco de dados pronto!")
    yield
    print("🛑 Servidor desligando...")

app = FastAPI(lifespan=lifespan)


@app.post("/users/", response_model=schemas.UserResponse)
async def create_user(user: schemas.UserCreate, session: AsyncSession = Depends(get_session)):
    query = select(models.User).where(models.User.username == user.username)
    result = await session.execute(query)
    existing_user = result.scalars().first()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Username já existe!")

    new_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=user.password 
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    print(f"\n🚀 New User!: {new_user.email} 🚀\n")
    return new_user

@app.get("/users/", response_model=List[schemas.UserResponse])
async def read_users(skip: int = 0, limit: int = 100, session: AsyncSession = Depends(get_session)):
    query = select(models.User).offset(skip).limit(limit)
    result = await session.execute(query)
    users = result.scalars().all()
    return users


@app.post("/transactions/", response_model=schemas.TransactionResponse)
async def create_transaction(tx: schemas.TransactionCreate, session: AsyncSession = Depends(get_session)):

    result = await session.execute(select(models.User).where(models.User.id == tx.user_id))
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado!")

    new_tx = models.Transaction(
        description=tx.description,
        value=tx.value,
        category=tx.category,
        user_id=tx.user_id
    )

    session.add(new_tx)
    await session.commit()
    await session.refresh(new_tx)
    return new_tx

@app.get("/transactions/", response_model=List[schemas.TransactionResponse])
async def read_transactions(skip: int = 0, limit: int = 100, session: AsyncSession = Depends(get_session)):
    query = select(models.Transaction).offset(skip).limit(limit)
    result = await session.execute(query)
    transactions = result.scalars().all()
    return transactions

@app.delete("/transactions/{transaction_id}")
async def delete_transaction(transaction_id: int, session: AsyncSession = Depends(get_session)):
 
    query = select(models.Transaction).where(models.Transaction.id == transaction_id)
    result = await session.execute(query)
    transaction = result.scalar_one_or_none()

    if not transaction:
        raise HTTPException(status_code=404, detail="Transação não encontrada")

    await session.delete(transaction)
    await session.commit()

    return {"message": "Transação removida com sucesso!"}


@app.get("/users/{user_id}/balance")
async def get_user_balance(user_id: int, session: AsyncSession = Depends(get_session)):
    
    query = select(models.Transaction).where(models.Transaction.user_id == user_id)
    result = await session.execute(query)
    transactions = result.scalars().all()

    if not transactions:
        return {"user_id": user_id, "balance": 0.0, "status": "Sem movimentações"}


    data = [{"value": t.value, "category": t.category} for t in transactions]
    df = pd.DataFrame(data)

    total_balance = df["value"].sum()
    resumo_por_categoria = df.groupby("category")["value"].sum().to_dict()

    return {
        "user_id": user_id,
        "current_balance": float(total_balance),
        "summary_by_category": resumo_por_categoria
    }