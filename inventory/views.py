from django.http import JsonResponse
from django.conf import settings
import openai

openai.api_key = settings.OPENAI_API_KEY

def test_openai(request):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Hello from Django!"}]
        )
        reply = response["choices"][0]["message"]["content"]
        return JsonResponse({"reply": reply})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
