"""
Enhanced Recipe Aroma Predictor API with 5000 Indian Cuisines Dataset
Multi-tier prediction system with scientific accuracy and beautiful dish images
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import json
import re
import numpy as np
import logging

# Import all prediction systems
try:
    from indian_cuisine_ml import IndianCuisineAromaPredictor
    from indian_dataset_loader import IndianCuisineDatasetLoader
    INDIAN_AVAILABLE = True
    print("✅ Indian Cuisine Predictor loaded")
except ImportError as e:
    INDIAN_AVAILABLE = False
    print(f"⚠️ Indian predictor not available: {e}")

try:
    from flavordb_predictor import FlavorDBPredictor
    FLAVORDB_AVAILABLE = True
    print("✅ FlavorDB Scientific Predictor loaded")
except ImportError as e:
    FLAVORDB_AVAILABLE = False
    print(f"⚠️ FlavorDB predictor not available: {e}")

try:
    from rf_predict import RFAromaPredictor
    RF_AVAILABLE = True
    print("✅ Random Forest predictor loaded")
except ImportError as e:
    RF_AVAILABLE = False
    print(f"⚠️ RF predictor not available: {e}")

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Enhanced Indian Cuisine Aroma Predictor API",
    description="AI-powered recipe to aroma prediction with 5000 Indian cuisines + images",
    version="4.0.0 - Indian Cuisine Enhanced Edition"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize predictors globally
indian_predictor = None
indian_loader = None
flavordb_predictor = None
rf_predictor = None

# Load all predictors
try:
    if INDIAN_AVAILABLE:
        indian_predictor = IndianCuisineAromaPredictor()
        indian_loader = IndianCuisineDatasetLoader()
        indian_predictor.load_model()
        indian_loader.load_dataset()
        print("🍛 Indian Cuisine system loaded!")
    
    if FLAVORDB_AVAILABLE:
        flavordb_predictor = FlavorDBPredictor()
        flavordb_predictor.load_data()
        print("🧪 FlavorDB system loaded!")
    
    if RF_AVAILABLE:
        rf_predictor = RFAromaPredictor()
        rf_predictor.load_model()
        print("🤖 Random Forest system loaded!")
    
    print("✅ All prediction systems initialized!")
except Exception as e:
    print(f"⚠️ Error initializing predictors: {e}")
    logger.error(f"Predictor initialization error: {e}")

# Request Models
class RecipeRequest(BaseModel):
    ingredients: List[str]
    recipe_name: Optional[str] = ""
    cooking_method: Optional[str] = ""

class IndianDishRequest(BaseModel):
    dish_name: str
    ingredients: Optional[str] = ""
    region: Optional[str] = ""
    course: Optional[str] = ""

class DishSearchRequest(BaseModel):
    query: str
    limit: Optional[int] = 10

class ChatRequest(BaseModel):
    message: str
    context: Optional[Dict] = None

class Recipe(BaseModel):  # For backward compatibility
    text: str

# Utility Functions
def categorize_aroma(aroma: str) -> str:
    """Categorize aroma into broader categories"""
    spice_aromas = ['spicy', 'aromatic', 'pungent', 'warming', 'hot', 'peppery']
    sweet_aromas = ['sweet', 'vanilla', 'caramel', 'honey', 'fruity', 'floral']
    savory_aromas = ['savory', 'umami', 'meaty', 'roasted', 'grilled', 'smoky']
    fresh_aromas = ['fresh', 'citrusy', 'herbal', 'minty', 'green', 'crisp']
    rich_aromas = ['rich', 'creamy', 'buttery', 'nutty', 'oily', 'luxurious']
    earthy_aromas = ['earthy', 'woody', 'musty', 'soil', 'mushroom']
    
    aroma_lower = aroma.lower()
    
    if any(word in aroma_lower for word in spice_aromas):
        return 'Spice'
    elif any(word in aroma_lower for word in sweet_aromas):
        return 'Sweet'
    elif any(word in aroma_lower for word in savory_aromas):
        return 'Savory'
    elif any(word in aroma_lower for word in fresh_aromas):
        return 'Fresh'
    elif any(word in aroma_lower for word in rich_aromas):
        return 'Rich'
    elif any(word in aroma_lower for word in earthy_aromas):
        return 'Earthy'
    else:
        return 'General'

def get_intensity_level(confidence: float) -> str:
    """Convert confidence to intensity level"""
    if confidence > 0.8:
        return 'Very Strong'
    elif confidence > 0.6:
        return 'Strong'
    elif confidence > 0.4:
        return 'Moderate'
    elif confidence > 0.2:
        return 'Mild'
    else:
        return 'Subtle'

def extract_aroma_keywords(text: str) -> List[str]:
    """Extract aroma keywords from text"""
    aroma_keywords = {
        'spicy': ['spicy', 'hot', 'chili', 'pepper', 'jalapeño', 'cayenne'],
        'sweet': ['sweet', 'sugar', 'honey', 'syrup', 'caramel'],
        'savory': ['savory', 'salty', 'umami', 'broth'],
        'aromatic': ['aromatic', 'fragrant', 'perfumed'],
        'citrusy': ['citrus', 'lemon', 'lime', 'orange', 'zest'],
        'herbal': ['herbs', 'basil', 'oregano', 'thyme', 'rosemary'],
        'smoky': ['smoke', 'smoked', 'grilled', 'barbecue', 'charred'],
        'nutty': ['nuts', 'almond', 'walnut', 'peanut', 'cashew'],
        'floral': ['floral', 'rose', 'lavender', 'jasmine'],
        'earthy': ['earthy', 'mushroom', 'soil', 'woody']
    }
    
    found_aromas = []
    text_lower = text.lower()
    
    for aroma, keywords in aroma_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            found_aromas.append(aroma)
    
    return found_aromas

def get_enhanced_prediction(ingredients: List[str], recipe_name: str = "", cooking_method: str = "") -> Dict:
    """Get enhanced prediction with Indian cuisine prioritization"""
    
    # Check if this might be an Indian dish
    combined_text = f"{recipe_name} {' '.join(ingredients)} {cooking_method}".lower()
    indian_keywords = ['indian', 'curry', 'masala', 'biryani', 'dal', 'paneer', 'tandoori', 
                      'samosa', 'dosa', 'chapati', 'naan', 'roti', 'paratha', 'dhokla',
                      'idli', 'vada', 'upma', 'poha', 'lassi', 'raita', 'chutney']
    is_likely_indian = any(keyword in combined_text for keyword in indian_keywords)
    
    all_aromas = {}
    prediction_methods = []
    dish_info = None
    
    if is_likely_indian and INDIAN_AVAILABLE and indian_predictor:
        # Use Indian cuisine predictor as primary method
        try:
            indian_result = indian_predictor.predict_aromas(
                dish_name=recipe_name,
                ingredients=', '.join(ingredients),
                course=cooking_method
            )
            
            # Indian predictor (weight: 0.6)
            if indian_result and 'predicted_aromas' in indian_result:
                for aroma_data in indian_result['predicted_aromas']:
                    aroma = aroma_data['aroma']
                    confidence = aroma_data['confidence']
                    all_aromas[aroma] = all_aromas.get(aroma, 0) + (confidence * 0.6)
                prediction_methods.append(f"🍛 Indian Cuisine ML (Primary - {len(indian_result.get('predicted_aromas', []))} aromas)")
                dish_info = indian_result.get('dish_info')
        except Exception as e:
            logger.error(f"Indian predictor error: {e}")
    
    # FlavorDB2 predictor
    if FLAVORDB_AVAILABLE and flavordb_predictor:
        try:
            flavordb_result = flavordb_predictor.predict_aromas(ingredients, recipe_name)
            if flavordb_result and 'predicted_aromas' in flavordb_result:
                weight = 0.25 if is_likely_indian else 0.5
                for aroma_data in flavordb_result['predicted_aromas']:
                    aroma = aroma_data['aroma']
                    confidence = aroma_data['confidence']
                    all_aromas[aroma] = all_aromas.get(aroma, 0) + (confidence * weight)
                priority = "Secondary" if is_likely_indian else "Primary"
                prediction_methods.append(f"🧪 FlavorDB2 ({priority} - {len(flavordb_result.get('predicted_aromas', []))} aromas)")
        except Exception as e:
            logger.error(f"FlavorDB error: {e}")
    
    # Random Forest predictor
    if RF_AVAILABLE and rf_predictor:
        try:
            rf_result = rf_predictor.predict_aromas(combined_text)
            if rf_result and 'predicted_aromas' in rf_result:
                weight = 0.15 if is_likely_indian else 0.35
                for aroma_data in rf_result['predicted_aromas']:
                    aroma = aroma_data['aroma']
                    confidence = aroma_data['confidence']
                    all_aromas[aroma] = all_aromas.get(aroma, 0) + (confidence * weight)
                priority = "Tertiary" if is_likely_indian else "Secondary"
                prediction_methods.append(f"🤖 Random Forest ({priority} - {len(rf_result.get('predicted_aromas', []))} aromas)")
        except Exception as e:
            logger.error(f"RF error: {e}")
    
    # Keywords fallback
    keyword_aromas = extract_aroma_keywords(combined_text)
    for aroma in keyword_aromas:
        all_aromas[aroma] = all_aromas.get(aroma, 0) + 0.15
    if keyword_aromas:
        prediction_methods.append(f"🔤 Enhanced Keywords (Fallback - {len(keyword_aromas)} aromas)")
    
    # Apply earthy suppression
    if 'earthy' in all_aromas:
        all_aromas['earthy'] *= 0.6
    
    # Format final results
    sorted_aromas = sorted(all_aromas.items(), key=lambda x: x[1], reverse=True)
    
    final_aromas = []
    for aroma, score in sorted_aromas[:12]:
        final_aromas.append({
            'aroma': aroma,
            'confidence': min(score, 1.0),
            'intensity': get_intensity_level(score),
            'category': categorize_aroma(aroma)
        })
    
    overall_confidence = np.mean([a['confidence'] for a in final_aromas[:5]]) if final_aromas else 0.0
    
    return {
        'recipe_name': recipe_name or "Unknown Recipe",
        'ingredients': ingredients,
        'predicted_aromas': final_aromas,
        'prediction_methods': prediction_methods,
        'overall_confidence': overall_confidence,
        'total_ingredients_analyzed': len(ingredients),
        'is_indian_cuisine': is_likely_indian,
        'dish_info': dish_info
    }

def intelligent_chat(message: str, context: Dict = None) -> str:
    """Enhanced intelligent chat with Indian cuisine knowledge"""
    message_lower = message.lower().strip()
    
    # Recipe analysis intent
    if any(word in message_lower for word in ['analyze', 'predict', 'aroma', 'flavor', 'taste']) and \
       any(word in message_lower for word in ['recipe', 'dish', 'food', 'ingredient']):
        
        # Extract recipe text
        recipe_text = message
        for remove_word in ['analyze', 'predict', 'what', 'would', 'taste', 'like', 'smell', 'aroma', 'flavor']:
            recipe_text = recipe_text.replace(remove_word, '', 1)
        recipe_text = recipe_text.strip()
        
        if len(recipe_text) > 3:
            try:
                ingredients = [recipe_text]  # Simple conversion
                result = get_enhanced_prediction(ingredients, recipe_text)
                
                if result['predicted_aromas']:
                    top_aromas = [a['aroma'] for a in result['predicted_aromas'][:5]]
                    confidence = result['overall_confidence']
                    methods = ", ".join(result['prediction_methods'])
                    
                    response = f"🔬 **Live AI Analysis**: \"{recipe_text}\" would have these aromas: **{', '.join(top_aromas)}**!\n\n"
                    response += f"The primary aroma is **{result['predicted_aromas'][0]['aroma']}** with {confidence*100:.1f}% confidence.\n\n"
                    
                    if result['is_indian_cuisine']:
                        response += "🍛 **Indian Cuisine Detected!** Using our enhanced 5000-dish database for maximum accuracy!\n\n"
                    
                    response += f"🧪 **Methods Used**: {methods} ✨"
                    
                    return response
            except Exception as e:
                logger.error(f"Chat analysis error: {e}")
    
    # Default responses based on keywords
    if any(word in message_lower for word in ['indian', 'curry', 'biryani', 'masala', 'tandoori']):
        return "🍛 **Indian Cuisine Expert!** I specialize in analyzing Indian dishes using our 5000-recipe database! Ask me about specific dishes like 'analyze butter chicken' or regional cuisines! 🌶️✨"
    
    elif any(word in message_lower for word in ['how', 'why', 'what', 'explain', 'algorithm', 'model']):
        return "🤖 **Our Algorithm**: Multi-tier prediction system:\n1. **Indian Cuisine ML**: 5000-dish specialized predictor\n2. **FlavorDB2**: 25,595 real flavor molecules\n3. **Random Forest**: 97.1% accuracy backup\n4. **Smart Detection**: Auto-identifies Indian vs global cuisine! 🧪✨"
    
    elif any(word in message_lower for word in ['example', 'sample', 'demo', 'show', 'try']):
        return "🧪 **Try These Examples**:\n\n**Indian Dishes**:\n• \"analyze butter chicken\" → rich, creamy, aromatic\n• \"predict biryani aromas\" → fragrant, spicy, complex\n\n**Global Dishes**:\n• \"chocolate cake\" → sweet, rich, floral\n• \"grilled salmon\" → smoky, oceanic, savory\n\nJust say \"analyze [any dish]\" for instant predictions! 🍛✨"
    
    else:
        import random
        responses = [
            "🍛 I'm your AI culinary expert with access to 5000 Indian dishes plus global cuisine data! Ask me to analyze recipes or explain flavor science! ✨",
            "🧪 Hi! I specialize in aroma prediction using real scientific data + Indian cuisine expertise! Try 'analyze butter chicken'! 🌶️",
            "🤖 I'm powered by multiple AI systems including specialized Indian cuisine ML! Ask about recipes or cooking styles! 🇮🇳✨"
        ]
        return random.choice(responses)

# API Endpoints

@app.get("/")
def root():
    """API health check"""
    system_status = "Indian Enhanced" if INDIAN_AVAILABLE else "Global Scientific" if FLAVORDB_AVAILABLE else "ML Fallback"
    
    features = ["🍛 5000 Indian Cuisines Database", "🖼️ Beautiful Dish Images"]
    if FLAVORDB_AVAILABLE:
        features.append("🧪 Scientific FlavorDB2")
    if RF_AVAILABLE:
        features.append("🤖 Random Forest ML")
    
    return {
        "message": "Enhanced Recipe Aroma Predictor API",
        "version": "4.0.0 - Indian Cuisine Enhanced Edition",
        "system_status": system_status,
        "features": features,
        "endpoints": ["/predict", "/predict-indian-dish", "/search-dishes", "/dish-info/{dish_name}", "/chat"]
    }

@app.post("/predict")
async def predict_aromas(request: RecipeRequest):
    """Enhanced prediction endpoint with Indian cuisine support"""
    try:
        result = get_enhanced_prediction(
            ingredients=request.ingredients,
            recipe_name=request.recipe_name,
            cooking_method=request.cooking_method
        )
        return {"prediction": result, "status": "success"}
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/predict-indian-dish")
async def predict_indian_dish(request: IndianDishRequest):
    """Predict aromas for Indian dishes with enhanced accuracy"""
    if not INDIAN_AVAILABLE:
        raise HTTPException(status_code=503, detail="Indian cuisine predictor not available")
    
    try:
        result = indian_predictor.predict_aromas(
            dish_name=request.dish_name,
            ingredients=request.ingredients,
            region=request.region,
            course=request.course
        )
        return {"prediction": result, "status": "success"}
    except Exception as e:
        logger.error(f"Indian dish prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/search-dishes")
async def search_dishes(request: DishSearchRequest):
    """Search for Indian dishes in the dataset"""
    if not INDIAN_AVAILABLE:
        raise HTTPException(status_code=503, detail="Indian cuisine database not available")
    
    try:
        dishes = indian_loader.search_dishes(request.query, request.limit)
        return {"dishes": dishes, "status": "success"}
    except Exception as e:
        logger.error(f"Dish search error: {e}")
        raise HTTPException(status_code=500, detail=f"Search error: {str(e)}")

@app.get("/dish-info/{dish_name}")
async def get_dish_info(dish_name: str):
    """Get detailed information about a specific dish"""
    if not INDIAN_AVAILABLE:
        raise HTTPException(status_code=503, detail="Indian cuisine database not available")
    
    try:
        dish_info = indian_loader.get_dish_info(dish_name)
        if dish_info:
            return {"dish_info": dish_info, "status": "success"}
        else:
            return {"dish_info": None, "status": "not_found"}
    except Exception as e:
        logger.error(f"Dish info error: {e}")
        raise HTTPException(status_code=500, detail=f"Dish info error: {str(e)}")

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """Enhanced chatbot endpoint with intelligent responses"""
    try:
        response = intelligent_chat(request.message, request.context)
        return {"response": response, "status": "success"}
    except Exception as e:
        logger.error(f"Chat error: {e}")
        return {"response": "I'm having trouble processing that right now. Could you try rephrasing your question?", "status": "error"}

# Backward compatibility endpoints
@app.post("/predict-detailed")
async def predict_detailed(recipe: Recipe):
    """Backward compatibility endpoint"""
    ingredients = [ing.strip() for ing in recipe.text.split(',') if ing.strip()]
    request = RecipeRequest(ingredients=ingredients, recipe_name=recipe.text)
    return await predict_aromas(request)

@app.get("/status")
async def get_status():
    """Get system status"""
    primary_method = "Indian Cuisine Enhanced" if INDIAN_AVAILABLE else "Scientific FlavorDB" if FLAVORDB_AVAILABLE else "Random Forest" if RF_AVAILABLE else "Basic Keywords"
    
    return {
        "is_ready": INDIAN_AVAILABLE or FLAVORDB_AVAILABLE or RF_AVAILABLE,
        "primary_method": primary_method,
        "available_methods": [
            {"name": "Indian Cuisine ML", "available": INDIAN_AVAILABLE, "priority": 1},
            {"name": "Scientific FlavorDB", "available": FLAVORDB_AVAILABLE, "priority": 2},
            {"name": "Random Forest ML", "available": RF_AVAILABLE, "priority": 3}
        ],
        "prediction_quality": "Enhanced Indian Cuisine" if INDIAN_AVAILABLE else "High Scientific" if FLAVORDB_AVAILABLE else "Good ML" if RF_AVAILABLE else "Basic",
        "features": {
            "indian_dishes": INDIAN_AVAILABLE,
            "dish_images": INDIAN_AVAILABLE,
            "diverse_aromas": True,
            "scientific_compounds": FLAVORDB_AVAILABLE,
            "regional_cuisine": INDIAN_AVAILABLE
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Enhanced Indian Cuisine Aroma Predictor API...")
    print(f"🍛 Indian Cuisine: {'Ready' if INDIAN_AVAILABLE else 'Not Available'}")
    print(f"🧪 FlavorDB: {'Ready' if FLAVORDB_AVAILABLE else 'Not Available'}")
    print(f"🤖 Random Forest: {'Ready' if RF_AVAILABLE else 'Not Available'}")
    
    try:
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
    except Exception as e:
        print(f"❌ Server failed to start: {e}")
        import traceback
        traceback.print_exc()
