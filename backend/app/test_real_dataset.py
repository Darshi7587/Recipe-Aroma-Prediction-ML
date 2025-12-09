#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("🧪 Testing Real Kaggle Dataset Loading...")

try:
    from indian_dataset_loader import IndianCuisineDatasetLoader
    
    print("✅ Module imported successfully")
    
    loader = IndianCuisineDatasetLoader()
    df = loader.load_dataset()
    
    if df is not None:
        print(f"🎉 SUCCESS! Loaded real dataset with {len(df)} records")
        print(f"📊 Columns: {list(df.columns)}")
        print("\n🔍 Sample data:")
        print(df.head())
        
        # Test the processing
        print("\n🤖 Testing ML processing...")
        training_data = loader.process_for_ml()
        print(f"✅ Generated {len(training_data)} training samples")
        
        # Show a sample
        if training_data:
            print("\n📝 Sample training record:")
            print(training_data[0])
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
