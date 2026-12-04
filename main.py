from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from brief import audit_log, build_brief, record_decision
from data import suppliers
from impact import find_impact
from roi import RoiInput, calculate_roi

app = FastAPI(title="APEX API")


class Decision(BaseModel):
    supplier_id: str
    delay_days: int = Field(ge=0)
    approver: str = Field(min_length=2, max_length=50)
    decision: Literal["approved", "rejected"]


def check_supplier(supplier_id: str):
    if supplier_id not in suppliers:
        raise HTTPException(status_code=404, detail="Unknown supplier")


@app.get("/")
def dashboard():
    return FileResponse("index.html")


@app.post("/roi")
def roi(data: RoiInput):
    return calculate_roi(data)


@app.get("/impact")
def impact(supplier_id: str, delay_days: int):
    check_supplier(supplier_id)
    return find_impact(supplier_id, delay_days)


@app.get("/brief")
def brief(supplier_id: str, delay_days: int):
    check_supplier(supplier_id)
    return build_brief(supplier_id, delay_days)


@app.post("/decisions")
def decide(d: Decision):
    check_supplier(d.supplier_id)
    return record_decision(d.supplier_id, d.delay_days, d.approver, d.decision)


@app.get("/decisions")
def decisions():
    # Public demo with no login: leave approver names out of the response
    return [{k: v for k, v in e.items() if k != "approver"} for e in audit_log]
