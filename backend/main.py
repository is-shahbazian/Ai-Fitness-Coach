# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
from typing import Optional

from gemini import generate_workout_plan
from prompt_builder import build_workout_prompt

app = FastAPI(
    title="AI Fitness Coach API", 
    description="Production-ready backend powered by Groq Free AI Engine with Multi-lang support.",
    version="1.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProgramRequest(BaseModel):
    age: int = Field(..., gt=12, lt=100)
    gender: str
    height: float = Field(..., gt=100, lt=250)
    weight: float = Field(..., gt=30, lt=300)
    goal: str
    experience: str
    workout_days: int = Field(..., ge=1, le=7)
    workout_duration: int = Field(..., ge=15, le=180)
    injury: Optional[str] = None
    lang: Optional[str] = "en"  # فیلد جدید دریافت زبان فرانت‌بند

    @field_validator('height', 'weight')
    @classmethod
    def prevent_invalid_metrics(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("Metrics must be strictly greater than zero.")
        return value

@app.get("/")
def read_root():
    return {"status": "running", "project": "AI Fitness Coach"}

@app.post("/generate-program")
def generate_program(payload: ProgramRequest):
    try:
        weight = payload.weight
        height_m = payload.height / 100.0
        bmi = round(weight / (height_m ** 2), 1)
        
        # بومی‌سازی وضعیت BMI بر اساس زبان ارسالی
        is_fa = payload.lang == "fa"
        if bmi < 18.5:
            bmi_status = "کمبود وزن (Underweight)" if is_fa else "Underweight"
        elif bmi < 25.0:
            bmi_status = "وزن نرمال (Normal weight)" if is_fa else "Normal weight"
        elif bmi < 30.0:
            bmi_status = "اضافه وزن (Overweight)" if is_fa else "Overweight"
        else:
            bmi_status = "چاق (Obese)" if is_fa else "Obese"

        if payload.gender.lower() == "male":
            bmr = 10 * weight + 6.25 * payload.height - 5 * payload.age + 5
        else:
            bmr = 10 * weight + 6.25 * payload.height - 5 * payload.age - 161
            
        tdee = round(bmr * 1.375)
        bmr = round(bmr)

        bmi_info = {"bmi": bmi, "bmi_status": bmi_status, "bmr": bmr, "tdee": tdee}
        
        user_data_dict = payload.model_dump()
        # ارسال زبان به پرامپت بیلدر جهت مشخص شدن زبان خروجی هوش مصنوعی
        ai_prompt = build_workout_prompt(user_data=user_data_dict, bmi_info=bmi_info)

        workout_result = generate_workout_plan(ai_prompt)

        return {
            "success": True,
            "bmi": bmi,
            "bmi_status": bmi_status,
            "bmr": bmr,
            "tdee": tdee,
            "workout": workout_result
        }

    except RuntimeError as route_err:
        raise HTTPException(status_code=502, detail=str(route_err))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)