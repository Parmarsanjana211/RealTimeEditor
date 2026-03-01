import sys
import io
from django.http import JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def run_python_code(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        code = data.get('code', '')

        # Python code ko run karne ke liye string buffer
        output_buffer = io.StringIO()
        sys.stdout = output_buffer # Output capture mode on

        try:
            # Code execute ho raha hai
            exec(code)
            result = output_buffer.getvalue()
        except Exception as e:
            result = str(e)
        finally:
            sys.stdout = sys.__stdout__ # Reset to normal

        return JsonResponse({'output': result})