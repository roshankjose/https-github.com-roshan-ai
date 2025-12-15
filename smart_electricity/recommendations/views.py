
from django.shortcuts import render
from django.http import JsonResponse
from .services import get_nordpool_price, get_fingrid_load, get_advice
from .models import ElectricityData
from django.utils import timezone
from datetime import timedelta
import datetime

def advice_view(request):
    try:
        # Fetch data
        price = get_nordpool_price()
        load = get_fingrid_load()
        advice = get_advice(price, load)
        
        # Current time
        now = timezone.now()
        
        # Persist data (get_or_create to avoid dupes if called rapidly in this mocked env)
        # Rounding minute to normalize mocked data points potentially
        normalized_time = now.replace(second=0, microsecond=0)
        ElectricityData.objects.get_or_create(
            timestamp=normalized_time,
            defaults={'price': price, 'load': load}
        )
        
        data = {
            "timestamp": now.isoformat(),
            "price_cents_kwh": price,
            "load_mw": load,
            "advice": advice,
            "source": "Simulated Nord Pool/Fingrid Data"
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

def dashboard_view(request):
    return render(request, 'recommendations/dashboard.html')

def history_api(request):
    """
    Returns historical data based on 'range' parameter:
    today, week, month, year, all
    """
    range_param = request.GET.get('range', 'today')
    now = timezone.now()
    
    if range_param == 'today':
        start_date = now - timedelta(hours=24)
    elif range_param == 'week':
        start_date = now - timedelta(days=7)
    elif range_param == 'month':
        start_date = now - timedelta(days=30)
    elif range_param == 'year':
        start_date = now - timedelta(days=365)
    else: # all/lifetime
        start_date = now - timedelta(days=365*10) # Arbitrary long time
        
    data = ElectricityData.objects.filter(timestamp__gte=start_date).order_by('timestamp')
    
    result = [{
        'timestamp': item.timestamp.strftime('%Y-%m-%d %H:%M'),
        'price': item.price,
        'load': item.load
    } for item in data]
    
    return JsonResponse({'data': result})
