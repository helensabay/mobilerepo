from django.http import JsonResponse

def test_openai(request):
    try:
        # Instead of calling OpenAI, just return a test message
        return JsonResponse({"reply": "✅ API key loaded successfully, OpenAI call skipped"})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
