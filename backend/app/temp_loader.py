import kagglehub
import pandas as pd
import re
import os
from typing import Dict, List
import nltk
from textblob import TextBlob

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

def load_kaggle_dataset():
    """Load the recipe dataset from Kaggle"""
    print("Loading recipe dataset from Kaggle...")
    
    try:
        # Download the dataset
        path = kagglehub.dataset_download("mujtabamatin/recipe-dataset-ingredients-and-cooking-insights")
        print(f"Dataset downloaded to: {path}")
        
        # Try to find the CSV file
        import glob
        csv_files = glob.glob(os.path.join(path, "*.csv"))
        
        if not csv_files:
            raise FileNotFoundError("No CSV files found in downloaded dataset")
        
        # Load the first CSV file found
        csv_file = csv_files[0]
        print(f"Loading CSV file: {csv_file}")
        
        df = pd.read_csv(csv_file)
        
        print(f"Dataset loaded with {len(df)} recipes")
        print("Dataset columns:", df.columns.tolist())
        print("First 5 records:")
        print(df.head())
        
        return df
        
    except Exception as e:
        print(f"Error loading Kaggle dataset: {str(e)}")
        print("Falling back to creating synthetic dataset...")
        return create_synthetic_dataset()

def create_synthetic_dataset():
    """Create a synthetic dataset with diverse aroma profiles when Kaggle data is not available"""
    print("Creating synthetic recipe dataset with diverse aroma profiles...")
    
    # Comprehensive synthetic recipe data with distinctive aroma profiles
    recipes_data = [
        # SPICY profiles
        {
            'title': 'Thai Green Curry',
            'ingredients': 'green curry paste, coconut milk, chicken, thai basil, fish sauce, palm sugar, green chilies, eggplant, kaffir lime leaves',
            'instructions': 'Heat coconut milk, add curry paste, cook chicken, add vegetables and seasonings, simmer until tender.',
        },
        {
            'title': 'Indian Chicken Curry',
            'ingredients': 'chicken, onions, garlic, ginger, tomatoes, curry powder, turmeric, cumin, coriander, garam masala, chili powder, yogurt',
            'instructions': 'Sauté spices, add chicken and vegetables, simmer with yogurt and tomatoes until cooked through.',
        },
        {
            'title': 'Mexican Chili Con Carne',
            'ingredients': 'ground beef, onions, garlic, red chilies, cumin, paprika, oregano, tomatoes, kidney beans, dark chocolate',
            'instructions': 'Brown beef, add onions and spices, simmer with tomatoes and beans, finish with chocolate.',
        },
        
        # HERBAL profiles
        {
            'title': 'Mediterranean Herb Chicken',
            'ingredients': 'chicken breast, rosemary, thyme, oregano, basil, garlic, lemon, olive oil, white wine',
            'instructions': 'Marinate chicken with herbs and lemon, sear and finish with white wine.',
        },
        {
            'title': 'Fresh Pesto Pasta',
            'ingredients': 'fresh basil, pine nuts, parmesan cheese, garlic, olive oil, pasta, salt, black pepper',
            'instructions': 'Blend basil, nuts, cheese, and garlic with olive oil. Toss with cooked pasta.',
        },
        
        # CITRUSY profiles
        {
            'title': 'Lemon Herb Salmon',
            'ingredients': 'salmon fillets, lemon juice, lemon zest, dill, parsley, capers, olive oil, white wine',
            'instructions': 'Season salmon with herbs and lemon, pan-sear and finish with wine and capers.',
        },
        {
            'title': 'Lime Cilantro Rice',
            'ingredients': 'basmati rice, lime juice, lime zest, fresh cilantro, garlic, olive oil, salt',
            'instructions': 'Cook rice, fluff with lime juice, zest, and chopped cilantro.',
        },
        
        # RICH/CREAMY profiles
        {
            'title': 'Creamy Mushroom Risotto',
            'ingredients': 'arborio rice, shiitake mushrooms, onions, white wine, chicken broth, parmesan cheese, butter, heavy cream',
            'instructions': 'Sauté mushrooms and onions, add rice, slowly add warm broth, finish with cheese and cream.',
        },
        {
            'title': 'Beef Stroganoff',
            'ingredients': 'beef strips, mushrooms, onions, sour cream, beef broth, flour, butter, egg noodles',
            'instructions': 'Brown beef, sauté vegetables, make sauce with broth and sour cream, serve over noodles.',
        },
        
        # SMOKY profiles
        {
            'title': 'BBQ Pulled Pork',
            'ingredients': 'pork shoulder, paprika, brown sugar, garlic powder, onion powder, chili powder, liquid smoke, apple cider vinegar',
            'instructions': 'Rub pork with spices, slow cook until tender, shred and mix with BBQ sauce.',
        },
        {
            'title': 'Grilled Vegetables',
            'ingredients': 'bell peppers, zucchini, eggplant, red onions, olive oil, balsamic vinegar, garlic, herbs',
            'instructions': 'Slice vegetables, marinate in oil and vinegar, grill until charred and tender.',
        },
        
        # SWEET profiles  
        {
            'title': 'Vanilla Bean Crème Brûlée',
            'ingredients': 'heavy cream, vanilla beans, egg yolks, sugar, brown sugar for caramelizing',
            'instructions': 'Heat cream with vanilla, whisk with egg yolks and sugar, bake in water bath, caramelize top.',
        },
        {
            'title': 'Dark Chocolate Lava Cake',
            'ingredients': 'dark chocolate, butter, eggs, sugar, flour, vanilla extract, cocoa powder',
            'instructions': 'Melt chocolate and butter, whisk with eggs and sugar, fold in flour, bake until edges are set.',
        },
        
        # UMAMI profiles
        {
            'title': 'Miso Glazed Salmon',
            'ingredients': 'salmon, white miso paste, mirin, sake, soy sauce, sugar, ginger, sesame oil',
            'instructions': 'Mix miso glaze ingredients, marinate salmon, broil until caramelized.',
        },
        {
            'title': 'Mushroom Soy Stir Fry',
            'ingredients': 'shiitake mushrooms, soy sauce, garlic, ginger, sesame oil, rice wine, green onions',
            'instructions': 'Sauté mushrooms until golden, add aromatics and sauce, finish with green onions.',
        },
        
        # FRESH profiles
        {
            'title': 'Greek Village Salad',
            'ingredients': 'tomatoes, cucumbers, red onions, feta cheese, olives, oregano, olive oil, lemon juice',
            'instructions': 'Chop vegetables, toss with olive oil and lemon, top with feta and oregano.',
        },
        {
            'title': 'Fresh Spring Rolls',
            'ingredients': 'rice paper, lettuce, mint, cilantro, basil, carrots, cucumber, rice noodles, peanut dipping sauce',
            'instructions': 'Soften rice paper, fill with fresh herbs and vegetables, roll tightly, serve with sauce.',
        },
        
        # NUTTY profiles
        {
            'title': 'Almond Crusted Chicken',
            'ingredients': 'chicken breast, sliced almonds, breadcrumbs, parmesan, eggs, flour, olive oil',
            'instructions': 'Coat chicken in flour, egg, then almond-breadcrumb mixture, bake until golden.',
        },
        {
            'title': 'Walnut Pesto Pasta',
            'ingredients': 'walnuts, basil, parmesan, garlic, olive oil, pasta, black pepper',
            'instructions': 'Blend walnuts, basil, cheese with olive oil, toss with hot pasta.',
        },
        
        # ADDITIONAL DIVERSE PROFILES
        {
            'title': 'Korean Kimchi Fried Rice',
            'ingredients': 'kimchi, rice, pork belly, soy sauce, sesame oil, garlic, ginger, green onions, fried egg',
            'instructions': 'Stir-fry kimchi and pork, add rice and seasonings, top with fried egg.',
        },
        {
            'title': 'French Onion Soup',
            'ingredients': 'yellow onions, butter, beef broth, white wine, thyme, bay leaves, gruyere cheese, baguette',
            'instructions': 'Caramelize onions slowly, add broth and wine, simmer, top with cheese and bread.',
        },
        {
            'title': 'Moroccan Tagine',
            'ingredients': 'lamb, dried apricots, almonds, cinnamon, ginger, saffron, onions, carrots, couscous',
            'instructions': 'Brown lamb, add spices and vegetables, slow cook with dried fruits.',
        }
    ]
    
    df = pd.DataFrame(recipes_data)
    print(f"Created synthetic dataset with {len(df)} diverse recipes")
    return df

def create_aroma_mappings():
    """Create comprehensive mappings from ingredients to specific aromas"""
    ingredient_aroma_map = {
        # Spices and herbs - PRIMARY aromas first
        'garlic': ['pungent', 'savory', 'sharp'],
        'onion': ['pungent', 'sweet', 'savory'],
        'green onion': ['mild', 'fresh', 'grassy'],
        'scallion': ['mild', 'fresh', 'grassy'],
        'ginger': ['spicy', 'warm', 'zesty'],
        'basil': ['herbal', 'aromatic', 'fresh'],
        'oregano': ['herbal', 'earthy', 'mediterranean'],
        'thyme': ['herbal', 'woody', 'floral'],
        'rosemary': ['piney', 'herbal', 'aromatic'],
        'sage': ['earthy', 'herbal', 'woody'],
        'cilantro': ['fresh', 'herbal', 'bright'],
        'coriander': ['citrusy', 'nutty', 'warm'],
        'parsley': ['fresh', 'grassy', 'clean'],
        'mint': ['cool', 'fresh', 'menthol'],
        'dill': ['fresh', 'grassy', 'tangy'],
        
        # Strong spices
        'cinnamon': ['warm', 'spicy', 'woody'],
        'cumin': ['earthy', 'nutty', 'warm'],
        'paprika': ['smoky', 'mild', 'earthy'],
        'chili': ['hot', 'spicy', 'fiery'],
        'chili pepper': ['hot', 'spicy', 'fiery'],
        'green chili': ['hot', 'fresh', 'spicy'],
        'red chili': ['hot', 'smoky', 'intense'],
        'black pepper': ['peppery', 'sharp', 'spicy'],
        'white pepper': ['mild', 'peppery', 'clean'],
        'turmeric': ['earthy', 'bitter', 'musky'],
        'cardamom': ['floral', 'citrusy', 'exotic'],
        'cloves': ['warm', 'intense', 'spicy'],
        'nutmeg': ['warm', 'nutty', 'aromatic'],
        'bay leaves': ['herbal', 'woody', 'aromatic'],
        'star anise': ['licorice', 'sweet', 'exotic'],
        'fennel': ['licorice', 'sweet', 'aromatic'],
        
        # Curry and international spices
        'curry powder': ['spicy', 'complex', 'warm'],
        'curry paste': ['spicy', 'intense', 'aromatic'],
        'green curry paste': ['hot', 'herbal', 'complex'],
        'red curry paste': ['hot', 'smoky', 'intense'],
        'garam masala': ['warm', 'complex', 'aromatic'],
        'tandoori': ['smoky', 'spicy', 'exotic'],
        
        # Citrus - DISTINCTIVE aromas
        'lemon': ['citrusy', 'bright', 'zesty'],
        'lime': ['citrusy', 'tart', 'bright'],
        'orange': ['citrusy', 'sweet', 'fruity'],
        'grapefruit': ['citrusy', 'bitter', 'tangy'],
        'lemon juice': ['citrusy', 'tart', 'bright'],
        'lime juice': ['citrusy', 'sharp', 'tangy'],
        'orange juice': ['citrusy', 'sweet', 'fruity'],
        'lemon zest': ['citrusy', 'intense', 'aromatic'],
        'lime zest': ['citrusy', 'intense', 'zesty'],
        
        # Dairy and eggs - RICH profiles
        'butter': ['buttery', 'rich', 'creamy'],
        'unsalted butter': ['buttery', 'mild', 'creamy'],
        'salted butter': ['buttery', 'savory', 'rich'],
        'cream': ['creamy', 'rich', 'luxurious'],
        'heavy cream': ['rich', 'creamy', 'indulgent'],
        'sour cream': ['tangy', 'creamy', 'tart'],
        'cheese': ['cheesy', 'savory', 'rich'],
        'parmesan': ['nutty', 'sharp', 'umami'],
        'mozzarella': ['mild', 'creamy', 'milky'],
        'cheddar': ['sharp', 'tangy', 'aged'],
        'feta': ['tangy', 'salty', 'briny'],
        'goat cheese': ['tangy', 'creamy', 'earthy'],
        'ricotta': ['mild', 'creamy', 'fresh'],
        'cottage cheese': ['mild', 'creamy', 'clean'],
        'yogurt': ['tangy', 'creamy', 'tart'],
        'greek yogurt': ['tangy', 'thick', 'creamy'],
        'milk': ['mild', 'creamy', 'clean'],
        'coconut milk': ['coconutty', 'rich', 'tropical'],
        'almond milk': ['nutty', 'mild', 'clean'],
        'eggs': ['eggy', 'rich', 'savory'],
        'egg yolks': ['rich', 'creamy', 'luxurious'],
        'egg whites': ['mild', 'clean', 'neutral'],
        
        # Proteins - DISTINCT meat aromas
        'chicken': ['meaty', 'savory', 'mild'],
        'chicken breast': ['mild', 'lean', 'clean'],
        'chicken thigh': ['rich', 'savory', 'juicy'],
        'beef': ['beefy', 'rich', 'robust'],
        'ground beef': ['meaty', 'savory', 'hearty'],
        'steak': ['rich', 'savory', 'grilled'],
        'pork': ['porky', 'savory', 'rich'],
        'bacon': ['smoky', 'salty', 'crispy'],
        'ham': ['smoky', 'salty', 'cured'],
        'sausage': ['spicy', 'savory', 'herbed'],
        'lamb': ['gamey', 'robust', 'distinctive'],
        'turkey': ['lean', 'mild', 'savory'],
        
        # Seafood - OCEANIC profiles
        'fish': ['fishy', 'oceanic', 'fresh'],
        'salmon': ['rich', 'buttery', 'oceanic'],
        'tuna': ['meaty', 'oceanic', 'robust'],
        'cod': ['mild', 'flaky', 'clean'],
        'shrimp': ['sweet', 'oceanic', 'delicate'],
        'crab': ['sweet', 'oceanic', 'delicate'],
        'lobster': ['sweet', 'buttery', 'luxurious'],
        'scallops': ['sweet', 'delicate', 'oceanic'],
        
        # Vegetables - SPECIFIC veggie aromas
        'tomato': ['tomatoey', 'fresh', 'acidic'],
        'cherry tomato': ['sweet', 'tomatoey', 'bright'],
        'sun dried tomato': ['intense', 'concentrated', 'umami'],
        'bell pepper': ['peppery', 'sweet', 'crisp'],
        'red bell pepper': ['sweet', 'fruity', 'mild'],
        'green bell pepper': ['grassy', 'fresh', 'crisp'],
        'carrot': ['sweet', 'earthy', 'root-like'],
        'celery': ['fresh', 'grassy', 'crisp'],
        'mushroom': ['earthy', 'umami', 'woodsy'],
        'shiitake': ['umami', 'meaty', 'intense'],
        'portobello': ['meaty', 'earthy', 'robust'],
        'button mushroom': ['mild', 'earthy', 'clean'],
        'potato': ['starchy', 'earthy', 'neutral'],
        'sweet potato': ['sweet', 'earthy', 'caramelized'],
        'spinach': ['green', 'mineral', 'fresh'],
        'kale': ['bitter', 'green', 'earthy'],
        'broccoli': ['cruciferous', 'green', 'fresh'],
        'cauliflower': ['mild', 'cruciferous', 'clean'],
        'cucumber': ['cool', 'fresh', 'watery'],
        'zucchini': ['mild', 'fresh', 'green'],
        'eggplant': ['mild', 'meaty', 'absorbent'],
        'avocado': ['buttery', 'rich', 'creamy'],
        'corn': ['sweet', 'starchy', 'fresh'],
        'peas': ['sweet', 'fresh', 'green'],
        'green beans': ['fresh', 'crisp', 'green'],
        
        # Grains and starches - DISTINCT profiles
        'rice': ['starchy', 'neutral', 'grainy'],
        'basmati rice': ['aromatic', 'nutty', 'fragrant'],
        'jasmine rice': ['floral', 'aromatic', 'fragrant'],
        'brown rice': ['nutty', 'earthy', 'wholesome'],
        'pasta': ['wheaty', 'starchy', 'neutral'],
        'spaghetti': ['wheaty', 'neutral', 'starchy'],
        'bread': ['yeasty', 'wheaty', 'baked'],
        'sourdough': ['tangy', 'yeasty', 'fermented'],
        'flour': ['neutral', 'powdery', 'starchy'],
        'whole wheat flour': ['nutty', 'earthy', 'wholesome'],
        'oats': ['nutty', 'wholesome', 'hearty'],
        'quinoa': ['nutty', 'earthy', 'protein-rich'],
        'barley': ['nutty', 'chewy', 'earthy'],
        
        # Nuts and seeds - NUTTY variations
        'almonds': ['nutty', 'sweet', 'aromatic'],
        'walnuts': ['nutty', 'bitter', 'rich'],
        'pecans': ['nutty', 'buttery', 'sweet'],
        'pine nuts': ['nutty', 'buttery', 'delicate'],
        'cashews': ['creamy', 'mild', 'buttery'],
        'peanuts': ['nutty', 'roasted', 'earthy'],
        'pistachios': ['nutty', 'sweet', 'distinctive'],
        'hazelnuts': ['nutty', 'toasted', 'rich'],
        'sesame seeds': ['nutty', 'toasted', 'aromatic'],
        'sunflower seeds': ['nutty', 'mild', 'earthy'],
        
        # Sweet ingredients - DESSERT profiles
        'vanilla': ['vanilla', 'sweet', 'aromatic'],
        'vanilla extract': ['vanilla', 'sweet', 'intense'],
        'chocolate': ['chocolatey', 'rich', 'indulgent'],
        'dark chocolate': ['bitter', 'intense', 'rich'],
        'milk chocolate': ['sweet', 'creamy', 'mild'],
        'white chocolate': ['sweet', 'creamy', 'vanilla'],
        'cocoa powder': ['bitter', 'chocolatey', 'intense'],
        'chocolate chips': ['sweet', 'chocolatey', 'rich'],
        'sugar': ['sweet', 'neutral', 'clean'],
        'brown sugar': ['caramelized', 'molasses', 'rich'],
        'powdered sugar': ['sweet', 'fine', 'clean'],
        'honey': ['floral', 'sweet', 'complex'],
        'maple syrup': ['maple', 'sweet', 'woodsy'],
        'molasses': ['dark', 'bitter-sweet', 'intense'],
        'caramel': ['caramelized', 'buttery', 'sweet'],
        
        # Asian ingredients
        'soy sauce': ['umami', 'salty', 'fermented'],
        'fish sauce': ['umami', 'salty', 'pungent'],
        'miso': ['umami', 'fermented', 'complex'],
        'kimchi': ['fermented', 'spicy', 'tangy'],
        'sesame oil': ['nutty', 'toasted', 'aromatic'],
        'rice wine': ['mild', 'sweet', 'alcoholic'],
        'mirin': ['sweet', 'mild', 'alcoholic'],
        'sake': ['clean', 'alcoholic', 'rice-like'],
        
        # Default fallbacks
        'salt': ['salty', 'mineral', 'clean'],
        'sea salt': ['salty', 'mineral', 'briny'],
        'water': ['neutral', 'clean', 'pure'],
        'oil': ['neutral', 'rich', 'smooth']
    }
    
    return ingredient_aroma_map

def extract_aromas_from_ingredients(ingredients_text: str, aroma_map: Dict) -> List[str]:
    """Extract potential aromas based on ingredients with weighted importance"""
    if pd.isna(ingredients_text) or not ingredients_text:
        return ['neutral']
    
    ingredients_text = ingredients_text.lower()
    aroma_weights = {}
    
    # First pass: exact matches with full weight
    for ingredient, aromas in aroma_map.items():
        if ingredient in ingredients_text:
            weight = 1.0
            # Give more weight to longer, more specific ingredient names
            if len(ingredient.split()) > 1:
                weight = 1.5
                
            for aroma in aromas:
                if aroma in aroma_weights:
                    aroma_weights[aroma] += weight
                else:
                    aroma_weights[aroma] = weight
    
    # Second pass: partial matches with reduced weight
    words = ingredients_text.split()
    for word in words:
        if len(word) > 3:  # Avoid short words
            for ingredient, aromas in aroma_map.items():
                if word in ingredient or ingredient in word:
                    weight = 0.3  # Reduced weight for partial matches
                    for aroma in aromas:
                        if aroma in aroma_weights:
                            aroma_weights[aroma] += weight
                        else:
                            aroma_weights[aroma] = weight
    
    # Sort by weight and return top aromas
    if aroma_weights:
        sorted_aromas = sorted(aroma_weights.items(), key=lambda x: x[1], reverse=True)
        # Return top aromas that have meaningful weight
        result = [aroma for aroma, weight in sorted_aromas if weight >= 0.5]
        
        # Ensure we have at least some aromas but not too many
        if len(result) > 12:
            result = result[:12]
        elif len(result) < 3:
            # Add more aromas if we have too few
            result = [aroma for aroma, weight in sorted_aromas[:6]]
        
        return result if result else ['neutral']
    
    return ['neutral']

def preprocess_recipe_data(df: pd.DataFrame) -> pd.DataFrame:
    """Preprocess the recipe data and generate aroma labels"""
    print("Preprocessing recipe data...")
    
    # Create aroma mapping
    aroma_map = create_aroma_mappings()
    
    # Clean and prepare the data
    processed_df = df.copy()
    
    # Map the column names based on what's available in the dataset
    print(f"Available columns: {processed_df.columns.tolist()}")
    
    # Handle different column name variations
    if 'Ingredients' in processed_df.columns:
        processed_df['ingredients'] = processed_df['Ingredients'].fillna('')
    elif 'ingredients' in processed_df.columns:
        processed_df['ingredients'] = processed_df['ingredients'].fillna('')
    else:
        processed_df['ingredients'] = ''
    
    if 'instructions' in processed_df.columns:
        processed_df['instructions'] = processed_df['instructions'].fillna('')
    elif 'directions' in processed_df.columns:
        processed_df['instructions'] = processed_df['directions'].fillna('')
    elif 'Instructions' in processed_df.columns:
        processed_df['instructions'] = processed_df['Instructions'].fillna('')
    else:
        processed_df['instructions'] = ''
    
    if 'title' in processed_df.columns:
        processed_df['title'] = processed_df['title'].fillna('')
    elif 'name' in processed_df.columns:
        processed_df['title'] = processed_df['name'].fillna('')
    elif 'Recipe_Name' in processed_df.columns:
        processed_df['title'] = processed_df['Recipe_Name'].fillna('')
    elif 'Cuisine' in processed_df.columns:
        # Use cuisine as title if no recipe name
        processed_df['title'] = processed_df['Cuisine'].fillna('') + ' Recipe'
    else:
        processed_df['title'] = 'Recipe'
    
    # Add more information from available columns
    extra_info = []
    if 'Category' in processed_df.columns:
        extra_info.append(processed_df['Category'].fillna(''))
    if 'Cuisine' in processed_df.columns:
        extra_info.append(processed_df['Cuisine'].fillna(''))
    if 'Cooking_Method' in processed_df.columns:
        extra_info.append(processed_df['Cooking_Method'].fillna(''))
    
    # Generate aromas based on ingredients
    processed_df['aromas'] = processed_df['ingredients'].apply(
        lambda x: extract_aromas_from_ingredients(x, aroma_map)
    )
    
    # Create combined text for feature extraction
    processed_df['combined_text'] = (
        processed_df['title'].astype(str) + ' ' +
        processed_df['ingredients'].astype(str) + ' ' +
        processed_df['instructions'].astype(str)
    )
    
    # Add extra information if available
    for extra in extra_info:
        processed_df['combined_text'] = processed_df['combined_text'] + ' ' + extra.astype(str)
    
    # Clean up the combined text
    processed_df['combined_text'] = processed_df['combined_text'].str.replace('\n', ' ').str.strip()
    
    # Remove rows with empty combined text
    processed_df = processed_df[processed_df['combined_text'].str.strip() != '']
    
    print(f"Processed {len(processed_df)} recipes")
    print("Sample aromas generated:")
    for i in range(min(5, len(processed_df))):
        title = processed_df.iloc[i]['title'][:50] if processed_df.iloc[i]['title'] else 'Untitled'
        print(f"Recipe: {title}...")
        print(f"Ingredients: {processed_df.iloc[i]['ingredients'][:100]}...")
        print(f"Aromas: {processed_df.iloc[i]['aromas']}")
        print()
    
    return processed_df

def save_processed_data(df: pd.DataFrame, output_path: str = 'data/processed_recipes.csv'):
    """Save the processed data"""
    # Create data directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Convert aromas list to string for CSV storage
    df_to_save = df.copy()
    df_to_save['aromas'] = df_to_save['aromas'].apply(lambda x: '|'.join(x))
    
    df_to_save.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path}")
    
    return df_to_save

if __name__ == "__main__":
    # Load and process the dataset
    raw_df = load_kaggle_dataset()
    processed_df = preprocess_recipe_data(raw_df)
    save_processed_data(processed_df)