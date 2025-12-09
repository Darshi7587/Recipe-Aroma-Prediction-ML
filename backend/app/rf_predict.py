"""
Random Forest-based prediction module for recipe aroma prediction
Integrated with FlavorDB2 scientific aroma data
"""

import os
import json
from typing import List, Dict, Optional
from rf_model import RecipeAromaPredictor
from flavordb_predictor import get_flavordb_predictor, predict_scientific_aromas

class AromaPredictor:
    def __init__(self, model_path: str = None, labels_path: str = None):
        # Auto-detect model paths
        if model_path is None:
            possible_paths = [
                'rf_aroma_model.pkl',
                'backend/app/rf_aroma_model.pkl',
                os.path.join(os.path.dirname(__file__), 'rf_aroma_model.pkl')
            ]
            for path in possible_paths:
                if os.path.exists(path):
                    model_path = path
                    break
            else:
                model_path = 'rf_aroma_model.pkl'  # default fallback
        
        if labels_path is None:
            possible_paths = [
                'aroma_labels.json',
                'backend/app/aroma_labels.json',
                os.path.join(os.path.dirname(__file__), 'aroma_labels.json')
            ]
            for path in possible_paths:
                if os.path.exists(path):
                    labels_path = path
                    break
            else:
                labels_path = 'aroma_labels.json'  # default fallback
        self.model_path = model_path
        self.labels_path = labels_path
        self.predictor = None
        self.labels = []
        self._load_model()
    
    def _load_model(self):
        """Load the trained Random Forest model"""
        try:
            if os.path.exists(self.model_path):
                self.predictor = RecipeAromaPredictor()
                self.predictor.load_model(self.model_path)
                
                # Load labels
                if os.path.exists(self.labels_path):
                    with open(self.labels_path, 'r') as f:
                        self.labels = json.load(f)
                
                print(f"✅ Aroma prediction model loaded successfully")
                print(f"   Model supports {len(self.labels)} aroma categories")
            else:
                print(f"⚠️  Model file not found: {self.model_path}")
                print("   Please run the training script first: python train_rf_model.py")
                self.predictor = None
        
        except Exception as e:
            print(f"❌ Error loading model: {str(e)}")
            self.predictor = None
    
    def is_model_available(self) -> bool:
        """Check if the model is loaded and ready"""
        return self.predictor is not None and self.predictor.is_trained
    
    def predict_aroma(self, recipe_text: str, threshold: float = 0.2, top_k: int = 8) -> List[Dict[str, float]]:
        """
        Predict aromas for a given recipe text using scientific FlavorDB2 data first,
        then ML model, then fallback to keyword matching
        
        Args:
            recipe_text: The recipe text (ingredients + instructions)
            threshold: Minimum confidence threshold for predictions
            top_k: Maximum number of aromas to return
            
        Returns:
            List of dictionaries with 'label' and 'score' keys
        """
        if not recipe_text or not recipe_text.strip():
            return [{'label': 'neutral', 'score': 0.5}]
        
        try:
            # 🧬 PRIORITY 1: Use scientific FlavorDB2 predictor
            scientific_predictions = predict_scientific_aromas(recipe_text, top_k=top_k)
            
            # If we have good scientific predictions, use them
            if scientific_predictions and len(scientific_predictions) > 1:
                # Filter out low-confidence predictions
                good_predictions = [p for p in scientific_predictions if p.get('score', 0) > threshold]
                if good_predictions:
                    print(f"🧬 Using scientific FlavorDB2 predictions for: {recipe_text[:50]}...")
                    return good_predictions[:top_k]
            
            # 🤖 PRIORITY 2: Use trained Random Forest model if available
            if self.is_model_available():
                predictions = self.predictor.predict(recipe_text, threshold=threshold, top_k=top_k)
                
                # Ensure we always return at least one prediction
                if predictions:
                    print(f"🤖 Using ML model predictions for: {recipe_text[:50]}...")
                    return predictions
            
            # 📝 PRIORITY 3: Fallback to enhanced keyword-based prediction
            print(f"📝 Using fallback predictions for: {recipe_text[:50]}...")
            fallback_results = self._fallback_prediction(recipe_text)
            return fallback_results[:top_k] if fallback_results else [{'label': 'neutral', 'score': 0.5}]
                
        except Exception as e:
            print(f"Error during prediction: {str(e)}")
            return self._fallback_prediction(recipe_text)[:top_k]
    
    def _fallback_prediction(self, recipe_text: str) -> List[Dict[str, float]]:
        """
        Fallback prediction using simple keyword matching
        Used when the ML model is not available
        """
        recipe_text = recipe_text.lower()
        aromas = []
        
        # Enhanced keyword-based aroma detection with more ingredients
        keyword_aromas = {
            # Fruits - SWEET and FRESH profiles
            'strawberry': [{'label': 'sweet', 'score': 0.9}, {'label': 'fresh', 'score': 0.8}, {'label': 'fruity', 'score': 0.9}],
            'apple': [{'label': 'sweet', 'score': 0.7}, {'label': 'fresh', 'score': 0.8}, {'label': 'crisp', 'score': 0.6}],
            'banana': [{'label': 'sweet', 'score': 0.8}, {'label': 'creamy', 'score': 0.6}, {'label': 'fruity', 'score': 0.7}],
            'berry': [{'label': 'sweet', 'score': 0.8}, {'label': 'tart', 'score': 0.6}, {'label': 'fruity', 'score': 0.9}],
            'blueberry': [{'label': 'sweet', 'score': 0.8}, {'label': 'tart', 'score': 0.5}, {'label': 'fruity', 'score': 0.9}],
            'raspberry': [{'label': 'sweet', 'score': 0.7}, {'label': 'tart', 'score': 0.8}, {'label': 'fruity', 'score': 0.9}],
            'peach': [{'label': 'sweet', 'score': 0.9}, {'label': 'fruity', 'score': 0.8}, {'label': 'floral', 'score': 0.5}],
            'mango': [{'label': 'sweet', 'score': 0.9}, {'label': 'tropical', 'score': 0.9}, {'label': 'fruity', 'score': 0.8}],
            'pineapple': [{'label': 'sweet', 'score': 0.8}, {'label': 'tropical', 'score': 0.9}, {'label': 'tart', 'score': 0.6}],
            'grape': [{'label': 'sweet', 'score': 0.8}, {'label': 'fruity', 'score': 0.9}, {'label': 'wine-like', 'score': 0.5}],
            
            # Desserts and sweets
            'chocolate': [{'label': 'rich', 'score': 0.9}, {'label': 'sweet', 'score': 0.8}, {'label': 'indulgent', 'score': 0.7}],
            'vanilla': [{'label': 'sweet', 'score': 0.9}, {'label': 'creamy', 'score': 0.7}, {'label': 'floral', 'score': 0.6}],
            'caramel': [{'label': 'sweet', 'score': 0.9}, {'label': 'buttery', 'score': 0.8}, {'label': 'rich', 'score': 0.7}],
            'sugar': [{'label': 'sweet', 'score': 1.0}],
            'cake': [{'label': 'sweet', 'score': 0.8}, {'label': 'buttery', 'score': 0.6}, {'label': 'fluffy', 'score': 0.5}],
            
            # Citrus fruits
            'lemon': [{'label': 'citrusy', 'score': 0.9}, {'label': 'tart', 'score': 0.8}, {'label': 'bright', 'score': 0.7}],
            'lime': [{'label': 'citrusy', 'score': 0.9}, {'label': 'tart', 'score': 0.9}, {'label': 'zesty', 'score': 0.8}],
            'orange': [{'label': 'citrusy', 'score': 0.9}, {'label': 'sweet', 'score': 0.7}, {'label': 'bright', 'score': 0.6}],
            'grapefruit': [{'label': 'citrusy', 'score': 0.9}, {'label': 'bitter', 'score': 0.7}, {'label': 'tart', 'score': 0.8}],
            
            # Savory aromatics
            'garlic': [{'label': 'pungent', 'score': 0.9}, {'label': 'savory', 'score': 0.8}, {'label': 'sharp', 'score': 0.7}],
            'onion': [{'label': 'pungent', 'score': 0.7}, {'label': 'savory', 'score': 0.8}, {'label': 'sweet', 'score': 0.5}],
            'ginger': [{'label': 'spicy', 'score': 0.8}, {'label': 'warm', 'score': 0.8}, {'label': 'zesty', 'score': 0.7}],
            
            # Fresh herbs
            'basil': [{'label': 'herbal', 'score': 0.9}, {'label': 'fresh', 'score': 0.8}, {'label': 'aromatic', 'score': 0.7}],
            'mint': [{'label': 'fresh', 'score': 0.9}, {'label': 'cool', 'score': 0.9}, {'label': 'aromatic', 'score': 0.6}],
            'cilantro': [{'label': 'fresh', 'score': 0.9}, {'label': 'herbal', 'score': 0.8}, {'label': 'bright', 'score': 0.7}],
            'parsley': [{'label': 'fresh', 'score': 0.8}, {'label': 'herbal', 'score': 0.7}, {'label': 'clean', 'score': 0.6}],
            'rosemary': [{'label': 'herbal', 'score': 0.9}, {'label': 'piney', 'score': 0.8}, {'label': 'aromatic', 'score': 0.7}],
            'thyme': [{'label': 'herbal', 'score': 0.8}, {'label': 'aromatic', 'score': 0.7}, {'label': 'earthy', 'score': 0.4}],
            'sage': [{'label': 'herbal', 'score': 0.8}, {'label': 'woody', 'score': 0.7}, {'label': 'earthy', 'score': 0.4}],
            'oregano': [{'label': 'herbal', 'score': 0.8}, {'label': 'mediterranean', 'score': 0.7}, {'label': 'earthy', 'score': 0.4}],
            
            # Vegetables
            'tomato': [{'label': 'fresh', 'score': 0.8}, {'label': 'tomatoey', 'score': 0.9}, {'label': 'acidic', 'score': 0.6}],
            'bell pepper': [{'label': 'fresh', 'score': 0.7}, {'label': 'sweet', 'score': 0.6}, {'label': 'crisp', 'score': 0.5}],
            'mushroom': [{'label': 'umami', 'score': 0.9}, {'label': 'meaty', 'score': 0.7}, {'label': 'earthy', 'score': 0.5}],
            'carrot': [{'label': 'sweet', 'score': 0.7}, {'label': 'fresh', 'score': 0.7}, {'label': 'earthy', 'score': 0.3}],
            'cucumber': [{'label': 'fresh', 'score': 0.9}, {'label': 'cool', 'score': 0.8}, {'label': 'clean', 'score': 0.7}],
            'avocado': [{'label': 'creamy', 'score': 0.9}, {'label': 'buttery', 'score': 0.8}, {'label': 'rich', 'score': 0.7}],
            
            # Dairy and proteins
            'cheese': [{'label': 'savory', 'score': 0.8}, {'label': 'rich', 'score': 0.8}, {'label': 'creamy', 'score': 0.6}],
            'butter': [{'label': 'buttery', 'score': 1.0}, {'label': 'rich', 'score': 0.9}, {'label': 'creamy', 'score': 0.8}],
            'cream': [{'label': 'creamy', 'score': 1.0}, {'label': 'rich', 'score': 0.8}, {'label': 'luxurious', 'score': 0.7}],
            'parmesan': [{'label': 'nutty', 'score': 0.8}, {'label': 'sharp', 'score': 0.8}, {'label': 'umami', 'score': 0.7}],
            'salmon': [{'label': 'rich', 'score': 0.8}, {'label': 'oceanic', 'score': 0.9}, {'label': 'buttery', 'score': 0.6}],
            'chicken': [{'label': 'savory', 'score': 0.7}, {'label': 'mild', 'score': 0.8}, {'label': 'meaty', 'score': 0.6}],
            'beef': [{'label': 'savory', 'score': 0.8}, {'label': 'rich', 'score': 0.8}, {'label': 'meaty', 'score': 0.9}],
            'bacon': [{'label': 'smoky', 'score': 0.9}, {'label': 'salty', 'score': 0.8}, {'label': 'crispy', 'score': 0.7}],
            
            # Spices and seasonings
            'chili': [{'label': 'spicy', 'score': 0.9}, {'label': 'hot', 'score': 0.9}, {'label': 'fiery', 'score': 0.8}],
            'pepper': [{'label': 'spicy', 'score': 0.7}, {'label': 'pungent', 'score': 0.6}, {'label': 'sharp', 'score': 0.5}],
            'cinnamon': [{'label': 'warm', 'score': 0.9}, {'label': 'sweet', 'score': 0.8}, {'label': 'spicy', 'score': 0.6}],
            'cumin': [{'label': 'warm', 'score': 0.8}, {'label': 'nutty', 'score': 0.7}, {'label': 'earthy', 'score': 0.4}],
            'paprika': [{'label': 'smoky', 'score': 0.8}, {'label': 'sweet', 'score': 0.6}, {'label': 'earthy', 'score': 0.3}],
            'turmeric': [{'label': 'warm', 'score': 0.7}, {'label': 'bitter', 'score': 0.6}, {'label': 'earthy', 'score': 0.4}],
            
            # Other aromatics
            'wine': [{'label': 'fruity', 'score': 0.7}, {'label': 'complex', 'score': 0.8}, {'label': 'alcoholic', 'score': 0.6}],
            'coconut': [{'label': 'tropical', 'score': 0.9}, {'label': 'sweet', 'score': 0.7}, {'label': 'nutty', 'score': 0.6}],
            'honey': [{'label': 'sweet', 'score': 0.9}, {'label': 'floral', 'score': 0.7}, {'label': 'rich', 'score': 0.6}],
            'coffee': [{'label': 'bitter', 'score': 0.8}, {'label': 'roasted', 'score': 0.9}, {'label': 'rich', 'score': 0.7}],
            'tea': [{'label': 'floral', 'score': 0.6}, {'label': 'bitter', 'score': 0.5}, {'label': 'aromatic', 'score': 0.7}]
        }
        
        found_aromas = {}
        
        for keyword, keyword_aromas_list in keyword_aromas.items():
            if keyword in recipe_text:
                for aroma_info in keyword_aromas_list:
                    label = aroma_info['label']
                    score = aroma_info['score']
                    if label in found_aromas:
                        found_aromas[label] = max(found_aromas[label], score)
                    else:
                        found_aromas[label] = score
        
        # Convert to list format
        aromas = [{'label': label, 'score': score} for label, score in found_aromas.items()]
        aromas.sort(key=lambda x: x['score'], reverse=True)
        
        # Return top 8 or at least 'neutral' if nothing found
        if aromas:
            return aromas[:8]
        else:
            return [{'label': 'neutral', 'score': 0.5}]
    
    def get_available_aromas(self) -> List[str]:
        """Get list of all available aroma labels"""
        if self.labels:
            return self.labels
        else:
            # Return comprehensive aromas as fallback
            return [
                'sweet', 'savory', 'spicy', 'herbal', 'citrusy', 'fresh', 'rich', 
                'creamy', 'nutty', 'earthy', 'fruity', 'floral', 'smoky', 'bitter',
                'warm', 'cool', 'pungent', 'mild', 'tangy', 'buttery', 'neutral',
                'tart', 'zesty', 'bright', 'aromatic', 'crisp', 'tropical', 'meaty',
                'oceanic', 'sharp', 'hot', 'fiery', 'piney', 'tomatoey', 'umami',
                'mediterranean', 'woody', 'clean', 'luxurious', 'indulgent', 'salty'
            ]

# Global predictor instance
_predictor = None

def get_predictor() -> AromaPredictor:
    """Get the global predictor instance"""
    global _predictor
    if _predictor is None:
        _predictor = AromaPredictor()
    return _predictor

# Convenience functions for easy import
def predict_aroma(recipe_text: str, top_k: int = 8) -> List[Dict[str, float]]:
    """Convenience function to predict aromas"""
    predictor = get_predictor()
    return predictor.predict_aroma(recipe_text, top_k=top_k)

def is_model_ready() -> bool:
    """Check if the model is ready for predictions"""
    predictor = get_predictor()
    return predictor.is_model_available()

if __name__ == "__main__":
    # Test the predictor
    predictor = AromaPredictor()
    
    test_recipe = "chocolate vanilla cake with butter and sugar"
    predictions = predictor.predict_aroma(test_recipe)
    
    print(f"Recipe: {test_recipe}")
    print("Predicted aromas:")
    for pred in predictions:
        print(f"  - {pred['label']}: {pred['score']:.3f}")
