import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# پیدا کردن مسیر .env در روت اصلی پروژه
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / '.env'
load_dotenv(dotenv_path=env_path)

def get_groq_client():
    """راه‌اندازی کلاینت هوش مصنوعی رایگان Groq"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Critical Error: GROQ_API_KEY is missing from your .env file.")
    return Groq(api_key=api_key)

def generate_workout_plan(prompt: str) -> str:
    """ارسال پرامپت به مدل قدرتمند و رایگان Llama با سرعت فوق‌العاده بالا"""
    try:
        client = get_groq_client()
        
        # استفاده از مدل پرچمدار و متن‌باز Llama 3.3 70B
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2548
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"[Groq AI Error]: {e}")
        raise RuntimeError(f"Failed to communicate with Groq AI Engine: {str(e)}")