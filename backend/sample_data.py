"""Pre-computed sample prescriptions for instant judge demo.

These sample analyses are stored as fully-formed Analysis JSON objects so they require
ZERO LLM calls to display. They are seeded into MongoDB on first startup.
Users can still upload their own prescriptions which DO use the live LLM.
"""
from __future__ import annotations

from datetime import datetime, timezone


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


SAMPLE_PRESCRIPTIONS = [
    {
        "id": "sample-diabetes-bp",
        "is_sample": True,
        "title": "Diabetes + Hypertension (typical Indian senior)",
        "raw_input_type": "text",
        "base_language": "en",
        "original_text": (
            "Patient: Mr. Ramesh Kumar, M/58, Wt 78kg, BP 150/95\n"
            "Dx: Type 2 Diabetes Mellitus, Hypertension, mild Acid Reflux\n"
            "Rx:\n"
            "1) Tab. METFORMIN 500 mg - 1-0-1 after meals x 30 days\n"
            "2) Tab. TELMISARTAN 40 mg - 1-0-0 before breakfast x 30 days\n"
            "3) Tab. AMLODIPINE 5 mg - 0-0-1 at night x 30 days\n"
            "4) Cap. PANTOPRAZOLE 40 mg - 1-0-0 empty stomach x 14 days\n"
            "5) Tab. ATORVASTATIN 10 mg - 0-0-1 at bedtime x 30 days\n"
            "6) Syp. DIGENE 10 ml - SOS for acidity, after meals\n"
            "Advice: Low sugar, low salt diet. Walk 30 min daily. Avoid grapefruit juice with Atorvastatin. Review after 4 weeks."
        ),
        "analysis": {
            "patient": {"name": "Mr. Ramesh Kumar", "age": "58", "sex": "Male", "weight": "78 kg", "vitals": "BP 150/95"},
            "doctor": {"name": "Dr. R. Sharma", "clinic": "Sunshine Clinic, New Delhi", "date": "12/03/2025"},
            "diagnosis": ["Type 2 Diabetes", "High blood pressure", "Mild acid reflux"],
            "medicines": [
                {
                    "name": "Metformin", "brand_or_generic": "generic", "dose": "500 mg", "form": "tablet",
                    "frequency": "1-0-1", "timing": "after meals", "duration": "30 days",
                    "purpose_simple": "Controls your blood sugar so it stays in a safe range.",
                    "instruction_simple": "Take 1 tablet in the morning right after breakfast, and 1 tablet right after dinner. Do this every day for 30 days.",
                    "skip_consequence_simple": "If you skip a dose, your blood sugar can shoot up and make you feel tired or thirsty. Take the next dose on time; don't double up.",
                    "food_interaction_simple": "Always take with food to avoid an upset stomach. Avoid lots of alcohol."
                },
                {
                    "name": "Telmisartan", "brand_or_generic": "generic", "dose": "40 mg", "form": "tablet",
                    "frequency": "1-0-0", "timing": "before breakfast", "duration": "30 days",
                    "purpose_simple": "Lowers your high blood pressure to protect your heart and kidneys.",
                    "instruction_simple": "Take 1 tablet in the morning before breakfast, with a glass of water. Same time every day works best.",
                    "skip_consequence_simple": "If you skip, your blood pressure can rise and put strain on your heart. Take the next dose on time.",
                    "food_interaction_simple": "Can be taken with or without food. Limit very salty pickles and papads."
                },
                {
                    "name": "Amlodipine", "brand_or_generic": "generic", "dose": "5 mg", "form": "tablet",
                    "frequency": "0-0-1", "timing": "at night", "duration": "30 days",
                    "purpose_simple": "Also lowers blood pressure by relaxing your blood vessels.",
                    "instruction_simple": "Take 1 tablet at bedtime every night.",
                    "skip_consequence_simple": "Missing this can cause your BP to rise overnight. Set a reminder if you forget often.",
                    "food_interaction_simple": "Avoid grapefruit and grapefruit juice — they can raise the medicine level too much."
                },
                {
                    "name": "Pantoprazole", "brand_or_generic": "generic", "dose": "40 mg", "form": "capsule",
                    "frequency": "1-0-0", "timing": "empty stomach", "duration": "14 days",
                    "purpose_simple": "Reduces stomach acid so your acid reflux and heartburn settle.",
                    "instruction_simple": "Take 1 capsule first thing in the morning, 30 minutes before breakfast.",
                    "skip_consequence_simple": "Skipping may bring back chest burning and sour belching. Take it on an empty stomach for it to work.",
                    "food_interaction_simple": "Don't take with food — it works best on an empty stomach."
                },
                {
                    "name": "Atorvastatin", "brand_or_generic": "generic", "dose": "10 mg", "form": "tablet",
                    "frequency": "0-0-1", "timing": "at bedtime", "duration": "30 days",
                    "purpose_simple": "Lowers bad cholesterol so your blood vessels stay clean.",
                    "instruction_simple": "Take 1 tablet at bedtime every night.",
                    "skip_consequence_simple": "One missed dose is okay; just take the next one. Don't take 2 to catch up.",
                    "food_interaction_simple": "Strictly avoid grapefruit juice — it can cause muscle pain. Limit alcohol."
                },
                {
                    "name": "Digene Syrup", "brand_or_generic": "brand", "dose": "10 ml", "form": "syrup",
                    "frequency": "SOS", "timing": "after meals when needed", "duration": "as needed",
                    "purpose_simple": "Quick relief from gas, acidity, and heartburn.",
                    "instruction_simple": "Take 2 teaspoons (10 ml) only when you feel acidity, ideally after a meal.",
                    "skip_consequence_simple": "Nothing serious — only use it when you have symptoms.",
                    "food_interaction_simple": "Do not take within 1 hour of Pantoprazole — wait at least an hour apart."
                }
            ],
            "overall_summary_simple": (
                "Mr. Ramesh has diabetes, high blood pressure and mild acid reflux. He must take 5 daily medicines and "
                "a syrup only when needed. Most medicines go after meals; Pantoprazole goes on an empty stomach. "
                "He must avoid grapefruit juice, eat low salt and low sugar food, and walk 30 minutes a day."
            ),
            "risks": [
                {"level": "danger", "title": "Grapefruit + Atorvastatin",
                 "explanation_simple": "Grapefruit juice can dangerously raise Atorvastatin levels and cause muscle damage. Avoid grapefruit completely while on this medicine."},
                {"level": "caution", "title": "Two BP medicines together",
                 "explanation_simple": "Telmisartan and Amlodipine both lower blood pressure. If you feel dizzy on standing, sit down and tell your doctor — the dose may need adjusting."},
                {"level": "caution", "title": "Pantoprazole timing",
                 "explanation_simple": "Pantoprazole only works if taken on an empty stomach 30 minutes before food. Taking it with food makes it almost useless."},
                {"level": "info", "title": "Sugar monitoring",
                 "explanation_simple": "Check your blood sugar at home twice a week and your blood pressure once a week. Note them down for the next visit."}
            ],
            "general_advice_simple": [
                "Eat low-sugar and low-salt food. Avoid sweets, fried snacks, pickles and papad.",
                "Walk briskly for 30 minutes every day.",
                "Drink 6–8 glasses of water daily.",
                "Review with your doctor in 4 weeks with sugar and BP records."
            ],
            "unreadable": False,
            "notes": None
        }
    },
    {
        "id": "sample-fever-cough",
        "is_sample": True,
        "title": "Viral fever + cough (common adult)",
        "raw_input_type": "text",
        "base_language": "en",
        "original_text": (
            "Patient: Anita Rao, F/34, Wt 62kg\n"
            "Dx: Acute upper respiratory tract infection, viral fever\n"
            "Rx:\n"
            "1) Tab. PARACETAMOL 650 mg - 1 tab every 6 hours x 3 days (for fever/pain)\n"
            "2) Tab. CETIRIZINE 10 mg - 0-0-1 at night x 5 days (for runny nose, sneezing)\n"
            "3) Syp. AMBROXOL 10 ml - 1-1-1 after meals x 5 days (for cough)\n"
            "4) Cap. AZITHROMYCIN 500 mg - 1-0-0 x 3 days (antibiotic, take 1 hour before food)\n"
            "Advice: Drink warm fluids, rest, steam inhalation 2x a day. Avoid cold drinks."
        ),
        "analysis": {
            "patient": {"name": "Anita Rao", "age": "34", "sex": "Female", "weight": "62 kg", "vitals": None},
            "doctor": {"name": None, "clinic": None, "date": None},
            "diagnosis": ["Viral fever", "Cold and cough"],
            "medicines": [
                {
                    "name": "Paracetamol", "brand_or_generic": "generic", "dose": "650 mg", "form": "tablet",
                    "frequency": "every 6 hours", "timing": "only when fever or pain", "duration": "3 days",
                    "purpose_simple": "Brings down your fever and reduces body pain.",
                    "instruction_simple": "Take 1 tablet only when your fever is above 100°F or you have body pain. Wait at least 6 hours between two tablets.",
                    "skip_consequence_simple": "If your fever is high and you skip it, you may feel weak and shivery. Take when needed.",
                    "food_interaction_simple": "Best taken after food. Don't take more than 4 tablets in 24 hours."
                },
                {
                    "name": "Cetirizine", "brand_or_generic": "generic", "dose": "10 mg", "form": "tablet",
                    "frequency": "0-0-1", "timing": "at night", "duration": "5 days",
                    "purpose_simple": "Stops runny nose, sneezing and itching.",
                    "instruction_simple": "Take 1 tablet at bedtime for 5 nights.",
                    "skip_consequence_simple": "You may feel sneezy or have a runny nose if you skip — but it's not dangerous to miss.",
                    "food_interaction_simple": "May make you sleepy — do not drive after taking it."
                },
                {
                    "name": "Ambroxol Syrup", "brand_or_generic": "generic", "dose": "10 ml", "form": "syrup",
                    "frequency": "1-1-1", "timing": "after meals", "duration": "5 days",
                    "purpose_simple": "Loosens the mucus in your chest so cough comes out easily.",
                    "instruction_simple": "Take 2 teaspoons (10 ml) three times a day after meals for 5 days.",
                    "skip_consequence_simple": "Cough may stay longer. Try to take all doses for full relief.",
                    "food_interaction_simple": "Drink plenty of warm water to help it work better."
                },
                {
                    "name": "Azithromycin", "brand_or_generic": "generic", "dose": "500 mg", "form": "capsule",
                    "frequency": "1-0-0", "timing": "1 hour before food", "duration": "3 days",
                    "purpose_simple": "Antibiotic that kills bacteria if there is a chest infection.",
                    "instruction_simple": "Take 1 capsule every morning, 1 hour before breakfast, for exactly 3 days. Finish the full course even if you feel better.",
                    "skip_consequence_simple": "DO NOT skip or stop early. Stopping antibiotics early can make bacteria stronger and the infection harder to treat.",
                    "food_interaction_simple": "Take on an empty stomach. Don't take with milk or yogurt within 2 hours."
                }
            ],
            "overall_summary_simple": (
                "Anita has a viral fever with cough and cold. She has 4 medicines: a fever tablet only when needed, "
                "a night-time tablet for runny nose, a cough syrup three times a day, and a 3-day antibiotic course "
                "that must be finished completely."
            ),
            "risks": [
                {"level": "danger", "title": "Don't stop antibiotic early",
                 "explanation_simple": "Even if you feel better on day 2, you must finish all 3 capsules of Azithromycin. Stopping early can let the infection come back stronger."},
                {"level": "caution", "title": "Cetirizine causes drowsiness",
                 "explanation_simple": "Cetirizine can make you sleepy. Don't drive or use heavy machines after taking it."},
                {"level": "caution", "title": "Don't overuse Paracetamol",
                 "explanation_simple": "Take Paracetamol only when fever is high. More than 4 tablets in 24 hours can hurt your liver."},
                {"level": "info", "title": "Azithromycin and food",
                 "explanation_simple": "Take Azithromycin at least 1 hour before or 2 hours after food and avoid milk/yogurt around it."}
            ],
            "general_advice_simple": [
                "Rest as much as possible and drink warm fluids — soup, herbal tea, warm water.",
                "Steam inhalation 2 times a day helps a blocked nose.",
                "Avoid cold drinks, ice cream, and very cold AC for a few days.",
                "If fever lasts more than 3 days or breathing becomes hard, visit your doctor."
            ],
            "unreadable": False,
            "notes": None
        }
    },
    {
        "id": "sample-pediatric-cold",
        "is_sample": True,
        "title": "Child cold + ear pain (5-year-old)",
        "raw_input_type": "text",
        "base_language": "en",
        "original_text": (
            "Patient: Aarav Singh, M/5, Wt 18kg\n"
            "Dx: Acute otitis media, common cold\n"
            "Rx:\n"
            "1) Syp. AMOXYCLAV 228 mg/5ml - 5 ml twice a day x 5 days (after food)\n"
            "2) Syp. PARACETAMOL 250 mg/5ml - 5 ml every 6 hours when fever > 100°F or ear pain\n"
            "3) Nasal drops SALINE - 2 drops in each nostril 3 times a day x 5 days\n"
            "Advice: Plenty of fluids, no swimming for 7 days, finish antibiotic course."
        ),
        "analysis": {
            "patient": {"name": "Aarav Singh", "age": "5 years", "sex": "Male", "weight": "18 kg", "vitals": None},
            "doctor": {"name": None, "clinic": None, "date": None},
            "diagnosis": ["Ear infection", "Common cold"],
            "medicines": [
                {
                    "name": "Amoxyclav Syrup", "brand_or_generic": "generic", "dose": "228 mg / 5 ml", "form": "syrup",
                    "frequency": "twice a day", "timing": "after food", "duration": "5 days",
                    "purpose_simple": "Antibiotic that treats the ear infection.",
                    "instruction_simple": "Give 1 teaspoon (5 ml) two times a day after food, for 5 full days. Shake the bottle well before each dose.",
                    "skip_consequence_simple": "Do NOT stop early even if your child feels better. The ear infection can come back if the course is not finished.",
                    "food_interaction_simple": "Always after food. Keep refrigerated and shake before use."
                },
                {
                    "name": "Paracetamol Syrup", "brand_or_generic": "generic", "dose": "250 mg / 5 ml", "form": "syrup",
                    "frequency": "every 6 hours", "timing": "when fever or ear pain", "duration": "as needed",
                    "purpose_simple": "Brings down fever and eases ear pain.",
                    "instruction_simple": "Give 1 teaspoon (5 ml) only if fever is above 100°F or your child is in pain. Wait at least 6 hours before next dose.",
                    "skip_consequence_simple": "Skip is fine if there is no fever or pain.",
                    "food_interaction_simple": "Can be given with or without food."
                },
                {
                    "name": "Saline Nasal Drops", "brand_or_generic": "generic", "dose": "2 drops/nostril", "form": "drops",
                    "frequency": "3 times a day", "timing": "any time", "duration": "5 days",
                    "purpose_simple": "Clears a blocked nose so your child can breathe and sleep better.",
                    "instruction_simple": "Put 2 drops in each nostril 3 times a day, especially before sleeping.",
                    "skip_consequence_simple": "Just makes the blocked nose feel worse — not dangerous.",
                    "food_interaction_simple": None
                }
            ],
            "overall_summary_simple": (
                "Aarav has an ear infection and a cold. He needs an antibiotic syrup twice a day for 5 full days, "
                "a paracetamol syrup only when he has fever or pain, and saline nasal drops to clear his nose."
            ),
            "risks": [
                {"level": "danger", "title": "Finish full antibiotic course",
                 "explanation_simple": "Even if Aarav feels well by day 3, give all 5 days of Amoxyclav. Stopping early can cause the infection to come back stronger."},
                {"level": "caution", "title": "Use the right spoon",
                 "explanation_simple": "Use a 5 ml medicine spoon or measuring cap, not a kitchen teaspoon. Wrong dose can be unsafe in children."},
                {"level": "info", "title": "No swimming",
                 "explanation_simple": "Avoid swimming and getting water in the ear for 7 days while the ear heals."}
            ],
            "general_advice_simple": [
                "Give plenty of fluids — water, milk, soup.",
                "Help your child rest and sleep with the head slightly raised.",
                "Return to the doctor if pain doesn't improve in 2 days or if fever stays above 102°F."
            ],
            "unreadable": False,
            "notes": None
        }
    }
]
