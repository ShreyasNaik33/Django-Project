import math
import random
from datetime import datetime, timedelta

def generate_mock_energy_data(hours=720):
    data = []
    now = datetime.utcnow()
    for i in range(hours):
        date = now - timedelta(hours=hours - i)
        hour = date.hour
        base = 20
        cycle = math.sin((hour - 6) * math.pi / 12) * 15 + 15
        noise = random.uniform(0, 5)
        data.append({
            'timestamp': date.isoformat() + 'Z',
            'consumption': round(base + cycle + noise, 2),
            'temperature': round(20 + math.sin((hour - 12) * math.pi / 12) * 10, 2)
        })
    return data

def generate_forecast_data(last_timestamp):
    last_date = datetime.fromisoformat(last_timestamp.replace('Z', ''))
    forecast = []
    for i in range(1, 49):
        date = last_date + timedelta(hours=i)
        hour = date.hour
        base = 20
        cycle = math.sin((hour - 6) * math.pi / 12) * 15 + 15
        trend = i * 0.05
        noise = random.uniform(0, 3)
        
        forecast.append({
            'timestamp': date.isoformat() + 'Z',
            'predicted': round(base + cycle + trend + noise, 2),
            'lowerBound': round(base + cycle + trend - 5, 2),
            'upperBound': round(base + cycle + trend + 5, 2)
        })
    return forecast
