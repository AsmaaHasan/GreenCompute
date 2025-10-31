from typing import Dict, List
from datetime import datetime, timedelta
from carbon_api import CarbonIntensityAPI

class DeploymentScheduler:
    def __init__(self):
        self.carbon_api = CarbonIntensityAPI()
    
    def find_optimal_windows(self, region: str, duration_hours: float = 1.0, 
                            forecast_hours: int = 72) -> List[Dict]:
        forecast = self.carbon_api.get_forecast(region, forecast_hours)
        
        if not forecast:
            return []
        
        import math
        window_size = max(1, math.ceil(duration_hours))
        
        windows = []
        
        for i, data in enumerate(forecast):
            if i + window_size > len(forecast):
                break
            
            window_end = i + window_size
            window_data = forecast[i:window_end]
            
            if not window_data:
                continue
            
            avg_intensity = sum(d['carbon_intensity'] for d in window_data) / len(window_data)
            max_intensity = max(d['carbon_intensity'] for d in window_data)
            
            start_time = datetime.fromisoformat(data['timestamp'])
            end_time = datetime.fromisoformat(forecast[window_end - 1]['timestamp'])
            
            windows.append({
                'start_time': start_time,
                'end_time': end_time,
                'avg_carbon_intensity': round(avg_intensity, 1),
                'max_carbon_intensity': round(max_intensity, 1),
                'duration_hours': duration_hours,
                'is_optimal': avg_intensity < min(d['carbon_intensity'] for d in forecast) * 1.15
            })
        
        windows.sort(key=lambda x: x['avg_carbon_intensity'])
        
        for i, window in enumerate(windows):
            window['rank'] = i + 1
        
        return windows
    
    def get_recommendations(self, region: str, workload_type: str = "general",
                           duration_hours: float = 1.0) -> Dict:
        windows = self.find_optimal_windows(region, duration_hours, 48)
        
        if not windows:
            return {
                'status': 'error',
                'message': 'Unable to generate recommendations'
            }
        
        best_window = windows[0]
        current_data = self.carbon_api.get_carbon_intensity(region, "demo")
        
        current_intensity = current_data.get('carbon_intensity', 300)
        optimal_intensity = best_window['avg_carbon_intensity']
        
        savings_percent = ((current_intensity - optimal_intensity) / current_intensity) * 100
        
        workload_factors = {
            'general': 1.0,
            'ml_training': 5.0,
            'batch_processing': 2.0,
            'ci_cd': 0.5,
            'data_processing': 3.0
        }
        
        base_emissions = self.carbon_api.calculate_emissions(
            current_intensity, duration_hours, 0.3 * workload_factors.get(workload_type, 1.0)
        )
        
        optimal_emissions = self.carbon_api.calculate_emissions(
            optimal_intensity, duration_hours, 0.3 * workload_factors.get(workload_type, 1.0)
        )
        
        return {
            'status': 'success',
            'current_intensity': current_intensity,
            'optimal_window': best_window,
            'top_5_windows': windows[:5],
            'potential_savings': {
                'percentage': round(savings_percent, 1),
                'emissions_saved_kg': round(base_emissions['emissions_kg_co2'] - optimal_emissions['emissions_kg_co2'], 3),
                'current_emissions_kg': base_emissions['emissions_kg_co2'],
                'optimal_emissions_kg': optimal_emissions['emissions_kg_co2']
            },
            'recommendation': self._generate_recommendation(best_window, savings_percent)
        }
    
    def _generate_recommendation(self, window: Dict, savings_percent: float) -> str:
        start = window['start_time']
        now = datetime.now()
        
        if start < now + timedelta(hours=1):
            timing = "Deploy now or within the next hour"
        elif start < now + timedelta(hours=6):
            hours_until = (start - now).total_seconds() / 3600
            timing = f"Wait {int(hours_until)} hours before deploying"
        elif start < now + timedelta(hours=24):
            timing = f"Schedule deployment for {start.strftime('%I:%M %p today')}"
        else:
            timing = f"Schedule deployment for {start.strftime('%I:%M %p on %B %d')}"
        
        if savings_percent > 30:
            urgency = "Highly recommended"
        elif savings_percent > 15:
            urgency = "Recommended"
        else:
            urgency = "Optional"
        
        return f"{urgency}: {timing} for {savings_percent:.1f}% carbon reduction"
    
    def compare_regions(self, regions: List[str], duration_hours: float = 1.0) -> List[Dict]:
        comparisons = []
        
        for region in regions:
            current_data = self.carbon_api.get_carbon_intensity(region, "demo")
            windows = self.find_optimal_windows(region, duration_hours, 24)
            
            if current_data and windows:
                best_window = windows[0]
                
                comparisons.append({
                    'region': region,
                    'region_name': current_data.get('region_name', region),
                    'current_intensity': current_data['carbon_intensity'],
                    'optimal_intensity': best_window['avg_carbon_intensity'],
                    'best_time': best_window['start_time'],
                    'savings_percent': round(
                        ((current_data['carbon_intensity'] - best_window['avg_carbon_intensity']) / 
                         current_data['carbon_intensity']) * 100, 1
                    )
                })
        
        comparisons.sort(key=lambda x: x['optimal_intensity'])
        
        return comparisons
