from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .models import RFIDScan

def scan_page(request):
    return render(request, 'test_app/scan.html')

@csrf_exempt
def log_scan(request):
    if request.method == 'POST':
        try:
            # Parse incoming JSON data
            data = json.loads(request.body)
            tag_id = data.get('tag_id')
            
            if not tag_id:
                return JsonResponse({'error': 'No tag ID provided'}, status=400)
            
            # Create and save the scan
            scan = RFIDScan.objects.create(tag_id=tag_id)
            
            return JsonResponse({
                'status': 'success',
                'tag_id': scan.tag_id,
                'timestamp': scan.timestamp.isoformat()
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)

def get_last_scan(request):
    last_scan = RFIDScan.objects.order_by('-timestamp').first()
    if last_scan:
        return JsonResponse({
            'tag_id': last_scan.tag_id,
            'timestamp': last_scan.timestamp.isoformat()
        })
    return JsonResponse({'tag_id': None, 'timestamp': None})