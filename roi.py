from pydantic import BaseModel, Field


class RoiInput(BaseModel):
    employees: int = Field(gt=0)
    decisions_per_month: int = Field(gt=0)
    minutes_saved: float = Field(ge=0)
    hourly_cost: float = Field(ge=0)
    adoption_rate: float = Field(ge=0, le=1)
    first_year_cost: float = Field(gt=0)


def calculate_roi(data: RoiInput) -> dict:
    hours = (data.employees * data.decisions_per_month * 12
             * data.minutes_saved / 60 * data.adoption_rate)
    value = hours * data.hourly_cost
    net = value - data.first_year_cost
    return {
        "hours_recovered": round(hours),
        "capacity_value": round(value, 2),
        "net_value": round(net, 2),
        "roi_percent": round(net / data.first_year_cost * 100, 1),
    }