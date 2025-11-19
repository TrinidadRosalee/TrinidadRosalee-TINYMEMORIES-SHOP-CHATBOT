import google.generativeai as genai
import os
from dotenv import load_dotenv

# Tiyaking binabasa nito ang .env file sa parehong folder
load_dotenv()

# Kunin ang API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("!!! ERROR: Hindi mahanap ang GOOGLE_API_KEY sa iyong .env file.")
else:
    try:
        genai.configure(api_key=api_key)
        print(">>> Nakakonekta sa Google. Heto ang listahan ng mga model na pwede mong gamitin:\n")

        # Ilista ang lahat ng model na sumusuporta sa 'generateContent'
        valid_models = []
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                valid_models.append(m.name)
        
        if valid_models:
            for model_name in valid_models:
                print(f"  - {model_name}")
            print("\n>>> SUCCESS! Pumili ka ng ISA sa mga pangalan sa itaas at iyon ang ilalagay natin sa views.py.")
        else:
            print("!!! Walang nahanap na model na sumusuporta sa 'generateContent'.")


    except Exception as e:
        print(f"\n!!! CRITICAL ERROR: May problema sa koneksyon o sa API key.")
        print(f"!!! Error Details: {e}")