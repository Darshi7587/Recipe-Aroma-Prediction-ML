"""
Enhanced ML Model for Indian Cuisine Aroma Prediction
Trains on 5000 Indian cuisines dataset for accurate aroma prediction
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multioutput import MultiOutputClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import json
from typing import List, Dict, Tuple
import re
from indian_dataset_loader import IndianCuisineDatasetLoader

class IndianCuisineAromaPredictor:
    """Enhanced ML model for predicting aromas from Indian cuisine data"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 3),
            stop_words='english',
            lowercase=True
        )
        self.model = None
        self.aroma_classes = []
        self.dataset_loader = IndianCuisineDatasetLoader()
        self.training_data = None
        
    def prepare_training_data(self):
        """Prepare training data from Indian cuisine dataset"""
        print("🍛 Preparing Indian cuisine training data...")
        
        # Load and process the dataset
        self.dataset_loader.load_dataset()
        self.dataset_loader.create_aroma_mappings()
        self.training_data = self.dataset_loader.process_for_ml()
        
        # Extract unique aroma classes
        all_aromas = set()
        for item in self.training_data:
            all_aromas.update(item['aromas'])
        
        self.aroma_classes = sorted(list(all_aromas))
        print(f"✅ Found {len(self.aroma_classes)} unique aroma classes!")
        print(f"🌶️ Aroma classes: {self.aroma_classes[:10]}...")  # Show first 10
        
        return self.training_data
    
    def create_feature_matrix(self):
        """Create feature matrix for training"""
        print("🔧 Creating feature matrix...")
        
        if not self.training_data:
            self.prepare_training_data()
        
        # Prepare text data
        texts = []
        labels = []
        
        for item in self.training_data:
            # Combine dish name, ingredients, and other features
            text_features = f"{item['dish_name']} {item['ingredients']} {item['region']} {item['course']}"
            texts.append(text_features)
            
            # Create binary label vector for multi-label classification
            label_vector = [1 if aroma in item['aromas'] else 0 for aroma in self.aroma_classes]
            labels.append(label_vector)
        
        # Vectorize text features
        X = self.vectorizer.fit_transform(texts)
        y = np.array(labels)
        
        print(f"✅ Created feature matrix: {X.shape}, Labels: {y.shape}")
        return X, y
    
    def train_model(self):
        """Train the enhanced Random Forest model"""
        print("🚀 Training enhanced Indian cuisine aroma model...")
        
        # Prepare data
        X, y = self.create_feature_matrix()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Create and train multi-output Random Forest
        rf_classifier = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        
        self.model = MultiOutputClassifier(rf_classifier)
        self.model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test)
        
        # Calculate accuracy for each aroma class
        accuracies = []
        for i, aroma in enumerate(self.aroma_classes):
            if y_test[:, i].sum() > 0:  # Only if this aroma appears in test set
                accuracy = accuracy_score(y_test[:, i], y_pred[:, i])
                accuracies.append(accuracy)
                if i < 10:  # Print first 10 accuracies
                    print(f"  {aroma}: {accuracy:.3f}")
        
        overall_accuracy = np.mean(accuracies)
        print(f"\n🎯 Overall Model Accuracy: {overall_accuracy:.3f}")
        
        # Save model and components
        self.save_model()
        
        return overall_accuracy
    
    def predict_aromas(self, dish_name: str, ingredients: str = "", 
                      region: str = "", course: str = "") -> Dict:
        """Predict aromas for a given dish"""
        if not self.model:
            self.load_model()
        
        # Prepare input text
        input_text = f"{dish_name} {ingredients} {region} {course}"
        
        # Vectorize input
        X_input = self.vectorizer.transform([input_text])
        
        # Predict probabilities
        probabilities = self.model.predict_proba(X_input)
        
        # Extract predictions with confidence scores
        predictions = []
        
        for i, aroma in enumerate(self.aroma_classes):
            try:
                # Get probability for positive class (class 1)
                if len(probabilities[i][0]) > 1:
                    confidence = probabilities[i][0][1]
                else:
                    confidence = probabilities[i][0][0]
                
                if confidence > 0.3:  # Threshold for inclusion
                    predictions.append({
                        'aroma': aroma,
                        'confidence': float(confidence),
                        'intensity': self._get_intensity_level(confidence),
                        'category': self._categorize_aroma(aroma)
                    })
            except (IndexError, TypeError):
                continue
        
        # Sort by confidence and return top predictions
        predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Get dish information if available
        dish_info = self.dataset_loader.get_dish_info(dish_name)
        
        return {
            'dish_name': dish_name,
            'predicted_aromas': predictions[:12],  # Top 12 aromas
            'dish_info': dish_info,
            'prediction_method': 'Enhanced Indian Cuisine ML',
            'model_confidence': np.mean([p['confidence'] for p in predictions[:5]]) if predictions else 0.0
        }
    
    def _get_intensity_level(self, confidence: float) -> str:
        """Get intensity level based on confidence score"""
        if confidence >= 0.8:
            return 'Very Strong'
        elif confidence >= 0.6:
            return 'Strong'
        elif confidence >= 0.4:
            return 'Medium'
        else:
            return 'Mild'
    
    def _categorize_aroma(self, aroma: str) -> str:
        """Categorize aroma into broader categories"""
        spice_aromas = ['spicy', 'aromatic', 'pungent', 'warming']
        cooking_aromas = ['smoky', 'fried', 'steamed', 'fermented']
        ingredient_aromas = ['creamy', 'nutty', 'herbal', 'tangy']
        regional_aromas = ['coastal', 'earthy', 'rich', 'fresh']
        sweet_aromas = ['sweet', 'floral', 'festive']
        
        if aroma in spice_aromas:
            return 'Spice'
        elif aroma in cooking_aromas:
            return 'Cooking Method'
        elif aroma in ingredient_aromas:
            return 'Ingredient'
        elif aroma in regional_aromas:
            return 'Regional'
        elif aroma in sweet_aromas:
            return 'Sweet'
        else:
            return 'General'
    
    def search_similar_dishes(self, query: str, limit: int = 8) -> List[Dict]:
        """Search for similar dishes in the dataset"""
        return self.dataset_loader.search_dishes(query, limit)
    
    def get_dish_suggestions(self, aromas: List[str]) -> List[Dict]:
        """Get dish suggestions based on desired aromas"""
        if not self.training_data:
            self.prepare_training_data()
        
        suggestions = []
        
        for item in self.training_data:
            # Calculate aroma match score
            common_aromas = set(aromas) & set(item['aromas'])
            match_score = len(common_aromas) / len(set(aromas) | set(item['aromas']))
            
            if match_score > 0.3:  # At least 30% match
                dish_info = self.dataset_loader.get_dish_info(item['dish_name'])
                if dish_info:
                    suggestions.append({
                        **dish_info,
                        'match_score': match_score,
                        'matching_aromas': list(common_aromas)
                    })
        
        # Sort by match score and return top suggestions
        suggestions.sort(key=lambda x: x['match_score'], reverse=True)
        return suggestions[:8]
    
    def save_model(self):
        """Save the trained model and components"""
        print("💾 Saving enhanced Indian cuisine model...")
        
        # Save model
        joblib.dump(self.model, 'indian_cuisine_aroma_model.pkl')
        
        # Save vectorizer
        joblib.dump(self.vectorizer, 'indian_cuisine_vectorizer.pkl')
        
        # Save aroma classes
        with open('indian_cuisine_aroma_classes.json', 'w') as f:
            json.dump(self.aroma_classes, f)
        
        # Save training metadata
        metadata = {
            'model_type': 'Enhanced Indian Cuisine Random Forest',
            'num_aromas': len(self.aroma_classes),
            'num_training_samples': len(self.training_data) if self.training_data else 0,
            'aroma_classes': self.aroma_classes
        }
        
        with open('indian_cuisine_model_metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print("✅ Model saved successfully!")
    
    def load_model(self):
        """Load the trained model and components"""
        print("📥 Loading enhanced Indian cuisine model...")
        
        try:
            # Load model
            self.model = joblib.load('indian_cuisine_aroma_model.pkl')
            
            # Load vectorizer
            self.vectorizer = joblib.load('indian_cuisine_vectorizer.pkl')
            
            # Load aroma classes
            with open('indian_cuisine_aroma_classes.json', 'r') as f:
                self.aroma_classes = json.load(f)
            
            print("✅ Model loaded successfully!")
            return True
            
        except FileNotFoundError:
            print("⚠️ Model files not found. Training new model...")
            self.train_model()
            return True
    
    def get_model_info(self) -> Dict:
        """Get information about the current model"""
        if not self.model:
            self.load_model()
        
        return {
            'model_type': 'Enhanced Indian Cuisine Random Forest',
            'num_aroma_classes': len(self.aroma_classes),
            'num_training_samples': len(self.training_data) if self.training_data else 0,
            'aroma_categories': list(set([self._categorize_aroma(aroma) for aroma in self.aroma_classes])),
            'sample_aromas': self.aroma_classes[:10]
        }

def train_enhanced_model():
    """Train the enhanced Indian cuisine model"""
    print("🚀 Starting Enhanced Indian Cuisine Model Training...")
    
    predictor = IndianCuisineAromaPredictor()
    accuracy = predictor.train_model()
    
    print(f"\n🎉 Training completed! Model accuracy: {accuracy:.3f}")
    
    # Test prediction
    test_result = predictor.predict_aromas(
        dish_name="Butter Chicken",
        ingredients="chicken, butter, tomato, cream, spices",
        region="North Indian",
        course="Main Course"
    )
    
    print(f"\n🧪 Test Prediction for Butter Chicken:")
    for aroma in test_result['predicted_aromas'][:5]:
        print(f"  🌶️ {aroma['aroma']}: {aroma['confidence']:.3f} ({aroma['category']})")
    
    return predictor

if __name__ == "__main__":
    # Train the model
    predictor = train_enhanced_model()
    
    # Test with various dishes
    test_dishes = [
        ("Biryani", "rice, chicken, spices, saffron"),
        ("Masala Dosa", "rice, lentils, vegetables"),
        ("Gulab Jamun", "milk solids, sugar, rose water")
    ]
    
    print("\n🍛 Testing predictions for various Indian dishes:")
    for dish, ingredients in test_dishes:
        result = predictor.predict_aromas(dish, ingredients)
        top_aromas = [a['aroma'] for a in result['predicted_aromas'][:3]]
        print(f"  {dish}: {', '.join(top_aromas)}")
