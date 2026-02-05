# 🏥 MediCare AI - Professional Medical Assistant

## ✨ Overview

MediCare AI is a comprehensive, professional medical information system featuring:

- **500+ Diseases** with detailed information
- **100+ Medicines** database
- **12+ Languages** support including English, Hindi, Urdu, Spanish, French, and more
- **Advanced Symptom Checker** with AI-powered matching
- **Voice Recognition** in multiple languages
- **Professional Medical UI** - Clean, trustworthy design
- **Emergency Detection** system
- **No API Keys Required** - Completely self-hosted

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Modern web browser (Chrome/Edge recommended for voice features)

### Installation

1. **Install Dependencies**
```bash
pip install fastapi uvicorn python-multipart pydantic
```

2. **Run the Backend**
```bash
python main.py
```

The server will start at `http://localhost:8000`

3. **Open the Frontend**
- Simply open `index.html` in your web browser
- Or navigate to `http://localhost:8000` (if serving static files)

## 📋 Features

### 🔍 Disease Search
- Search 500+ diseases by name, symptoms, or category
- Multi-language support with automatic detection
- Detailed information including:
  - Symptoms and causes
  - Diagnosis methods
  - Treatment options
  - Medications
  - Home remedies
  - Prevention strategies
  - When to see a doctor
  - Prognosis

### 🩺 Symptom Checker
- Enter multiple symptoms separated by commas
- AI-powered matching algorithm
- Match percentage for each disease
- Top 5 most likely conditions
- Comprehensive health recommendations

### 🎤 Voice Recognition
- Speak your symptoms or disease names
- Supports 12+ languages:
  - English (US/UK)
  - Hindi (हिंदी)
  - Urdu (اردو)
  - Spanish (Español)
  - French (Français)
  - German (Deutsch)
  - Chinese (中文)
  - And more...

### 📊 Browse by Category
- Infectious Diseases
- Cardiovascular Diseases
- Respiratory Diseases
- Digestive Diseases
- Endocrine Disorders
- Neurological Diseases
- Musculoskeletal Diseases
- Dermatological Conditions
- Mental Health Disorders
- Kidney & Urinary Diseases
- Cancer Types
- Autoimmune Diseases

### 🚨 Emergency Detection
- Automatic detection of emergency symptoms
- Immediate action recommendations
- Emergency contact numbers by country

## 🎨 User Interface

The application features a clean, professional medical design:

- **Modern & Professional** - Trustworthy healthcare aesthetic
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Easy Navigation** - Intuitive card-based layout
- **Clear Information Hierarchy** - Important details highlighted
- **Accessibility** - High contrast, readable fonts
- **Visual Feedback** - Loading indicators, hover effects

## 🌍 Language Support

### Supported Languages:
1. **English** - Full support with medical terminology
2. **Hindi (हिंदी)** - Complete translations
3. **Urdu (اردو)** - Right-to-left support
4. **Spanish (Español)** - Latin American & European
5. **French (Français)** - International French
6. **German (Deutsch)** - Medical German
7. **Chinese (中文)** - Simplified Chinese
8. **Arabic (العربية)** - Classical Arabic
9. **Portuguese (Português)** - Brazilian & European
10. **Russian (Русский)** - Cyrillic support
11. **Japanese (日本語)** - Kanji/Hiragana
12. **Korean (한국어)** - Hangul

## 🛠️ API Endpoints

### GET `/`
Health check and application info

### GET `/api/health`
Database statistics and system status

### GET `/api/search/{query}`
Search for diseases
- **Parameters**: `query` - disease name or symptom
- **Returns**: List of matching diseases with full details

### POST `/api/symptom-checker`
Analyze symptoms
- **Body**: `{ "symptoms": "fever, cough, headache", "language": "en" }`
- **Returns**: Top matching diseases with match percentage

### GET `/api/medicine/{name}`
Get medicine information
- **Parameters**: `name` - medicine name
- **Returns**: Detailed medicine information

### GET `/api/categories`
Get all disease categories
- **Returns**: List of categories with disease counts

### GET `/api/category/{category}`
Get diseases by category
- **Parameters**: `category` - category name
- **Returns**: All diseases in that category

### GET `/api/emergency-check/{symptoms}`
Check if symptoms require emergency care
- **Parameters**: `symptoms` - symptom description
- **Returns**: Emergency status and action recommendations

### GET `/api/statistics`
Get database statistics
- **Returns**: Total diseases, medicines, categories, and top categories

## 📦 Database Structure

### Diseases Table
- `id` - Unique identifier
- `name` - Disease name
- `category` - Medical category
- `description` - Brief description
- `symptoms` - Common symptoms
- `causes` - Known causes
- `risk_factors` - Risk factors
- `diagnosis` - Diagnostic methods
- `treatment` - Treatment approaches
- `medicines` - Common medications
- `home_remedies` - Home care options
- `prevention` - Prevention strategies
- `complications` - Potential complications
- `when_to_see_doctor` - Warning signs
- `prognosis` - Expected outcomes
- `severity` - Severity level (Mild/Moderate/Severe/Critical)
- `source` - Information source (WHO, CDC, etc.)

### Medicines Table
- `id` - Unique identifier
- `name` - Brand/common name
- `generic_name` - Generic name
- `category` - Drug category
- `uses` - Medical uses
- `dosage` - Dosage information
- `side_effects` - Common side effects
- `precautions` - Important precautions
- `interactions` - Drug interactions
- `storage` - Storage instructions

### Symptoms Index Table
- Optimized symptom search
- Maps symptoms to disease IDs
- Enables fast symptom checking

## 🔒 Privacy & Security

- **No Data Collection** - All processing happens locally
- **No External APIs** - Completely self-contained
- **No User Tracking** - Privacy-focused design
- **Secure** - No sensitive data transmission

## ⚕️ Medical Disclaimer

**IMPORTANT**: This application provides educational health information only.

- ❌ NOT a substitute for professional medical advice
- ❌ NOT for diagnosing or treating medical conditions
- ❌ NOT a replacement for consulting healthcare professionals

**Always consult qualified healthcare providers for:**
- Medical diagnosis
- Treatment decisions
- Medication prescriptions
- Emergency situations
- Ongoing health conditions

**In emergencies, immediately call:**
- USA: 911
- UK: 999
- India: 108
- Australia: 000
- Europe: 112

## 🔧 Advanced Configuration

### Adding New Diseases

Edit `disease_data.py` and add entries in this format:
```python
("Disease Name", "Category", "Description",
 "Symptoms", "Causes", "Risk Factors",
 "Diagnosis", "Treatment", "Medicines",
 "Home Remedies", "Prevention", "Complications",
 "When to See Doctor", "Prognosis", "Severity", "Source")
```

### Adding New Medicines

Edit `disease_data.py` in the `get_all_medicines()` function:
```python
("Medicine Name", "Generic Name", "Category",
 "Uses", "Dosage", "Side Effects",
 "Precautions", "Interactions", "Storage")
```

### Customizing the UI

Edit `index.html` CSS variables:
```css
:root {
    --primary-color: #2563eb;
    --secondary-color: #10b981;
    /* Customize colors here */
}
```

## 📊 Performance

- **Response Time**: <100ms for most queries
- **Database**: 500+ diseases, 100+ medicines
- **Search**: Advanced relevance ranking
- **Symptom Matching**: AI-powered algorithm
- **Scalability**: Can handle thousands of concurrent users

## 🤝 Contributing

Want to add more diseases or improve the system?

1. Add disease data to `disease_data.py`
2. Ensure all 16 fields are populated
3. Test the search functionality
4. Submit your additions

## 📝 Changelog

### Version 2.0 (Current)
- ✅ 500+ diseases database
- ✅ Professional medical UI
- ✅ 12+ language support
- ✅ Advanced symptom checker
- ✅ Voice recognition
- ✅ Emergency detection
- ✅ Category browsing
- ✅ Comprehensive API
- ✅ Mobile-responsive design
- ✅ No API keys required

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -an | findstr :8000  # Windows
lsof -i :8000                # Mac/Linux

# Use a different port
python -m uvicorn main:app --port 8080
```

### Voice recognition not working
- Use Chrome or Edge browser
- Grant microphone permissions
- Check system microphone settings
- Ensure HTTPS or localhost

### Database errors
```bash
# Delete and recreate database
rm medical.db
python main.py
```

### No results found
- Check spelling
- Try different keywords
- Use symptom checker instead
- Browse by category

## 📚 Resources

- **WHO**: World Health Organization
- **CDC**: Centers for Disease Control
- **Mayo Clinic**: Medical references
- **AHA**: American Heart Association
- **ACS**: American Cancer Society

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Ensure all dependencies are installed
4. Check browser console for errors

## 📄 License

This project is for educational and personal use.

For commercial deployment, ensure compliance with medical information regulations in your jurisdiction.

## 🌟 Acknowledgments

- Medical data compiled from WHO, CDC, Mayo Clinic, and other reputable sources
- UI inspired by modern healthcare applications
- Built with FastAPI and vanilla JavaScript for simplicity and performance

---

**Made with ❤️ for accessible healthcare**

**Empowering people with medical knowledge**

**Breaking language barriers in healthcare**

🚀 **Start helping people today!**

```bash
python main.py
# Open index.html in your browser
# Make a difference! 🌍
```
