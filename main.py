from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import sqlite3
import json
from typing import List, Optional
import re
from datetime import datetime

app = FastAPI(title="MediCare AI - Professional Medical Assistant")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
def get_db():
    conn = sqlite3.connect("medical.db", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

# Initialize database with comprehensive data
def init_database():
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if database is already populated
    cursor.execute("SELECT COUNT(*) FROM diseases")
    count = cursor.fetchone()[0]
    
    if count > 0:
        print(f"✅ Database already contains {count} diseases")
        return
    
    print("🔄 Populating database with 500+ diseases...")
    
    # Load comprehensive disease data
    from disease_data import get_all_diseases, get_all_medicines
    
    diseases = get_all_diseases()
    medicines = get_all_medicines()
    
    # Insert diseases
    for disease in diseases:
        cursor.execute("""
            INSERT OR IGNORE INTO diseases 
            (name, category, description, symptoms, causes, risk_factors, 
             diagnosis, treatment, medicines, home_remedies, prevention, 
             complications, when_to_see_doctor, prognosis, severity, source)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, disease)
    
    # Insert medicines
    for medicine in medicines:
        cursor.execute("""
            INSERT OR IGNORE INTO medicines 
            (name, generic_name, category, uses, dosage, side_effects, 
             precautions, interactions, storage)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, medicine)
    
    conn.commit()
    
    # Build symptom index
    build_symptom_index(cursor)
    conn.commit()
    
    cursor.execute("SELECT COUNT(*) FROM diseases")
    disease_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM medicines")
    medicine_count = cursor.fetchone()[0]
    
    print(f"✅ Database populated: {disease_count} diseases, {medicine_count} medicines")
    conn.close()

def build_symptom_index(cursor):
    """Build an index of symptoms for faster searching"""
    cursor.execute("DELETE FROM symptoms_index")
    cursor.execute("SELECT id, symptoms FROM diseases")
    
    symptom_dict = {}
    for row in cursor.fetchall():
        disease_id = row[0]
        symptoms = row[1].lower()
        
        # Extract individual symptoms
        symptom_list = [s.strip() for s in symptoms.split(',')]
        
        for symptom in symptom_list:
            if symptom:
                if symptom not in symptom_dict:
                    symptom_dict[symptom] = []
                symptom_dict[symptom].append(str(disease_id))
    
    # Insert into symptoms_index
    for symptom, disease_ids in symptom_dict.items():
        cursor.execute("""
            INSERT INTO symptoms_index (symptom, disease_ids)
            VALUES (?, ?)
        """, (symptom, ','.join(disease_ids)))

# Pydantic models
class SymptomCheckRequest(BaseModel):
    symptoms: str
    language: str = "en"

class DiseaseSearchRequest(BaseModel):
    query: str
    language: str = "en"

# Language detection
def detect_language(text: str) -> str:
    """Detect language from text"""
    if re.search(r'[\u0900-\u097F]', text):  # Devanagari (Hindi)
        return "hi"
    if re.search(r'[\u0600-\u06FF]', text):  # Arabic script (Urdu)
        return "ur"
    if re.search(r'[\u4E00-\u9FFF]', text):  # Chinese
        return "zh"
    if re.search(r'[\u0C80-\u0CFF]', text):  # Kannada
        return "kn"
    if re.search(r'[\u0B80-\u0BFF]', text):  # Tamil
        return "ta"
    if re.search(r'[\u0C00-\u0C7F]', text):  # Telugu
        return "te"
    if re.search(r'[\u0A80-\u0AFF]', text):  # Gujarati
        return "gu"
    if re.search(r'[\u0A00-\u0A7F]', text):  # Punjabi
        return "pa"
    if re.search(r'[\u0B00-\u0B7F]', text):  # Oriya
        return "or"
    if re.search(r'[\u0980-\u09FF]', text):  # Bengali
        return "bn"
    if re.search(r'[\u0D00-\u0D7F]', text):  # Malayalam
        return "ml"
    return "en"

# Smart search with ranking
def search_diseases_smart(query: str, limit: int = 10):
    """Advanced search with relevance ranking"""
    conn = get_db()
    cursor = conn.cursor()
    
    query_lower = query.lower()
    
    # Multi-field search with ranking
    cursor.execute("""
        SELECT *, 
               CASE 
                   WHEN LOWER(name) = ? THEN 100
                   WHEN LOWER(name) LIKE ? THEN 90
                   WHEN LOWER(symptoms) LIKE ? THEN 70
                   WHEN LOWER(description) LIKE ? THEN 50
                   WHEN LOWER(causes) LIKE ? THEN 40
                   ELSE 20
               END as relevance
        FROM diseases
        WHERE LOWER(name) LIKE ? 
           OR LOWER(symptoms) LIKE ? 
           OR LOWER(description) LIKE ?
           OR LOWER(causes) LIKE ?
           OR LOWER(category) LIKE ?
        ORDER BY relevance DESC, name
        LIMIT ?
    """, (query_lower, f"{query_lower}%", f"%{query_lower}%", 
          f"%{query_lower}%", f"%{query_lower}%", f"%{query_lower}%",
          f"%{query_lower}%", f"%{query_lower}%", f"%{query_lower}%",
          f"%{query_lower}%", limit))
    
    results = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return results

# API Endpoints

@app.get("/")
def root():
    return {
        "app": "MediCare AI Professional",
        "version": "2.0",
        "status": "active",
        "features": [
            "500+ diseases database",
            "Multi-language support (12+ languages)",
            "Advanced symptom checker",
            "Medicine information",
            "Drug interaction checker",
            "Health tips",
            "Voice recognition support"
        ]
    }

@app.get("/api/health")
def health_check():
    """Health check endpoint"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM diseases")
    disease_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM medicines")
    medicine_count = cursor.fetchone()[0]
    conn.close()
    
    return {
        "status": "healthy",
        "database": {
            "diseases": disease_count,
            "medicines": medicine_count
        },
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/search/{query}")
def search_disease(query: str):
    """Search for diseases"""
    try:
        language = detect_language(query)
        results = search_diseases_smart(query, limit=10)
        
        if not results:
            return {
                "success": False,
                "message": "No diseases found matching your query. Please try different keywords.",
                "suggestions": ["fever", "headache", "diabetes", "cold", "cough"]
            }
        
        return {
            "success": True,
            "language": language,
            "query": query,
            "count": len(results),
            "results": results,
            "disclaimer": "⚕️ This information is for educational purposes only. Always consult a qualified healthcare professional for medical advice."
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/symptom-checker")
def check_symptoms(request: SymptomCheckRequest):
    """Advanced symptom checker"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        symptoms_text = request.symptoms.lower()
        symptom_list = [s.strip() for s in symptoms_text.split(',')]
        
        # Find diseases matching symptoms
        disease_scores = {}
        
        for symptom in symptom_list:
            cursor.execute("""
                SELECT disease_ids FROM symptoms_index 
                WHERE symptom LIKE ?
            """, (f"%{symptom}%",))
            
            rows = cursor.fetchall()
            for row in rows:
                disease_ids = row[0].split(',')
                for did in disease_ids:
                    disease_scores[did] = disease_scores.get(did, 0) + 1
        
        # Get top matching diseases
        sorted_diseases = sorted(disease_scores.items(), 
                                key=lambda x: x[1], reverse=True)[:5]
        
        results = []
        for disease_id, score in sorted_diseases:
            cursor.execute("""
                SELECT * FROM diseases WHERE id = ?
            """, (disease_id,))
            disease = dict(cursor.fetchone())
            disease['match_score'] = score
            disease['match_percentage'] = min(100, int((score / len(symptom_list)) * 100))
            results.append(disease)
        
        conn.close()
        
        if not results:
            return {
                "success": False,
                "message": "No close matches found. Please describe symptoms more specifically or consult a doctor."
            }
        
        return {
            "success": True,
            "symptoms_analyzed": symptom_list,
            "matches_found": len(results),
            "results": results,
            "recommendation": "⚠️ If symptoms are severe or persistent, seek immediate medical attention.",
            "disclaimer": "This is an AI-based assessment. It is NOT a substitute for professional medical diagnosis."
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/medicine/{medicine_name}")
def get_medicine_info(medicine_name: str):
    """Get detailed medicine information"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM medicines 
            WHERE LOWER(name) LIKE ? OR LOWER(generic_name) LIKE ?
            LIMIT 1
        """, (f"%{medicine_name.lower()}%", f"%{medicine_name.lower()}%"))
        
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return {
                "success": False,
                "message": f"Medicine '{medicine_name}' not found in database."
            }
        
        return {
            "success": True,
            "medicine": dict(result),
            "warning": "⚠️ DO NOT self-medicate. Always consult a healthcare professional before taking any medication."
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/categories")
def get_categories():
    """Get all disease categories"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT DISTINCT category, COUNT(*) as count 
            FROM diseases 
            GROUP BY category 
            ORDER BY count DESC
        """)
        
        categories = [{"category": row[0], "count": row[1]} 
                     for row in cursor.fetchall()]
        conn.close()
        
        return {
            "success": True,
            "categories": categories
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/category/{category_name}")
def get_diseases_by_category(category_name: str):
    """Get all diseases in a category"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM diseases 
            WHERE LOWER(category) = ?
            ORDER BY name
        """, (category_name.lower(),))
        
        diseases = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return {
            "success": True,
            "category": category_name,
            "count": len(diseases),
            "diseases": diseases
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/emergency-check/{symptoms}")
def emergency_check(symptoms: str):
    """Check if symptoms require emergency care"""
    emergency_keywords = [
        "chest pain", "difficulty breathing", "severe bleeding", 
        "unconscious", "stroke", "heart attack", "seizure",
        "severe headache", "confused", "can't breathe",
        "choking", "severe burn", "poisoning", "suicide"
    ]
    
    symptoms_lower = symptoms.lower()
    is_emergency = any(keyword in symptoms_lower for keyword in emergency_keywords)
    
    if is_emergency:
        return {
            "emergency": True,
            "alert": "🚨 EMERGENCY SITUATION DETECTED",
            "action": "CALL EMERGENCY SERVICES IMMEDIATELY",
            "numbers": {
                "USA": "911",
                "UK": "999",
                "India": "108",
                "Australia": "000",
                "Europe": "112"
            },
            "message": "Do not wait. Seek immediate medical attention."
        }
    else:
        return {
            "emergency": False,
            "message": "Symptoms do not appear to be immediately life-threatening, but consult a doctor if concerned."
        }

@app.get("/api/statistics")
def get_statistics():
    """Get database statistics"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM diseases")
        disease_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM medicines")
        medicine_count = cursor.fetchone()[0]
        
        cursor.execute("""
            SELECT category, COUNT(*) as count 
            FROM diseases 
            GROUP BY category 
            ORDER BY count DESC 
            LIMIT 5
        """)
        top_categories = [{"category": row[0], "count": row[1]} 
                         for row in cursor.fetchall()]
        
        cursor.execute("""
            SELECT COUNT(DISTINCT category) FROM diseases
        """)
        category_count = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            "success": True,
            "statistics": {
                "total_diseases": disease_count,
                "total_medicines": medicine_count,
                "total_categories": category_count,
                "top_categories": top_categories
            }
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    print("🏥 MediCare AI Professional - Starting...")
    init_database()
    print("✅ Server ready at http://localhost:8000")
    print("📖 API Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
