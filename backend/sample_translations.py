"""High-quality, manually-curated translations of the headline diabetes sample
prescription so the demo works in any of these languages without burning LLM quota.

Each entry mirrors the EXACT JSON schema of the analysis it translates.
"""

DIABETES_HI = {
    "patient": {"name": "श्री रमेश कुमार", "age": "58", "sex": "पुरुष", "weight": "78 किलो", "vitals": "BP 150/95"},
    "doctor": {"name": "डॉ. आर. शर्मा", "clinic": "सनशाइन क्लिनिक, नई दिल्ली", "date": "12/03/2025"},
    "diagnosis": ["टाइप 2 मधुमेह", "उच्च रक्तचाप", "हल्की एसिडिटी"],
    "medicines": [
        {"name": "Metformin", "brand_or_generic": "generic", "dose": "500 mg", "form": "गोली",
         "frequency": "1-0-1", "timing": "खाने के बाद", "duration": "30 दिन",
         "purpose_simple": "आपकी ब्लड शुगर को सही बनाए रखने में मदद करती है।",
         "instruction_simple": "एक गोली सुबह नाश्ते के बाद और एक गोली रात के खाने के बाद, रोज़ 30 दिन तक लें।",
         "skip_consequence_simple": "अगर आप दवा छोड़ देंगे तो शुगर अचानक बढ़ सकती है और आपको थकान या ज़्यादा प्यास लग सकती है। अगली खुराक समय पर लें, दो गोलियाँ एक साथ न लें।",
         "food_interaction_simple": "हमेशा खाने के साथ ही लें ताकि पेट ख़राब न हो। ज़्यादा शराब से बचें।"},
        {"name": "Telmisartan", "brand_or_generic": "generic", "dose": "40 mg", "form": "गोली",
         "frequency": "1-0-0", "timing": "नाश्ते से पहले", "duration": "30 दिन",
         "purpose_simple": "आपके बढ़े हुए ब्लड प्रेशर को कम करती है ताकि दिल और किडनी सुरक्षित रहें।",
         "instruction_simple": "रोज़ सुबह नाश्ते से पहले एक गोली पानी के साथ लें। हर दिन एक ही समय पर लेना सबसे अच्छा रहता है।",
         "skip_consequence_simple": "छोड़ने पर बीपी बढ़ सकता है और दिल पर ज़ोर पड़ सकता है। अगली खुराक समय पर लें।",
         "food_interaction_simple": "खाना खाकर या खाली पेट दोनों तरह से ले सकते हैं। बहुत नमकीन अचार-पापड़ कम खाएँ।"},
        {"name": "Amlodipine", "brand_or_generic": "generic", "dose": "5 mg", "form": "गोली",
         "frequency": "0-0-1", "timing": "रात को", "duration": "30 दिन",
         "purpose_simple": "ब्लड प्रेशर कम करने में मदद करती है, नसों को आराम देकर।",
         "instruction_simple": "रोज़ रात सोने से पहले एक गोली लें।",
         "skip_consequence_simple": "रात को बीपी बढ़ सकता है। अगर अक्सर भूल जाते हैं तो रिमाइंडर लगाएँ।",
         "food_interaction_simple": "अंगूर (grapefruit) और इसका रस बिल्कुल न लें — दवा का असर ख़तरनाक तरीक़े से बढ़ सकता है।"},
        {"name": "Pantoprazole", "brand_or_generic": "generic", "dose": "40 mg", "form": "कैप्सूल",
         "frequency": "1-0-0", "timing": "खाली पेट", "duration": "14 दिन",
         "purpose_simple": "पेट की एसिडिटी और जलन कम करती है।",
         "instruction_simple": "रोज़ सुबह उठते ही एक कैप्सूल लें — नाश्ते से 30 मिनट पहले, खाली पेट।",
         "skip_consequence_simple": "छोड़ने पर सीने में जलन और खट्टी डकारें वापस आ सकती हैं। खाली पेट लेने पर ही असर करती है।",
         "food_interaction_simple": "खाने के साथ न लें — खाली पेट लेने पर ही पूरा असर होता है।"},
        {"name": "Atorvastatin", "brand_or_generic": "generic", "dose": "10 mg", "form": "गोली",
         "frequency": "0-0-1", "timing": "सोते समय", "duration": "30 दिन",
         "purpose_simple": "ख़राब कोलेस्ट्रॉल कम करती है ताकि नसें साफ़ रहें।",
         "instruction_simple": "रोज़ रात सोने से पहले एक गोली लें।",
         "skip_consequence_simple": "एक खुराक छूटे तो ठीक है, अगली समय पर लें। दो गोलियाँ एक साथ न लें।",
         "food_interaction_simple": "अंगूर (grapefruit) का रस बिल्कुल न पिएँ — मांसपेशियों में दर्द हो सकता है। शराब कम करें।"},
        {"name": "Digene Syrup", "brand_or_generic": "brand", "dose": "10 ml", "form": "सिरप",
         "frequency": "ज़रूरत पड़ने पर", "timing": "खाने के बाद", "duration": "ज़रूरत के अनुसार",
         "purpose_simple": "गैस, एसिडिटी और जलन से तुरंत राहत।",
         "instruction_simple": "जब भी एसिडिटी महसूस हो, खाने के बाद 2 चम्मच (10 ml) लें।",
         "skip_consequence_simple": "ज़्यादा कुछ नहीं — सिर्फ़ ज़रूरत पड़ने पर ही लें।",
         "food_interaction_simple": "Pantoprazole लेने के एक घंटे के अंदर न लें — कम-से-कम 1 घंटे का अंतर रखें।"}
    ],
    "overall_summary_simple": (
        "श्री रमेश को मधुमेह, हाई ब्लड प्रेशर और हल्की एसिडिटी है। "
        "उन्हें हर दिन 5 दवाएँ लेनी हैं और एक सिरप ज़रूरत पर। ज़्यादातर दवाएँ खाने के बाद, "
        "Pantoprazole खाली पेट लेनी है। अंगूर का रस बिल्कुल न लें, कम नमक-कम चीनी का खाना खाएँ, "
        "और रोज़ 30 मिनट पैदल चलें।"
    ),
    "risks": [
        {"level": "danger", "title": "Grapefruit + Atorvastatin",
         "explanation_simple": "अंगूर (grapefruit) का रस Atorvastatin का स्तर ख़तरनाक तरीक़े से बढ़ा देता है और मांसपेशियाँ ख़राब कर सकता है। इस दवा के दौरान अंगूर बिल्कुल न लें।"},
        {"level": "caution", "title": "दो बीपी की दवाएँ साथ",
         "explanation_simple": "Telmisartan और Amlodipine दोनों ब्लड प्रेशर कम करते हैं। उठने पर चक्कर लगे तो बैठ जाएँ और डॉक्टर को बताएँ — खुराक बदलनी पड़ सकती है।"},
        {"level": "caution", "title": "Pantoprazole का सही समय",
         "explanation_simple": "Pantoprazole तभी काम करती है जब खाने से 30 मिनट पहले खाली पेट ली जाए। खाने के साथ लेने पर लगभग बेकार हो जाती है।"},
        {"level": "info", "title": "शुगर की निगरानी",
         "explanation_simple": "घर पर हफ़्ते में दो बार शुगर और एक बार बीपी जाँचें। अगली विज़िट के लिए नोट कर लें।"}
    ],
    "general_advice_simple": [
        "कम चीनी और कम नमक का खाना खाएँ। मिठाई, तले हुए नाश्ते, अचार और पापड़ कम करें।",
        "हर दिन 30 मिनट तेज़ क़दमों से पैदल चलें।",
        "रोज़ 6–8 गिलास पानी पिएँ।",
        "4 हफ़्ते बाद शुगर और बीपी की रिपोर्ट लेकर डॉक्टर से मिलें।"
    ],
    "unreadable": False,
    "notes": None
}

DIABETES_TA = {
    "patient": {"name": "திரு. ரமேஷ் குமார்", "age": "58", "sex": "ஆண்", "weight": "78 கிலோ", "vitals": "BP 150/95"},
    "doctor": {"name": "டாக்டர். ஆர். சர்மா", "clinic": "சன்ஷைன் கிளினிக், புது தில்லி", "date": "12/03/2025"},
    "diagnosis": ["டைப் 2 சர்க்கரை நோய்", "உயர் ரத்த அழுத்தம்", "லேசான அமிலத்தன்மை"],
    "medicines": [
        {"name": "Metformin", "brand_or_generic": "generic", "dose": "500 mg", "form": "மாத்திரை",
         "frequency": "1-0-1", "timing": "உணவுக்குப் பிறகு", "duration": "30 நாட்கள்",
         "purpose_simple": "உங்கள் ரத்த சர்க்கரையை சரியான அளவில் வைத்திருக்க உதவும்.",
         "instruction_simple": "காலை உணவுக்குப் பிறகு ஒன்று, இரவு உணவுக்குப் பிறகு ஒன்று — இப்படி தினமும் 30 நாட்கள் சாப்பிடவும்.",
         "skip_consequence_simple": "தவிர்த்தால் சர்க்கரை திடீரென ஏறி களைப்பு, தாகம் ஏற்படலாம். அடுத்த டோஸை சரியான நேரத்தில் சாப்பிடுங்கள்; இரண்டை ஒன்றாக சாப்பிட வேண்டாம்.",
         "food_interaction_simple": "எப்போதும் உணவுடன் சாப்பிடுங்கள் — வயிறு பாதிக்காது. அதிக மது வேண்டாம்."},
        {"name": "Telmisartan", "brand_or_generic": "generic", "dose": "40 mg", "form": "மாத்திரை",
         "frequency": "1-0-0", "timing": "காலை உணவுக்கு முன்", "duration": "30 நாட்கள்",
         "purpose_simple": "உங்கள் உயர் ரத்த அழுத்தத்தை குறைத்து இதயத்தையும் சிறுநீரகத்தையும் காப்பாற்றும்.",
         "instruction_simple": "தினமும் காலை உணவுக்கு முன் ஒரு மாத்திரை, ஒரு குவளை தண்ணீருடன். ஒரே நேரத்தில் எடுப்பது சிறந்தது.",
         "skip_consequence_simple": "தவிர்த்தால் ரத்த அழுத்தம் ஏறி இதயத்திற்கு சுமை ஏற்படும். அடுத்த டோஸை சரியான நேரத்தில் எடுங்கள்.",
         "food_interaction_simple": "உணவுடன் அல்லது இல்லாமல் எடுக்கலாம். மிக உப்பான ஊறுகாய், அப்பளம் குறைக்கவும்."},
        {"name": "Amlodipine", "brand_or_generic": "generic", "dose": "5 mg", "form": "மாத்திரை",
         "frequency": "0-0-1", "timing": "இரவில்", "duration": "30 நாட்கள்",
         "purpose_simple": "ரத்தக் குழாய்களை தளர்த்தி ரத்த அழுத்தத்தை குறைக்கும்.",
         "instruction_simple": "தினமும் இரவு படுக்கப் போகும் முன் ஒரு மாத்திரை எடுங்கள்.",
         "skip_consequence_simple": "தவிர்த்தால் இரவில் BP அதிகரிக்கலாம். மறப்பவர்கள் reminder வைத்துக் கொள்ளுங்கள்.",
         "food_interaction_simple": "Grapefruit (திராட்சை வகை) மற்றும் அதன் சாற்றை தவிர்த்து விடுங்கள் — மருந்து அளவு ஆபத்தாக ஏறிவிடும்."},
        {"name": "Pantoprazole", "brand_or_generic": "generic", "dose": "40 mg", "form": "காப்ஸ்யூல்",
         "frequency": "1-0-0", "timing": "வெறும் வயிற்றில்", "duration": "14 நாட்கள்",
         "purpose_simple": "வயிற்றின் அமிலத்தைக் குறைத்து நெஞ்செரிச்சலைச் சரிசெய்யும்.",
         "instruction_simple": "காலை எழுந்தவுடன், காலை உணவுக்கு 30 நிமிடம் முன், வெறும் வயிற்றில் ஒரு காப்ஸ்யூல்.",
         "skip_consequence_simple": "தவிர்த்தால் நெஞ்செரிச்சல் திரும்பலாம். வெறும் வயிற்றில் எடுத்தால்தான் வேலை செய்யும்.",
         "food_interaction_simple": "உணவுடன் எடுக்க வேண்டாம் — வெறும் வயிற்றில் மட்டுமே."},
        {"name": "Atorvastatin", "brand_or_generic": "generic", "dose": "10 mg", "form": "மாத்திரை",
         "frequency": "0-0-1", "timing": "படுக்கையில்", "duration": "30 நாட்கள்",
         "purpose_simple": "கெட்ட கொலஸ்ட்ராலை குறைத்து ரத்தக் குழாய்களை சுத்தமாக வைக்கும்.",
         "instruction_simple": "தினமும் இரவு படுக்கப் போகும் முன் ஒரு மாத்திரை.",
         "skip_consequence_simple": "ஒரு டோஸ் தவறினால் பரவாயில்லை — அடுத்ததை எடுங்கள், இரண்டை ஒன்றாக எடுக்க வேண்டாம்.",
         "food_interaction_simple": "Grapefruit சாறு கண்டிப்பாக வேண்டாம் — தசை வலி ஏற்படலாம். மது குறைக்கவும்."},
        {"name": "Digene Syrup", "brand_or_generic": "brand", "dose": "10 ml", "form": "சிரப்",
         "frequency": "தேவையானபோது", "timing": "உணவுக்குப் பிறகு", "duration": "தேவையானபோது",
         "purpose_simple": "வாயு, அமிலத்தன்மை, நெஞ்செரிச்சலுக்கு உடனடி நிவாரணம்.",
         "instruction_simple": "அமிலம் உணரும்போது மட்டுமே 2 டீஸ்பூன் (10 ml) எடுங்கள், விரும்பினால் உணவுக்குப் பின்.",
         "skip_consequence_simple": "ஆபத்து இல்லை — தேவையானபோது மட்டுமே.",
         "food_interaction_simple": "Pantoprazole எடுத்து 1 மணி நேரத்திற்குள் எடுக்க வேண்டாம் — குறைந்தது 1 மணி நேர இடைவெளி வைக்கவும்."}
    ],
    "overall_summary_simple": (
        "திரு. ரமேஷ்க்கு சர்க்கரை நோய், உயர் ரத்த அழுத்தம், மற்றும் லேசான அமிலத்தன்மை உள்ளது. "
        "தினமும் 5 மருந்துகள் கட்டாயம், ஒரு சிரப் தேவைப்படும்போது. பெரும்பாலானவை உணவுக்குப் பிறகு; "
        "Pantoprazole மட்டும் வெறும் வயிற்றில். Grapefruit சாறு தவிர்க்கவும், குறைந்த உப்பு-சர்க்கரை உணவு, "
        "தினமும் 30 நிமிடம் நடைப்பயிற்சி."
    ),
    "risks": [
        {"level": "danger", "title": "Grapefruit + Atorvastatin",
         "explanation_simple": "Grapefruit சாறு Atorvastatin அளவை ஆபத்தாக ஏற்றி தசையைப் பாதிக்கலாம். இந்த மருந்து உள்ள வரை Grapefruit முற்றிலும் தவிர்க்கவும்."},
        {"level": "caution", "title": "இரண்டு BP மருந்துகள் ஒன்றாக",
         "explanation_simple": "Telmisartan மற்றும் Amlodipine இரண்டுமே ரத்த அழுத்தத்தை குறைக்கும். எழும்போது தலைச்சுற்றல் இருந்தால் உட்காரவும், டாக்டரிடம் சொல்லவும் — அளவு மாற்ற வேண்டியிருக்கலாம்."},
        {"level": "caution", "title": "Pantoprazole-ஐ சரியான நேரத்தில்",
         "explanation_simple": "Pantoprazole உணவுக்கு 30 நிமிடம் முன், வெறும் வயிற்றில் எடுத்தால் மட்டுமே வேலை செய்யும். உணவுடன் எடுத்தால் கிட்டத்தட்ட பயனற்றது."},
        {"level": "info", "title": "சர்க்கரை கண்காணிப்பு",
         "explanation_simple": "வீட்டில் வாரம் இரண்டு முறை சர்க்கரை, ஒரு முறை BP சோதிக்கவும். அடுத்த சந்திப்புக்கு குறித்து வைக்கவும்."}
    ],
    "general_advice_simple": [
        "குறைந்த சர்க்கரை, குறைந்த உப்பு உணவு. இனிப்பு, வறுவல்கள், ஊறுகாய், அப்பளம் குறைக்கவும்.",
        "தினமும் 30 நிமிடம் வேகமாக நடக்கவும்.",
        "ஒரு நாளைக்கு 6–8 டம்ளர் தண்ணீர்.",
        "4 வாரங்கள் கழித்து சர்க்கரை, BP அறிக்கைகளுடன் டாக்டரிடம் வரவும்."
    ],
    "unreadable": False,
    "notes": None
}

DIABETES_MR = {
    "patient": {"name": "श्री. रमेश कुमार", "age": "58", "sex": "पुरुष", "weight": "78 किलो", "vitals": "BP 150/95"},
    "doctor": {"name": "डॉ. आर. शर्मा", "clinic": "सनशाइन क्लिनिक, नवी दिल्ली", "date": "12/03/2025"},
    "diagnosis": ["टाइप 2 मधुमेह", "उच्च रक्तदाब", "थोडी ऍसिडिटी"],
    "medicines": [
        {"name": "Metformin", "brand_or_generic": "generic", "dose": "500 mg", "form": "गोळी",
         "frequency": "1-0-1", "timing": "जेवणानंतर", "duration": "30 दिवस",
         "purpose_simple": "तुमची रक्तातील साखर सुरक्षित पातळीवर ठेवण्यास मदत करते.",
         "instruction_simple": "रोज सकाळी नाश्त्यानंतर एक गोळी आणि रात्री जेवणानंतर एक गोळी, 30 दिवस घ्या.",
         "skip_consequence_simple": "गोळी चुकवल्यास साखर अचानक वाढून थकवा किंवा तहान लागू शकते. पुढची वेळेवर घ्या; दोन एकत्र घेऊ नका.",
         "food_interaction_simple": "नेहमी जेवणासोबत घ्या त्यामुळे पोट बिघडणार नाही. जास्त मद्य टाळा."},
        {"name": "Telmisartan", "brand_or_generic": "generic", "dose": "40 mg", "form": "गोळी",
         "frequency": "1-0-0", "timing": "नाश्त्याआधी", "duration": "30 दिवस",
         "purpose_simple": "तुमचा वाढलेला रक्तदाब कमी करते आणि हृदय व मूत्रपिंड सुरक्षित ठेवते.",
         "instruction_simple": "रोज सकाळी नाश्त्याआधी एक गोळी पाण्यासोबत घ्या. एकाच वेळेला घेणे चांगले.",
         "skip_consequence_simple": "चुकवल्यास BP वाढू शकतो आणि हृदयावर ताण येतो. पुढची वेळेवर घ्या.",
         "food_interaction_simple": "जेवणासोबत किंवा रिकाम्या पोटी दोन्ही चालते. खूप खारट लोणचे-पापड कमी करा."},
        {"name": "Amlodipine", "brand_or_generic": "generic", "dose": "5 mg", "form": "गोळी",
         "frequency": "0-0-1", "timing": "रात्री", "duration": "30 दिवस",
         "purpose_simple": "रक्तवाहिन्या सैल करून रक्तदाब कमी करते.",
         "instruction_simple": "रोज रात्री झोपण्यापूर्वी एक गोळी घ्या.",
         "skip_consequence_simple": "चुकवल्यास रात्री BP वाढू शकतो. विसर असेल तर रिमाइंडर लावा.",
         "food_interaction_simple": "Grapefruit (एक प्रकारचे संत्रे) व त्याचा रस अजिबात घेऊ नका — औषधाचा परिणाम धोकादायकपणे वाढतो."},
        {"name": "Pantoprazole", "brand_or_generic": "generic", "dose": "40 mg", "form": "कॅप्सूल",
         "frequency": "1-0-0", "timing": "रिकाम्या पोटी", "duration": "14 दिवस",
         "purpose_simple": "पोटातील आम्ल कमी करून ऍसिडिटी आणि छातीत जळजळ शांत करते.",
         "instruction_simple": "सकाळी उठल्याबरोबर, नाश्त्याआधी 30 मिनिटे, रिकाम्या पोटी एक कॅप्सूल घ्या.",
         "skip_consequence_simple": "चुकवल्यास छातीत जळजळ आणि आंबट ढेकर परत येऊ शकतात. रिकाम्या पोटी घेतले तरच काम करते.",
         "food_interaction_simple": "जेवणासोबत घेऊ नका — रिकाम्या पोटीच परिणाम होतो."},
        {"name": "Atorvastatin", "brand_or_generic": "generic", "dose": "10 mg", "form": "गोळी",
         "frequency": "0-0-1", "timing": "झोपताना", "duration": "30 दिवस",
         "purpose_simple": "वाईट कोलेस्ट्रॉल कमी करून रक्तवाहिन्या स्वच्छ ठेवते.",
         "instruction_simple": "रोज रात्री झोपण्यापूर्वी एक गोळी घ्या.",
         "skip_consequence_simple": "एक डोस चुकला तर चालते — पुढची वेळेवर घ्या; दोन एकत्र घेऊ नका.",
         "food_interaction_simple": "Grapefruit रस अजिबात नको — स्नायूंमध्ये दुखू शकते. मद्य कमी करा."},
        {"name": "Digene Syrup", "brand_or_generic": "brand", "dose": "10 ml", "form": "सिरप",
         "frequency": "गरजेनुसार", "timing": "जेवणानंतर", "duration": "गरजेनुसार",
         "purpose_simple": "गॅस, ऍसिडिटी आणि जळजळ यापासून लगेच आराम.",
         "instruction_simple": "ऍसिडिटी जाणवल्यावर 2 चमचे (10 ml), शक्यतो जेवणानंतर.",
         "skip_consequence_simple": "धोका नाही — फक्त गरज असेल तेव्हाच घ्या.",
         "food_interaction_simple": "Pantoprazole घेतल्यानंतर 1 तास होईपर्यंत घेऊ नका — किमान 1 तासाचे अंतर ठेवा."}
    ],
    "overall_summary_simple": (
        "श्री. रमेश यांना मधुमेह, उच्च रक्तदाब आणि थोडी ऍसिडिटी आहे. त्यांना रोज 5 औषधे आणि एक सिरप गरज पडल्यास घ्यायचा आहे. "
        "बहुतेक औषधे जेवणानंतर, फक्त Pantoprazole रिकाम्या पोटी. Grapefruit रस अजिबात नको, कमी मीठ-कमी साखर असलेले अन्न, "
        "आणि रोज 30 मिनिटे चालणे आवश्यक."
    ),
    "risks": [
        {"level": "danger", "title": "Grapefruit + Atorvastatin",
         "explanation_simple": "Grapefruit रस Atorvastatin पातळी धोकादायकपणे वाढवतो आणि स्नायू बिघडवू शकतो. हे औषध सुरू असताना Grapefruit पूर्ण टाळा."},
        {"level": "caution", "title": "दोन BP औषधे एकत्र",
         "explanation_simple": "Telmisartan आणि Amlodipine दोन्ही BP कमी करतात. उभे झाल्यावर चक्कर आली तर बसा आणि डॉक्टरांना सांगा — डोस बदलावा लागू शकतो."},
        {"level": "caution", "title": "Pantoprazole ची योग्य वेळ",
         "explanation_simple": "Pantoprazole जेवणाच्या 30 मिनिटे आधी रिकाम्या पोटी घेतले तरच काम करते. जेवणासोबत घेतल्यास जवळजवळ निरुपयोगी."},
        {"level": "info", "title": "साखरेचे निरीक्षण",
         "explanation_simple": "घरी आठवड्यातून दोनदा साखर आणि एकदा BP तपासा. पुढच्या भेटीसाठी नोंद करा."}
    ],
    "general_advice_simple": [
        "कमी साखर आणि कमी मीठ असलेले अन्न. गोड, तळलेले स्नॅक्स, लोणचे, पापड कमी करा.",
        "रोज 30 मिनिटे झपाट्याने चाला.",
        "रोज 6–8 ग्लास पाणी प्या.",
        "4 आठवड्यांनी साखर व BP रिपोर्ट घेऊन डॉक्टरांना भेटा."
    ],
    "unreadable": False,
    "notes": None
}

# Map: sample_id -> { lang_code -> analysis_dict }
PRECACHED_TRANSLATIONS = {
    "sample-diabetes-bp": {
        "hi": DIABETES_HI,
        "ta": DIABETES_TA,
        "mr": DIABETES_MR,
    }
}
