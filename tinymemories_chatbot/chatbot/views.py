from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
import google.generativeai as genai

# I-configure ang API key
try:
    genai.configure(api_key=settings.GOOGLE_API_KEY)
    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
    ]
    
    # --- ITO NA ANG TAMANG MODEL NA PWEDE SA IYO ---
    model = genai.GenerativeModel('gemini-flash-latest', safety_settings=safety_settings)
    # -----------------------------------------------

except Exception as e:
    print(f"CRITICAL ERROR sa pag-configure ng Google AI: {e}")
    model = None

def chat_view(request):
    """Render ang chat interface."""
    return render(request, 'chatbot/chat.html')

def get_chatbot_response(request):
    """Humahawak sa AJAX request at kumukuha ng sagot mula sa Gemini API."""
    if request.method != 'POST' or not model:
        error_message = 'API is not configured correctly.' if not model else 'Invalid request'
        return JsonResponse({'response': error_message}, status=400)

    try:
        message = request.POST.get('message')
        if not message:
            return JsonResponse({'response': 'Empty message received.'}, status=400)

        system_prompt = (
            "You are a friendly and helpful chatbot for a small business called TinyMemories. "
            "You sell personalized photo keychains and photo prints. "
            "Keychains (Heart, Circle, Square, Rectangle) cost ₱30.00. "
            "Photo Prints (2R, 4R, 5R, 8R) cost ₱15, ₱20, ₱35, and ₱60. "
            "Keep answers very short and simple."
        )
        
        full_prompt = f"{system_prompt}\n\nUser: {message}\nChatbot:"
        
        response = model.generate_content(full_prompt)
        bot_response = response.text
        return JsonResponse({'response': bot_response})

    except Exception as e:
        print("="*25 + " GENERAL ERROR " + "="*25)
        print(f"!!! Isang Error ang nangyari: {e}")
        print("="*68 + "\n")
        
        error_for_user = "I'm sorry, an unexpected error occurred. Please check the server logs."
        return JsonResponse({'response': error_for_user}, status=500)