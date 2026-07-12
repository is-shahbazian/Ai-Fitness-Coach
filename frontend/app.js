// سیستم مدیریت ترجمه و بومی‌سازی فرانت‌بند (شامل نام سازنده)
const translations = {
    en: {
        title: "🏋️‍♂️ AI Fitness Coach",
        subtitle: "Enter your details to generate your tailored AI workout program",
        "label-age": "Age",
        "label-gender": "Gender",
        "opt-male": "Male",
        "opt-female": "Female",
        "label-height": "Height (cm)",
        "label-weight": "Weight (kg)",
        "label-goal": "Fitness Goal",
        "opt-muscle": "Muscle Building",
        "opt-fat": "Fat Loss / Shredding",
        "opt-endurance": "Endurance & Strength",
        "label-experience": "Experience Level",
        "opt-beginner": "Beginner (New to Gym)",
        "opt-intermediate": "Intermediate (1-2 years)",
        "opt-advanced": "Advanced (Heavy Lifter)",
        "label-days": "Days / Week",
        "label-duration": "Duration (mins)",
        "label-injury": "Injuries / Limitations (Optional)",
        "btn-submit": "Generate My Program 🚀",
        "loading-text": "Generating your scientific program... Please wait...⏳",
        "res-title": "📊 Your Fitness Dashboard",
        "res-bmi": "BMI:",
        "res-bmr": "BMR:",
        "res-tdee": "TDEE:",
        "res-plan-title": "📝 Tailored Workout Plan",
        "err-fetch": "Failed to fetch AI response",
        "err-conn": "Could not connect to the backend server. Make sure it is running on port 8000.",
        "footer-developed": "Developed by",
        "developer-name": "Mohammad Mahdi Shahbazian"
    },
    fa: {
        title: "🏋️‍♂️ مربی بدنسازی هوش مصنوعی",
        subtitle: "اطلاعات خود را وارد کنید تا برنامه تمرینی اختصاصی شما تولید شود",
        "label-age": "سن",
        "label-gender": "جنسیت",
        "opt-male": "مرد",
        "opt-female": "زن",
        "label-height": "قد (سانتی‌متر)",
        "label-weight": "وزن (کیلوگرم)",
        "label-goal": "هدف ورزشی",
        "opt-muscle": "عضله‌سازی",
        "opt-fat": "چربی‌سوزی / کات کردن",
        "opt-endurance": "استقامت و قدرت",
        "label-experience": "سطح تجربه",
        "opt-beginner": "مبتدی (شروع تازه در باشگاه)",
        "opt-intermediate": "متوسط (۱ الی ۲ سال سابقه)",
        "opt-advanced": "پیشرفته (تمرینات سنگین)",
        "label-days": "روزهای تمرین در هفته",
        "label-duration": "مدت زمان هر جلسه (دقیقه)",
        "label-injury": "آسیب‌دیدگی / محدودیت (اختیاری)",
        "btn-submit": "برنامه من رو بساز 🚀",
        "loading-text": "در حال تولید برنامه علمی شما... لطفا شکیبا باشید...⏳",
        "res-title": "📊 داشبورد تناسب اندام شما",
        "res-bmi": "شاخص توده بدنی (BMI):",
        "res-bmr": "متابولیسم پایه (BMR):",
        "res-tdee": "کالری مصرف روزانه (TDEE):",
        "res-plan-title": "📝 برنامه تمرینی اختصاصی شما",
        "err-fetch": "خطا در دریافت پاسخ از هوش مصنوعی",
        "err-conn": "ارتباط با سرور بک‌اند برقرار نشد. مطمئن شوید پورت ۸۰۰۰ فعال است.",
        "footer-developed": "توسعه داده شده توسط",
        "developer-name": "محمد مهدی شهبازیان"
    }
};

let currentLang = 'en';

function setLanguage(lang) {
    currentLang = lang;
    document.querySelectorAll('[data-i18n]').forEach(element => {
        const key = element.getAttribute('data-i18n');
        if (translations[lang][key]) {
            element.innerText = translations[lang][key];
        }
    });

    if (lang === 'fa') {
        document.documentElement.setAttribute('dir', 'rtl');
        document.documentElement.setAttribute('lang', 'fa');
        document.getElementById('langToggle').innerText = 'EN';
        document.getElementById('injury').placeholder = 'مثلا: گودی کمر، زانودرد یا هیچکدام';
    } else {
        document.documentElement.setAttribute('dir', 'ltr');
        document.documentElement.setAttribute('lang', 'en');
        document.getElementById('langToggle').innerText = 'FA';
        document.getElementById('injury').placeholder = 'e.g., Lower back pain, none';
    }
}

document.getElementById('langToggle').addEventListener('click', () => {
    setLanguage(currentLang === 'en' ? 'fa' : 'en');
});

document.getElementById('coachForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const resultDiv = document.getElementById('result');

    const payload = {
        age: parseInt(document.getElementById('age').value),
        gender: document.getElementById('gender').value,
        height: parseFloat(document.getElementById('height').value),
        weight: parseFloat(document.getElementById('weight').value),
        goal: document.getElementById('goal').value,
        experience: document.getElementById('experience').value,
        workout_days: parseInt(document.getElementById('workout_days').value),
        workout_duration: parseInt(document.getElementById('workout_duration').value),
        injury: document.getElementById('injury').value || null,
        lang: currentLang
    };

    submitBtn.disabled = true;
    loading.classList.remove('hidden');
    resultDiv.classList.add('hidden');

    try {
        const response = await fetch('http://127.0.0.1:8000/generate-program', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (response.ok && data.success) {
            document.getElementById('resBmi').innerText = data.bmi;
            document.getElementById('resStatus').innerText = data.bmi_status;
            document.getElementById('resBmr').innerText = data.bmr;
            document.getElementById('resTdee').innerText = data.tdee;
            document.getElementById('workoutOutput').innerText = data.workout;
            
            resultDiv.classList.remove('hidden');
        } else {
            alert(`Error: ${data.detail || translations[currentLang]['err-fetch']}`);
        }
    } catch (err) {
        console.error(err);
        alert(translations[currentLang]['err-conn']);
    } finally {
        submitBtn.disabled = false;
        loading.classList.add('hidden');
    }
});