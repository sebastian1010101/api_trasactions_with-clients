from fastapi import APIRouter, HTTPException, status
from models import Plan, Customer, CustomerPlan
from sqlmodel import select
from db import SessionDep

router = APIRouter()


@router.post("/plans")
def create_plan(data: Plan, session: SessionDep):
    plan_db = Plan.model_validate(data.model_dump())
    session.add(plan_db)
    session.commit()
    session.refresh(plan_db)
    return plan_db


@router.get("/plans", response_model=list[Plan])
def list_plan(session: SessionDep):
    plans = session.exec(select(Plan)).all()
    return plans


@router.get("/customers/{customer_id}/plans")
def list_customer_plans(customer_id: int, session: SessionDep):
    customer_db = session.get(Customer, customer_id)
    if not customer_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="customer no existe"
        )

    return customer_db.plans


@router.delete("/plans/{plan_id}")
def delete_plan(id: int, session: SessionDep):
    plan = session.get(Plan, id)
    if not plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="plan not found"
        )
    session.delete(plan)
    session.commit()
    return {"message": "ok"}
