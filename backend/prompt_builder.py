import json
from pathlib import Path

def load_exercises():
    try:
        base_dir = Path(__file__).resolve().parent.parent
        json_path = base_dir / 'knowledge_base' / 'exercises.json'
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}

def build_workout_prompt(user_data: dict, bmi_info: dict) -> str:
    exercises_db = load_exercises()
    target_lang = "Persian (فارسی)" if user_data.get('lang') == "fa" else "English"
    
    prompt = f"""
You are an expert personal fitness coach. Generate a highly personalized workout plan based on the following user metrics and rules.

[USER METRICS]:
- Age: {user_data.get('age')}
- Gender: {user_data.get('gender')}
- Height: {user_data.get('height')} cm
- Weight: {user_data.get('weight')} kg
- Target Goal: {user_data.get('goal')}
- Experience Level: {user_data.get('experience')}
- Available Workout Days: {user_data.get('workout_days')} days/week
- Session Duration: {user_data.get('workout_duration')} minutes
- Injuries/Limitations: {user_data.get('injury') if user_data.get('injury') else 'None'}

[SCIENTIFIC CALCULATIONS]:
- Calculated BMI: {bmi_info.get('bmi')} ({bmi_info.get('bmi_status')})
- Calculated BMR: {bmi_info.get('bmr')} kcal
- Estimated TDEE: {bmi_info.get('tdee')} kcal

[AVAILABLE EXERCISE KNOWLEDGE BASE BASELINES]:
{json.dumps(exercises_db, indent=2)}

[OUTPUT REQUIREMENTS]:
1. Structure the response strictly by Days (e.g., Day 1, Day 2...).
2. Provide exact Exercise Names, Sets, Reps, and Rest Times.
3. Add a dedicated "Nutrition & Lifestyle Advice" section at the end targeting their TDEE/Goal.
4. IMPORTANT: You must write the entire output and workout plan response in {target_lang}. If it is in Persian, make sure the text flows naturally from right-to-left.
"""
    return prompt