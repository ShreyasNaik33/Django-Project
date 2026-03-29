import json
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator
from .utils import generate_mock_energy_data, generate_forecast_data

class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'login.html')
        
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
            return render(request, 'login.html')

class SignupView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'signup.html')
        
    def post(self, request):
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        username = email
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'User with this email already exists')
            return render(request, 'signup.html')
            
        user = User.objects.create_user(username=username, email=email, password=password, first_name=name)
        login(request, user)
        return redirect('dashboard')

class GuestLoginView(View):
    def post(self, request):
        guest_username = 'guest_user'
        guest_email = 'guest@voltflow.local'
        user, created = User.objects.get_or_create(username=guest_username, defaults={
            'email': guest_email,
            'first_name': 'Guest'
        })
        if created:
            user.set_password('guestpassword')
            user.save()
        
        login(request, user)
        return redirect('dashboard')

def logout_view(request):
    logout(request)
    return redirect('login')

@method_decorator(login_required(login_url='login'), name='dispatch')
class DashboardView(View):
    def get(self, request):
        time_range = request.GET.get('range', '24h')
        hours = 24
        if time_range == '7d': hours = 168
        elif time_range == '30d': hours = 720
        
        energy_data = generate_mock_energy_data(hours=hours)
        current = energy_data[-1]
        
        total = sum(d['consumption'] for d in energy_data)
        avg = total / len(energy_data)
        savings = round(avg * 0.15, 2)
        co2 = round(total * 0.4, 2)
        
        # Recommendations
        all_recs = [
            {'id': '1', 'title': 'Shift Laundry', 'description': 'Move laundry from 7 PM to 11 PM to save 12% on costs.', 'impact': 'High', 'type': 'Schedule'},
            {'id': '2', 'title': 'AC Temperature', 'description': 'Increase AC by 2°C during peak hours (6 PM - 9 PM).', 'impact': 'Medium', 'type': 'Usage'},
            {'id': '3', 'title': 'Unplug Idle Devices', 'description': 'Identify phantom loads in the living room.', 'impact': 'Low', 'type': 'Waste'}
        ]
        
        applied = request.session.get('applied_recs', [])
        recommendations = [r for r in all_recs if r['id'] not in applied]
        
        # Simplify chart data for 30d so it doesnt lag
        step = max(1, len(energy_data) // 50)
        chart_data = energy_data[::step]
        
        context = {
            'current_range': time_range,
            'current': current,
            'stats': {
                'weeklyAvg': round(avg, 2),
                'totalWeekly': round(total, 2),
                'estimatedSavings': savings,
                'co2Reduction': co2,
                'efficiencyScore': 85
            },
            'chartData': json.dumps(chart_data),
            'recommendations': recommendations
        }
        return render(request, 'dashboard.html', context)
        
    def post(self, request):
        apply_id = request.POST.get('apply_setting')
        if apply_id:
            applied = request.session.get('applied_recs', [])
            if apply_id not in applied:
                applied.append(apply_id)
                request.session['applied_recs'] = applied
            messages.success(request, 'Optimization setting applied successfully!')
        return redirect('dashboard')

@method_decorator(login_required(login_url='login'), name='dispatch')
class AnalyticsView(View):
    def get(self, request):
        energy_data = generate_mock_energy_data(hours=24)
        last_timestamp = energy_data[-1]['timestamp']
        forecast = generate_forecast_data(last_timestamp)
        
        context = {
            'forecastData': json.dumps(forecast)
        }
        return render(request, 'analytics.html', context)

@method_decorator(login_required(login_url='login'), name='dispatch')
class SustainabilityView(View):
    def get(self, request):
        carbon_data = [
            {'name': 'Grid (Coal)', 'value': 450, 'color': '#4b5563'},
            {'name': 'Grid (Gas)', 'value': 300, 'color': '#6b7280'},
            {'name': 'Renewable', 'value': 250, 'color': '#10b981'},
        ]
        monthly_co2 = [
            {'month': 'Jan', 'co2': 120},
            {'month': 'Feb', 'co2': 110},
            {'month': 'Mar', 'co2': 95},
            {'month': 'Apr', 'co2': 88},
            {'month': 'May', 'co2': 75},
            {'month': 'Jun', 'co2': 70},
        ]
        green_goals = [
            {'title': 'Solar Energy Target', 'progress': 750, 'target': 1000, 'icon': 'Sun', 'color': 'amber'},
            {'title': 'Water Conservation', 'progress': 420, 'target': 500, 'icon': 'Droplets', 'color': 'blue'},
            {'title': 'Off-Peak Shift', 'progress': 180, 'target': 200, 'icon': 'Wind', 'color': 'emerald'},
        ]
        context = {
            'carbonData': json.dumps(carbon_data),
            'monthlyCO2': json.dumps(monthly_co2),
            'greenGoals': green_goals,
            'ecoScore': 92,
            'rank': 'Top 5%',
            'treesSaved': 12.4
        }
        return render(request, 'sustainability.html', context)


@method_decorator(login_required(login_url='login'), name='dispatch')
class SimulationView(View):
    def get(self, request):
        context = {
            'temp': 22,
            'capacity': 85,
            'solar': 'medium',
            'strategy': 'balanced'
        }
        return render(request, 'simulation.html', context)
        
    def post(self, request):
        try:
            temp = float(request.POST.get('temp', 22))
            capacity = float(request.POST.get('capacity', 85))
        except ValueError:
            temp = 22
            capacity = 85
            
        solar = request.POST.get('solar', 'medium')
        strategy = request.POST.get('strategy', 'balanced')
        
        base_demand = 150.0  # Baseline 150 kW
        
        if temp > 22:
            base_demand *= 1 + (temp - 22) * 0.02
        elif temp < 20:
            base_demand *= 1 + (20 - temp) * 0.02
            
        solar_factor = 0
        if solar == 'high':
            solar_factor = -0.15
        elif solar == 'low':
            solar_factor = 0.10
        base_demand *= (1 + solar_factor)
        
        strategy_factor = 0
        stability_modifier = 0
        if strategy == 'aggressive':
            strategy_factor = -0.15
            stability_modifier = -5
        elif strategy == 'balanced':
            strategy_factor = -0.05
        
        estimated_demand = base_demand * (1 + strategy_factor)
        
        base_stability = 100.0
        if capacity < 80:
            base_stability -= (80 - capacity) * 0.5
            
        system_stability = base_stability + stability_modifier
        system_stability = max(0.0, min(100.0, system_stability))
        
        import random
        variance = random.uniform(-2, 2)
        estimated_demand += variance
        
        context = {
            'temp': int(temp),
            'capacity': int(capacity),
            'solar': solar,
            'strategy': strategy,
            'peak_demand': round(estimated_demand, 1),
            'system_stability': round(system_stability, 1),
            'sim_run': True
        }
        return render(request, 'simulation.html', context)

@method_decorator(login_required(login_url='login'), name='dispatch')
class DataUploadView(View):
    def get(self, request):
        return render(request, 'data_upload.html')

@method_decorator(login_required(login_url='login'), name='dispatch')
class OptimizationView(View):
    def get(self, request):
        return render(request, 'optimization.html')
