"""UI copy for VINEXA Health ATM, keyed by language code."""

from __future__ import annotations

from typing import TypedDict


class UiCopy(TypedDict):
    get_started: str
    welcome_title: str
    welcome_subtitle: str
    welcome_description: str
    select_language: str
    start_checkup: str
    helper: str
    privacy_title: str
    privacy_body: str
    note_title: str
    note_body: str
    emergency: str
    site_label: str
    kiosk_label: str
    checkup_title: str
    checkup_message: str
    selected_language_label: str
    back: str
    doctor_alt: str


UI_COPY: dict[str, UiCopy] = {
    "en": {
        "get_started": "GET STARTED",
        "welcome_title": "Welcome to VINEXA™",
        "welcome_subtitle": "AI Healthcare Intelligence Platform for Any Time Clinic",
        "welcome_description": (
            "Guided Symptom Intake • Vitals Screening • Doctor Consultation Support"
        ),
        "select_language": "SELECT YOUR PREFERRED LANGUAGE",
        "start_checkup": "START CHECKUP",
        "helper": (
            "Takes approximately 10–12 minutes • No medical history required to start"
        ),
        "privacy_title": "Privacy Secured:",
        "privacy_body": "DPDP Act Compliant | Data Encrypted",
        "note_title": "Note:",
        "note_body": (
            "All medical evaluations require review by a Registered Medical "
            "Practitioner (RMP)"
        ),
        "emergency": (
            "For medical emergencies, please press Emergency Help or call 108 immediately"
        ),
        "site_label": "Site: Hyderabad • Oxygen Homes",
        "kiosk_label": "Kiosk ID: ATC-HYD-01",
        "checkup_title": "Checkup",
        "checkup_message": "Checkup flow will be added in the next phase",
        "selected_language_label": "Selected language",
        "back": "Back",
        "doctor_alt": (
            "Welcome to your AI Health Assistant! Let's begin your guided checkup today."
        ),
    },
    "hi": {
        "get_started": "शुरू करें",
        "welcome_title": "VINEXA™ में आपका स्वागत है",
        "welcome_subtitle": "एनी टाइम क्लिनिक के लिए एआई हेल्थकेयर इंटेलिजेंस प्लेटफ़ॉर्म",
        "welcome_description": (
            "मार्गदर्शित लक्षण जाँच • जीवन संकेत स्क्रीनिंग • डॉक्टर परामर्श सहायता"
        ),
        "select_language": "अपनी पसंदीदा भाषा चुनें",
        "start_checkup": "जांच शुरू करें",
        "helper": "लगभग 10–12 मिनट लगते हैं • शुरू करने के लिए मेडिकल इतिहास आवश्यक नहीं",
        "privacy_title": "गोपनीयता सुरक्षित:",
        "privacy_body": "DPDP अधिनियम अनुरूप | डेटा एन्क्रिप्टेड",
        "note_title": "नोट:",
        "note_body": (
            "सभी चिकित्सा मूल्यांकनों की समीक्षा पंजीकृत चिकित्सा व्यवसायी (RMP) द्वारा आवश्यक है"
        ),
        "emergency": (
            "चिकित्सा आपात स्थिति में Emergency Help दबाएँ या तुरंत 108 पर कॉल करें"
        ),
        "site_label": "साइट: हैदराबाद • Oxygen Homes",
        "kiosk_label": "किओस्क ID: ATC-HYD-01",
        "checkup_title": "जांच",
        "checkup_message": "जांच प्रक्रिया अगले चरण में जोड़ी जाएगी",
        "selected_language_label": "चयनित भाषा",
        "back": "वापस",
        "doctor_alt": (
            "आपके एआई हेल्थ असिस्टेंट में स्वागत है! आइए आज अपनी मार्गदर्शित जांच शुरू करें।"
        ),
    },
    "te": {
        "get_started": "ప్రారంభించండి",
        "welcome_title": "VINEXA™ కు స్వాగతం",
        "welcome_subtitle": "ఎనీ టైమ్ క్లినిక్ కోసం AI హెల్త్‌కేర్ ఇంటెలిజెన్స్ ప్లాట్‌ఫామ్",
        "welcome_description": (
            "మార్గదర్శక లక్షణాల సేకరణ • వైటల్స్ స్క్రీనింగ్ • డాక్టర్ సంప్రదింపు మద్దతు"
        ),
        "select_language": "మీకు ఇష్టమైన భాషను ఎంచుకోండి",
        "start_checkup": "పరీక్ష ప్రారంభించండి",
        "helper": "సుమారు 10–12 నిమిషాలు • ప్రారంభించడానికి వైద్య చరిత్ర అవసరం లేదు",
        "privacy_title": "గోప్యత సురక్షితం:",
        "privacy_body": "DPDP చట్టం అనుగుణం | డేటా ఎన్‌క్రిప్టెడ్",
        "note_title": "గమనిక:",
        "note_body": (
            "అన్ని వైద్య అంచనాలకు రిజిస్టర్డ్ మెడికల్ ప్రాక్టీషనర్ (RMP) సమీక్ష అవసరం"
        ),
        "emergency": (
            "వైద్య అత్యవసర పరిస్థితుల్లో Emergency Help నొక్కండి లేదా వెంటనే 108కి కాల్ చేయండి"
        ),
        "site_label": "సైట్: హైదరాబాద్ • Oxygen Homes",
        "kiosk_label": "కియాస్క్ ID: ATC-HYD-01",
        "checkup_title": "పరీక్ష",
        "checkup_message": "పరీక్ష ప్రక్రియ తదుపరి దశలో జోడించబడుతుంది",
        "selected_language_label": "ఎంచుకున్న భాష",
        "back": "వెనుకకు",
        "doctor_alt": (
            "మీ AI హెల్త్ అసిస్టెంట్‌కు స్వాగతం! ఈరోజు మీ మార్గదర్శక పరీక్షను ప్రారంభిద్దాం."
        ),
    },
    "ta": {
        "get_started": "தொடங்கவும்",
        "welcome_title": "VINEXA™ க்கு வரவேற்கிறோம்",
        "welcome_subtitle": "எனி டைம் கிளினிக்கிற்கான AI சுகாதார நுண்ணறிவு தளம்",
        "welcome_description": (
            "வழிகாட்டப்பட்ட அறிகுறி பதிவு • உயிர் அறிகுறி திரையிடல் • மருத்துவர் ஆலோசனை ஆதரவு"
        ),
        "select_language": "உங்களுக்கு விருப்பமான மொழியைத் தேர்ந்தெடுக்கவும்",
        "start_checkup": "பரிசோதனையைத் தொடங்கவும்",
        "helper": "சுமார் 10–12 நிமிடங்கள் • தொடங்க மருத்துவ வரலாறு தேவையில்லை",
        "privacy_title": "தனியுரிமை பாதுகாக்கப்பட்டது:",
        "privacy_body": "DPDP சட்டத்திற்கு இணக்கம் | தரவு குறியாக்கம்",
        "note_title": "குறிப்பு:",
        "note_body": (
            "அனைத்து மருத்துவ மதிப்பீடுகளுக்கும் பதிவுசெய்யப்பட்ட மருத்துவர் (RMP) மதிப்பாய்வு தேவை"
        ),
        "emergency": (
            "மருத்துவ அவசரங்களில் Emergency Help அழுத்தவும் அல்லது உடனடியாக 108ஐ அழைக்கவும்"
        ),
        "site_label": "தளம்: ஹைதராபாத் • Oxygen Homes",
        "kiosk_label": "கியோஸ்க் ID: ATC-HYD-01",
        "checkup_title": "பரிசோதனை",
        "checkup_message": "பரிசோதனை பாய்வு அடுத்த கட்டத்தில் சேர்க்கப்படும்",
        "selected_language_label": "தேர்ந்தெடுக்கப்பட்ட மொழி",
        "back": "பின்செல்",
        "doctor_alt": (
            "உங்கள் AI சுகாதார உதவியாளருக்கு வரவேற்கிறோம்! இன்று வழிகாட்டப்பட்ட பரிசோதனையை தொடங்குவோம்."
        ),
    },
    "kn": {
        "get_started": "ಪ್ರಾರಂಭಿಸಿ",
        "welcome_title": "VINEXA™ ಗೆ ಸ್ವಾಗತ",
        "welcome_subtitle": "ಎನಿ ಟೈಮ್ ಕ್ಲಿನಿಕ್‌ಗಾಗಿ AI ಆರೋಗ್ಯ ಬುದ್ಧಿಮತ್ತೆ ವೇದಿಕೆ",
        "welcome_description": (
            "ಮಾರ್ಗದರ್ಶಿ ಲಕ್ಷಣ ಸಂಗ್ರಹ • ವೈಟಲ್ಸ್ ಸ್ಕ್ರೀನಿಂಗ್ • ವೈದ್ಯರ ಸಲಹೆ ಬೆಂಬಲ"
        ),
        "select_language": "ನಿಮ್ಮ ಆದ್ಯತೆಯ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "start_checkup": "ಪರೀಕ್ಷೆ ಪ್ರಾರಂಭಿಸಿ",
        "helper": "ಸುಮಾರು 10–12 ನಿಮಿಷಗಳು • ಪ್ರಾರಂಭಿಸಲು ವೈದ್ಯಕೀಯ ಇತಿಹಾಸ ಅಗತ್ಯವಿಲ್ಲ",
        "privacy_title": "ಗೌಪ್ಯತೆ ಸುರಕ್ಷಿತ:",
        "privacy_body": "DPDP ಕಾಯಿದೆ ಅನುಸರಣೆ | ಡೇಟಾ ಎನ್‌ಕ್ರಿಪ್ಟೆಡ್",
        "note_title": "ಗಮನಿಸಿ:",
        "note_body": (
            "ಎಲ್ಲಾ ವೈದ್ಯಕೀಯ ಮೌಲ್ಯಮಾಪನಗಳಿಗೆ ನೋಂದಾಯಿತ ವೈದ್ಯಕೀಯ ವೃತ್ತಿಪರರ (RMP) ಪರಿಶೀಲನೆ ಅಗತ್ಯ"
        ),
        "emergency": (
            "ವೈದ್ಯಕೀಯ ತುರ್ತು ಪರಿಸ್ಥಿತಿಯಲ್ಲಿ Emergency Help ಒತ್ತಿ ಅಥವಾ ತಕ್ಷಣ 108 ಕರೆ ಮಾಡಿ"
        ),
        "site_label": "ಸೈಟ್: ಹೈದರಾಬಾದ್ • Oxygen Homes",
        "kiosk_label": "ಕಿಯಾಸ್ಕ್ ID: ATC-HYD-01",
        "checkup_title": "ಪರೀಕ್ಷೆ",
        "checkup_message": "ಪರೀಕ್ಷಾ ಹರಿವು ಮುಂದಿನ ಹಂತದಲ್ಲಿ ಸೇರಿಸಲಾಗುತ್ತದೆ",
        "selected_language_label": "ಆಯ್ಕೆಮಾಡಿದ ಭಾಷೆ",
        "back": "ಹಿಂದೆ",
        "doctor_alt": (
            "ನಿಮ್ಮ AI ಆರೋಗ್ಯ ಸಹಾಯಕರಿಗೆ ಸ್ವಾಗತ! ಇಂದು ನಿಮ್ಮ ಮಾರ್ಗದರ್ಶಿ ಪರೀಕ್ಷೆಯನ್ನು ಪ್ರಾರಂಭಿಸೋಣ."
        ),
    },
}


def get_copy(language_code: str) -> UiCopy:
    return UI_COPY.get(language_code, UI_COPY["en"])
