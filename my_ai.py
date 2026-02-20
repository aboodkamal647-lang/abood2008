import google.generativeai as genai

# --- الإعدادات ---
# ضع مفتاحك الخاص هنا (احصل عليه من aistudio.google.com)
API_KEY = "YOUR_API_KEY_HERE"

def setup_ai():
    if API_KEY == "YOUR_API_KEY_HERE":
        print("⚠️ خطأ: يجب عليك وضع مفتاح API الخاص بك ليعمل الذكاء الاصطناعي.")
        return None
    
    genai.configure(api_key=API_KEY)
    # استخدام نموذج Gemini Pro
    model = genai.GenerativeModel('gemini-pro')
    return model.start_chat(history=[])

def main():
    chat = setup_ai()
    if not chat: return

    print("--- مرحباً بك! أنا الذكاء الاصطناعي الخاص بك (اكتب 'خروج' للإغلاق) ---")

    while True:
        # 1. استقبال السؤال من المستخدم
        user_input = input("\nأنت: ")

        if user_input.lower() in ['خروج', 'exit', 'quit']:
            print("وداعاً!")
            break

        try:
            # 2. إرسال السؤال للذكاء الاصطناعي والحصول على الرد
            print("جاري التفكير...")
            response = chat.send_message(user_input)
            
            # 3. طباعة الجواب
            print(f"الذكاء الاصطناعي: {response.text}")
            
        except Exception as e:
            print(f"حدث خطأ: {e}")

if __name__ == "__main__":
    main()