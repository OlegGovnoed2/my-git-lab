from pathlib import Path
import json
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.db import connection
from django.views.decorators.csrf import csrf_exempt
from rest_framework import viewsets
from drf_spectacular.utils import extend_schema
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST
from .models import Item
from .serializers import ItemV1Serializer, ItemV2Serializer
REQUESTS=Counter('lab_status_requests_total','Status requests',['code'])
HEALTH=Gauge('lab_application_healthy','Application health')
FAIL=Path('/tmp/lab-failure')
ALERTS=Path('/tmp/lab-alerts.jsonl')
@extend_schema(tags=['v1 Items'])
class ItemV1ViewSet(viewsets.ModelViewSet):
    queryset=Item.objects.all().order_by('id')
    serializer_class=ItemV1Serializer
@extend_schema(tags=['v2 Items'])
class ItemV2ViewSet(viewsets.ModelViewSet):
    queryset=Item.objects.all().order_by('id')
    serializer_class=ItemV2Serializer

def home(request):
    with connection.cursor() as c:
        c.execute('SELECT version()')
        version=c.fetchone()[0].split(',')[0]
    return render(request,'home.html',{'items':Item.objects.all(),'database':version})
def status_check(request):
    healthy=not FAIL.exists()
    if healthy:
        try:
            with connection.cursor() as c:c.execute('SELECT 1')
        except Exception: healthy=False
    code=200 if healthy else 500
    HEALTH.set(int(healthy));REQUESTS.labels(str(code)).inc()
    return JsonResponse({'status':'OK' if healthy else 'error','database':'PostgreSQL'},status=code)
def metrics(request):
    HEALTH.set(int(not FAIL.exists()))
    return HttpResponse(generate_latest(),content_type=CONTENT_TYPE_LATEST)
@csrf_exempt
def alert_receiver(request):
    if request.method=='POST':
        payload=json.loads(request.body)
        with ALERTS.open('a') as f:f.write(json.dumps(payload)+'\n')
        return JsonResponse({'received':True})
    entries=[json.loads(line) for line in ALERTS.read_text().splitlines()] if ALERTS.exists() else []
    return JsonResponse({'notifications':entries})
