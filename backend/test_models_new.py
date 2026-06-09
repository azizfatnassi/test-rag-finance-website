import sys
import os
import pandas as pd
from datetime import datetime

# Add project root to path
sys.path.append(os.getcwd())

def test_model_loading():
    print("--- Testing Model Loading ---")
    try:
        from backend.services.predictor import predictor_service
        print("Predictor Service initialized.")
        
        loaded_models = list(predictor_service.models.keys())
        print(f"Loaded models: {loaded_models}")
        
        expected_models = ['arima', 'prophet_standard', 'prophet_fundamental', 'lstm_expert', 'gru_direct', 'hybrid_corrector']
        for m in expected_models:
            status = "✅" if m in loaded_models else "❌"
            print(f"  {m}: {status}")
            
    except Exception as e:
        print(f"Initialization Failed: {e}")

def test_prediction_flow():
    print("\n--- Testing Prediction Flow (Statistical Models) ---")
    try:
        from backend.services.predictor import predictor_service
        from backend.services.data_service import data_service
        
        df = data_service.df
        if df.empty:
            print("❌ Data Service dataframe is empty. Cannot test predictions.")
            return

        print(f"Input data rows: {len(df)}")
        results = predictor_service.predict(df, horizon_weeks=4)
        
        print(f"Prediction success for horizon: {len(results['predictions'])}")
        print(f"Current Rate: {results['current_rate']}")
        print(f"Trend: {results['trend']}")
        print(f"Main Forecast (Hybrid): {results['main_forecast']}")
        
        # Check first prediction sample
        sample = results['predictions'][0]
        print(f"Sample Prediction (T+1): {sample}")
        
    except Exception as e:
        print(f"Prediction Failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model_loading()
    test_prediction_flow()
