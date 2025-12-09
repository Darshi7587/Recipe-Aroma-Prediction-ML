import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, multilabel_confusion_matrix
import joblib
import json
import re
from typing import List, Dict, Tuple
import nltk
from textblob import TextBlob

class RecipeAromaPredictor:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.95
        )
        self.mlb = MultiLabelBinarizer()
        base_classifier = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )
        self.model = MultiOutputClassifier(base_classifier)
        self.aroma_labels = []
        self.is_trained = False
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text"""
        if pd.isna(text) or not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and numbers, keep letters and spaces
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def extract_features(self, texts: List[str]) -> np.ndarray:
        """Extract TF-IDF features from texts"""
        processed_texts = [self.preprocess_text(text) for text in texts]
        return self.vectorizer.transform(processed_texts)
    
    def prepare_data(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare training data from DataFrame"""
        print("Preparing training data...")
        
        # Extract features from combined text
        texts = df['combined_text'].tolist()
        processed_texts = [self.preprocess_text(text) for text in texts]
        
        # Fit and transform the vectorizer
        X = self.vectorizer.fit_transform(processed_texts)
        print(f"Feature matrix shape: {X.shape}")
        
        # Prepare multi-label targets
        aromas_list = df['aromas'].tolist()
        Y = self.mlb.fit_transform(aromas_list)
        self.aroma_labels = self.mlb.classes_.tolist()
        
        print(f"Number of unique aroma labels: {len(self.aroma_labels)}")
        print(f"Aroma labels: {self.aroma_labels}")
        
        return X.toarray(), Y
    
    def train(self, df: pd.DataFrame, test_size: float = 0.2):
        """Train the Random Forest model"""
        print("Training Random Forest model...")
        
        # Prepare data
        X, Y = self.prepare_data(df)
        
        # Split data
        # Remove stratification for multi-label data to avoid class imbalance issues
        X_train, X_test, Y_train, Y_test = train_test_split(
            X, Y, test_size=test_size, random_state=42
        )
        
        print(f"Training set size: {X_train.shape[0]}")
        print(f"Test set size: {X_test.shape[0]}")
        
        # Train the model
        self.model.fit(X_train, Y_train)
        self.is_trained = True
        
        # Evaluate on test set
        print("Evaluating model...")
        Y_pred = self.model.predict(X_test)
        
        # Calculate accuracy metrics
        exact_match_accuracy = (Y_test == Y_pred).all(axis=1).mean()
        hamming_accuracy = 1 - (Y_test != Y_pred).mean()
        
        print(f"Exact match accuracy: {exact_match_accuracy:.4f}")
        print(f"Hamming accuracy: {hamming_accuracy:.4f}")
        
        # Show feature importance (if available)
        try:
            if hasattr(self.model, 'feature_importances_'):
                feature_names = self.vectorizer.get_feature_names_out()
                feature_importance = self.model.feature_importances_
                top_features_idx = np.argsort(feature_importance)[-20:]
                
                print("\nTop 20 most important features:")
                for idx in reversed(top_features_idx):
                    print(f"{feature_names[idx]}: {feature_importance[idx]:.4f}")
            else:
                print("\nFeature importance not available for MultiOutputClassifier")
        except Exception as e:
            print(f"\nCould not display feature importance: {str(e)}")
        
        return {
            'exact_match_accuracy': exact_match_accuracy,
            'hamming_accuracy': hamming_accuracy,
            'n_features': X.shape[1],
            'n_labels': len(self.aroma_labels)
        }
    
    def predict(self, text: str, threshold: float = 0.5, top_k: int = 8) -> List[Dict[str, float]]:
        """Predict aromas for a given recipe text"""
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        # Preprocess and extract features
        processed_text = self.preprocess_text(text)
        X = self.vectorizer.transform([processed_text])
        
        # Get binary predictions from MultiOutputClassifier
        predictions = self.model.predict(X.toarray())[0]
        
        # Try to get probabilities
        try:
            # Get probabilities for each output
            probas = []
            for estimator in self.model.estimators_:
                proba = estimator.predict_proba(X.toarray())[0]
                # Get probability of positive class (index 1)
                if len(proba) > 1:
                    probas.append(proba[1])
                else:
                    probas.append(0.5)  # Fallback
            
            # Create results with scores
            results = []
            for i, (prediction, prob) in enumerate(zip(predictions, probas)):
                if prediction > 0 or prob >= threshold:
                    results.append({
                        'label': self.aroma_labels[i],
                        'score': float(prob)
                    })
            
        except Exception as e:
            # Fallback to binary predictions with artificial scores
            results = []
            for i, prediction in enumerate(predictions):
                if prediction > 0:
                    # Use a score based on the prediction confidence
                    score = 0.7 if prediction == 1 else 0.5
                    results.append({
                        'label': self.aroma_labels[i],
                        'score': score
                    })
        
        # Sort by score and return top k
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:top_k] if results else [{'label': 'neutral', 'score': 0.5}]
    
    def save_model(self, model_path: str = 'rf_aroma_model.pkl', labels_path: str = 'aroma_labels.json'):
        """Save the trained model and labels"""
        if not self.is_trained:
            raise ValueError("Model must be trained before saving")
        
        # Save the model components
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'mlb': self.mlb,
            'aroma_labels': self.aroma_labels
        }
        
        joblib.dump(model_data, model_path)
        
        # Save labels separately for easy access
        with open(labels_path, 'w') as f:
            json.dump(self.aroma_labels, f, indent=2)
        
        print(f"Model saved to {model_path}")
        print(f"Labels saved to {labels_path}")
    
    def load_model(self, model_path: str = 'rf_aroma_model.pkl'):
        """Load a pre-trained model"""
        try:
            model_data = joblib.load(model_path)
            
            self.model = model_data['model']
            self.vectorizer = model_data['vectorizer']
            self.mlb = model_data['mlb']
            self.aroma_labels = model_data['aroma_labels']
            self.is_trained = True
            
            print(f"Model loaded from {model_path}")
            print(f"Model supports {len(self.aroma_labels)} aroma labels")
            
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            self.is_trained = False

def train_model_from_data(data_path: str = 'data/processed_recipes.csv'):
    """Train and save the Random Forest model"""
    print("Loading processed recipe data...")
    
    # Load the processed data
    df = pd.read_csv(data_path)
    
    # Convert aromas back to list format
    df['aromas'] = df['aromas'].apply(lambda x: x.split('|') if pd.notna(x) else ['neutral'])
    
    print(f"Loaded {len(df)} recipes")
    
    # Initialize and train the predictor
    predictor = RecipeAromaPredictor()
    
    # Train the model
    training_results = predictor.train(df)
    
    # Save the trained model
    predictor.save_model()
    
    print("Training completed successfully!")
    return predictor, training_results

if __name__ == "__main__":
    # Train the model
    predictor, results = train_model_from_data()
    
    # Test with some sample predictions
    print("\nTesting predictions:")
    
    test_recipes = [
        "vanilla chocolate cake with butter and sugar",
        "spicy tomato curry with chili and garlic",
        "fresh lemon herb salad with basil",
        "garlic butter shrimp with olive oil"
    ]
    
    for recipe in test_recipes:
        predictions = predictor.predict(recipe)
        print(f"\nRecipe: {recipe}")
        print(f"Predicted aromas: {[p['label'] for p in predictions[:5]]}")
