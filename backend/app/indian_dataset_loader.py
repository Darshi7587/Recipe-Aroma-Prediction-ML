"""
Indian Cuisines Dataset Loader with Real Ka            # Load the main recipes CSV directly
            import os
            csv_path = os.path.join(dataset_path, "cuisine_updated.csv")
            
            if os.path.exists(csv_path):tegration
Loads 5000 Indian cuisines dataset with images for aroma prediction
"""

import pandas as pd
import numpy as np
import kagglehub
from kagglehub import KaggleDatasetAdapter
import os
import json
from typing import Dict, List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_convert(value):
    """Convert numpy types to Python native types"""
    if hasattr(value, 'item'):
        return value.item()
    elif hasattr(value, 'tolist'):
        return value.tolist()
    else:
        return value

class IndianCuisineDatasetLoader:
    def __init__(self):
        self.df = None
        self.images_df = None
        self.dataset_loaded = False
        
    def load_real_dataset(self) -> bool:
        """Load real 5000 Indian cuisines dataset from Kaggle"""
        try:
            logger.info("🔄 Downloading REAL Indian Cuisines Datasets from Kaggle...")
            
            # DATASET 1: Recipes (5000 cuisines)
            print("📥 Loading Dataset 1: 5000 Indian Cuisines (Recipes)...")
            dataset_path = kagglehub.dataset_download("campusx/5000-indian-cuisines-datasetwith-images")
            print(f"📁 Dataset 1 downloaded to: {dataset_path}")
            
            # Skip Dataset 2 (images) for now
            print("📝 Skipping image dataset download (using recipe data only)")
            images_dataset_path = None
            
            # Look for all files in the downloaded directory
            import os
            all_files = os.listdir(dataset_path)
            print(f"📋 All files in dataset: {all_files}")
            
            # Look for CSV files specifically
            csv_files = [f for f in all_files if f.endswith('.csv')]
            print(f"� Found CSV files: {csv_files}")
            
            if csv_files:
                # Load the first CSV file found (cuisine_updated.csv)
                csv_path = os.path.join(dataset_path, csv_files[0])
                print(f"📖 Reading recipes CSV: {csv_path}")
                df = pd.read_csv(csv_path, on_bad_lines='skip', low_memory=False)
                print(f"✅ Successfully loaded {len(df)} recipes with {len(df.columns)} columns")
                print(f"📋 Column names: {list(df.columns)}")
                
                # Skip image dataset loading for now
                print("📝 Skipping image dataset (using recipe data only)")
                self.images_df = None
                self.images_dataset_path = None
                
                if len(df) > 0:
                    self.df = df
                    self._process_real_data()
                    logger.info(f"✅ Successfully loaded {len(self.df)} REAL Indian recipes with image mappings!")
                    self.dataset_loaded = True
                    return True
                else:
                    logger.warning("❌ CSV file is empty")
                    return False
            else:
                raise Exception(f"cuisine_updated.csv not found in {dataset_path}")
                
        except Exception as e:
            logger.error(f"❌ Error loading Kaggle dataset: {e}")
            return False
    
    def _process_real_data(self):
        """Process and clean the real dataset"""
        if self.df is None:
            return
            
        logger.info("🧹 Processing real dataset...")
        
        # Standardize column names
        column_mapping = {
            'RecipeName': 'name',
            'recipe_name': 'name', 
            'Name': 'name',
            'Ingredients': 'ingredients',
            'ingredients': 'ingredients',
            'TotalTimeInMins': 'prep_time',
            'PrepTimeInMins': 'prep_time',
            'Course': 'course',
            'course': 'course',
            'Diet': 'diet',
            'diet': 'diet',
            'Instructions': 'instructions',
            'TranslatedInstructions': 'instructions',
            'State': 'region',
            'Region': 'region',
            'region': 'region'
        }
        
        # Apply column mapping
        for old_name, new_name in column_mapping.items():
            if old_name in self.df.columns:
                self.df = self.df.rename(columns={old_name: new_name})
        
        # Ensure name column exists
        if 'name' not in self.df.columns and len(self.df.columns) > 0:
            self.df['name'] = self.df.iloc[:, 0]  # Use first column as name
        
        # Add missing columns with defaults
        if 'ingredients' not in self.df.columns:
            self.df['ingredients'] = 'Mixed Indian spices and ingredients'
        if 'diet' not in self.df.columns:
            self.df['diet'] = 'Unknown'
        if 'course' not in self.df.columns:
            self.df['course'] = 'Main Course'
        if 'region' not in self.df.columns:
            self.df['region'] = 'Indian'
        if 'prep_time' not in self.df.columns:
            self.df['prep_time'] = 30
            
        # Map real images from images dataset
        self.df['image_url'] = self.df['name'].apply(self._get_dish_image)
        
        # Remove duplicates
        initial_count = len(self.df)
        self.df = self.df.drop_duplicates(subset=['name'], keep='first')
        final_count = len(self.df)
        
        # Reset index
        self.df = self.df.reset_index(drop=True)
        
        logger.info(f"✅ Processed dataset: {final_count} unique recipes (removed {initial_count - final_count} duplicates)")
    
    def _get_dish_image(self, dish_name: str) -> str:
        """Get real image URL from images dataset or use curated dish-specific URLs"""
        # First try to find matching image from images dataset
        if self.images_df is not None and len(self.images_df) > 0:
            # Try exact match first
            dish_lower = dish_name.lower().replace(' recipe', '').replace(' dish', '').strip()
            
            # Check different possible column names for dish name
            name_columns = ['name', 'Name', 'dish_name', 'recipe_name', 'RecipeName', 'title', 'Title']
            image_columns = ['image_url', 'image', 'Image', 'img_url', 'image_link', 'image_src', 'Image_URL']
            
            for name_col in name_columns:
                if name_col in self.images_df.columns:
                    # Try exact match
                    matches = self.images_df[self.images_df[name_col].astype(str).str.lower().str.contains(dish_lower, na=False, case=False)]
                    
                    if len(matches) > 0:
                        # Found a match! Get the image URL
                        for img_col in image_columns:
                            if img_col in matches.columns:
                                img_url = matches.iloc[0][img_col]
                                if pd.notna(img_url) and str(img_url).strip().startswith('http'):
                                    print(f"✅ Found real image for {dish_name}: {img_url}")
                                    return str(img_url).strip()
                        break
        
        # Curated high-quality image URLs for popular Indian dishes
        dish_image_map = {
            'butter chicken': 'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=800',
            'palak paneer': 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=800',
            'chicken biryani': 'https://images.unsplash.com/photo-1563379091339-03246963d4d6?w=800',
            'masala dosa': 'https://images.unsplash.com/photo-1694159466031-99c7ef780ffb?w=800',
            'idli': 'https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=800',
            'samosa': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800',
            'tandoori chicken': 'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=800',
            'dal': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=800',
            'rogan josh': 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800',
            'naan': 'https://images.unsplash.com/photo-1617817437795-1c6db50b0c70?w=800',
            'paneer tikka': 'https://images.unsplash.com/photo-1567337710282-00832b415979?w=800',
            'chole bhature': 'https://images.unsplash.com/photo-1626132647523-66f5bf380027?w=800',
            'pav bhaji': 'https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=800',
            'aloo gobi': 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800',
            'fish curry': 'https://images.unsplash.com/photo-1565299585323-38174c3f8d95?w=800',
        }
        
        # Check if any key from the map matches the dish name
        dish_lower = dish_name.lower().replace(' recipe', '').replace(' dish', '').strip()
        for key, url in dish_image_map.items():
            if key in dish_lower or dish_lower in key:
                return url
        
        # Fallback: Use Pexels-style URLs with better search terms
        import urllib.parse
        import hashlib
        clean_name = dish_name.lower()
        clean_name = clean_name.replace(' recipe', '').replace(' dish', '').replace('|', '').strip()
        
        # Add more specific search terms based on dish type
        if 'rice' in clean_name or 'biryani' in clean_name:
            search_term = f"{clean_name}+indian+rice"
        elif 'curry' in clean_name or 'masala' in clean_name:
            search_term = f"{clean_name}+indian+curry"
        elif 'paneer' in clean_name:
            search_term = f"{clean_name}+indian+cheese"
        elif 'chicken' in clean_name or 'mutton' in clean_name or 'fish' in clean_name:
            search_term = f"{clean_name}+indian+food"
        else:
            search_term = f"{clean_name}+indian+dish"
        
        encoded_name = urllib.parse.quote(search_term)
        
        # Use a hash to get different images for different dishes
        hash_val = int(hashlib.md5(dish_name.encode()).hexdigest(), 16) % 1000
        return f"https://source.unsplash.com/800x600/?{encoded_name}&sig={hash_val}"
    
    def load_data(self, force_download: bool = False) -> bool:
        """Load dataset with priority on real Kaggle data"""
        try:
            # Try to load real dataset first
            if self.load_real_dataset():
                return True
            
            # Fallback to comprehensive sample dataset
            logger.info("🔄 Real dataset unavailable, creating comprehensive sample...")
            return self._create_sample_dataset()
            
        except Exception as e:
            logger.error(f"❌ Error in load_data: {e}")
            return self._create_sample_dataset()
    
    def search_dishes(self, query: str, limit: int = 10) -> List[Dict]:
        """Search for dishes by name or ingredients"""
        if self.df is None:
            return []
        
        try:
            query_lower = query.lower()
            
            # Search in dish names
            name_matches = self.df[self.df['name'].astype(str).str.lower().str.contains(query_lower, na=False)]
            
            # Search in ingredients if available
            if 'ingredients' in self.df.columns:
                ingredient_matches = self.df[self.df['ingredients'].astype(str).str.lower().str.contains(query_lower, na=False)]
                # Combine results
                all_matches = pd.concat([name_matches, ingredient_matches]).drop_duplicates()
            else:
                all_matches = name_matches
            
            # Convert to list of dictionaries
            results = []
            for _, row in all_matches.head(limit).iterrows():
                dish_data = {
                    'name': safe_convert(row.get('name', 'Unknown')),
                    'ingredients': safe_convert(row.get('ingredients', 'Mixed Indian spices')),
                    'diet': safe_convert(row.get('diet', 'Unknown')),
                    'course': safe_convert(row.get('course', 'Main Course')),
                    'prep_time': safe_convert(row.get('prep_time', 30)),
                    'region': safe_convert(row.get('region', 'Indian')),
                    'image_url': safe_convert(row.get('image_url', ''))
                }
                results.append(dish_data)
            
            logger.info(f"🔍 Search '{query}' returned {len(results)} results")
            return results
            
        except Exception as e:
            logger.error(f"❌ Error in search_dishes: {e}")
            return []
    
    def get_dish_info(self, dish_name: str) -> Optional[Dict]:
        """Get detailed information about a specific dish"""
        if self.df is None:
            return None
        
        try:
            # Try exact match first
            exact_match = self.df[self.df['name'].astype(str).str.lower() == dish_name.lower()]
            if len(exact_match) > 0:
                row = exact_match.iloc[0]
            else:
                # Try partial match
                partial_match = self.df[self.df['name'].astype(str).str.lower().str.contains(dish_name.lower(), na=False)]
                if len(partial_match) > 0:
                    row = partial_match.iloc[0]
                else:
                    return None
            
            return {
                'name': safe_convert(row.get('name', 'Unknown')),
                'ingredients': safe_convert(row.get('ingredients', 'Mixed Indian spices')),
                'diet': safe_convert(row.get('diet', 'Unknown')),
                'course': safe_convert(row.get('course', 'Main Course')),
                'prep_time': safe_convert(row.get('prep_time', 30)),
                'region': safe_convert(row.get('region', 'Indian')),
                'image_url': safe_convert(row.get('image_url', ''))
            }
            
        except Exception as e:
            logger.error(f"❌ Error in get_dish_info: {e}")
            return None
    
    def _create_sample_dataset(self) -> bool:
        """Create comprehensive sample dataset as fallback"""
        try:
            logger.info("🔧 Creating comprehensive sample dataset...")
            
            sample_data = [
                {
                    'name': 'Butter Chicken',
                    'ingredients': 'chicken, tomato, cream, butter, garam masala, onion, garlic, ginger, fenugreek leaves',
                    'diet': 'Non Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 45,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?butter%20chicken,indian,food'
                },
                {
                    'name': 'Chicken Biryani',
                    'ingredients': 'chicken, basmati rice, saffron, cardamom, cinnamon, bay leaves, onion, yogurt, mint',
                    'diet': 'Non Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 90,
                    'region': 'South Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?chicken%20biryani,indian,rice'
                },
                {
                    'name': 'Palak Paneer',
                    'ingredients': 'paneer, spinach, tomato, onion, garlic, ginger, cumin, coriander, cream',
                    'diet': 'Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 30,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?palak%20paneer,indian,spinach'
                },
                {
                    'name': 'Masala Dosa',
                    'ingredients': 'rice, urad dal, potato, onion, green chili, curry leaves, mustard seeds, turmeric',
                    'diet': 'Vegetarian',
                    'course': 'Breakfast',
                    'prep_time': 480,
                    'region': 'South Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?masala%20dosa,south%20indian,crepe'
                },
                {
                    'name': 'Tandoori Chicken',
                    'ingredients': 'chicken, yogurt, lemon juice, garam masala, red chili powder, garlic, ginger',
                    'diet': 'Non Vegetarian',
                    'course': 'Starter',
                    'prep_time': 120,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?tandoori%20chicken,indian,grilled'
                },
                {
                    'name': 'Fish Curry',
                    'ingredients': 'fish, coconut milk, curry leaves, green chili, ginger, turmeric, coriander, tamarind',
                    'diet': 'Non Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 25,
                    'region': 'South Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?fish%20curry,indian,coconut'
                },
                {
                    'name': 'Samosa',
                    'ingredients': 'flour, potato, peas, onion, cumin, coriander, green chili, ginger, oil',
                    'diet': 'Vegetarian',
                    'course': 'Snack',
                    'prep_time': 60,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?samosa,indian,fried'
                },
                {
                    'name': 'Idli Sambar',
                    'ingredients': 'rice, urad dal, toor dal, drumstick, tomato, tamarind, curry leaves, fenugreek',
                    'diet': 'Vegetarian',
                    'course': 'Breakfast',
                    'prep_time': 480,
                    'region': 'South Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?idli%20sambar,south%20indian,steamed'
                },
                {
                    'name': 'Dal Tadka',
                    'ingredients': 'yellow lentils, onion, tomato, garlic, ginger, cumin, turmeric, coriander, ghee',
                    'diet': 'Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 30,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?dal%20tadka,indian,lentils'
                },
                {
                    'name': 'Rogan Josh',
                    'ingredients': 'mutton, yogurt, onion, garlic, ginger, red chili, cinnamon, cardamom, cloves',
                    'diet': 'Non Vegetarian',
                    'course': 'Main Course',
                    'prep_time': 120,
                    'region': 'North Indian',
                    'image_url': 'https://source.unsplash.com/800x600/?rogan%20josh,kashmiri,mutton'
                }
            ]
            
            self.df = pd.DataFrame(sample_data)
            logger.info(f"✅ Sample dataset created: {len(self.df)} authentic recipes")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error creating sample dataset: {e}")
            return False
    
    def get_dataset_info(self) -> Dict:
        """Get information about the loaded dataset"""
        if self.df is None:
            return {'loaded': False, 'count': 0, 'source': 'None'}
        
        return {
            'loaded': True,
            'count': len(self.df),
            'source': 'Kaggle Real Data' if self.dataset_loaded else 'Sample Data',
            'columns': list(self.df.columns)
        }

# Global instance
indian_loader = None

def get_indian_loader():
    """Get or create the global Indian dataset loader"""
    global indian_loader
    if indian_loader is None:
        indian_loader = IndianCuisineDatasetLoader()
        if not indian_loader.load_data():
            logger.warning("⚠️ Failed to load Indian dataset")
            return None
    return indian_loader

def initialize_indian_dataset():
    """Initialize the Indian dataset loader"""
    try:
        loader = get_indian_loader()
        if loader and loader.df is not None:
            info = loader.get_dataset_info()
            logger.info(f"✅ Indian Dataset initialized: {info['count']} recipes from {info['source']}")
            return True
        else:
            logger.error("❌ Failed to initialize Indian dataset")
            return False
    except Exception as e:
        logger.error(f"❌ Error initializing Indian dataset: {e}")
        return False
