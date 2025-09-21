
from django.utils.timezone import now
from django.http import JsonResponse
from .models import iprequest
from datetime import timedelta
from collections import Counter

def get_time_differences(ip):
    # Retrieve the last 8 requests for the given IP on the current date
    recent_requests = iprequest.objects.filter(ipaddress=ip, date=now().date()).order_by('-iprequest_id')[:8]
    
    if len(recent_requests) == 8:
        row = []
        for req in recent_requests:
            time_diff = now() - now().replace(hour=req.time.hour, minute=req.time.minute, second=req.time.second)
            row.append(time_diff.seconds)
        
        return row
    return []

def process_list(input_list):
    # Count occurrences of each element in the list
    count = Counter(input_list)
    
    # Process the list based on the count of each element
    for item in input_list:
        if count[item] >= 5:
            return "Nk"
    return "Ok"

def data(request):
    ip = request.GET.get('ip')

    row = get_time_differences(ip)

    if row:
        result = process_list(row)
        if result == "Nk":
            return JsonResponse({"message": "blocked"})
        else:
            return JsonResponse({"message": "ok"})
    
    return JsonResponse({"message": "not enough data"})

