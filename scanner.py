import requests

url = input("أدخل رابط الموقع (مثال: https://google.com): ")

try:
    response = requests.get(url, timeout=5)
    print(f"\n✅ الموقع يعمل! رمز الحالة (Status Code): {response.status_code}")
    print(f"🖥️ نوع السيرفر (Server): {response.headers.get('Server', 'غير مكشوف')}")
    print(f"🔒 بروتوكول الحماية: {'HTTPS (آمن)' if url.startswith('https') else 'HTTP (غير مشفر)'}")
except Exception as e:
    print(f"\n❌ تعذر الوصول للموقع. تأكد من كتابة الرابط بشكل صحيح (مع https://).")
