import requests
import time
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json

class CarbonIntensityAPI:
    def __init__(self):
        self.cache = {}
        self.cache_duration = 300
        
    def get_carbon_intensity(self, region: str = "US-CAL-CISO", source: str = "electricitymap") -> Optional[Dict]:
        cache_key = f"{source}_{region}"
        
        if cache_key in self.cache:
            cached_data, timestamp = self.cache[cache_key]
            if time.time() - timestamp < self.cache_duration:
                return cached_data
        
        try:
            if source == "electricitymap":
                data = self._get_electricitymap_data(region)
            elif source == "demo":
                data = self._get_demo_data(region)
            else:
                data = self._get_demo_data(region)
            
            self.cache[cache_key] = (data, time.time())
            return data
            
        except Exception as e:
            return self._get_demo_data(region)
    
    def _get_electricitymap_data(self, zone: str) -> Dict:
        api_token = None
        
        if not api_token:
            return self._get_demo_data(zone)
        
        url = "https://api.electricitymap.org/v3/carbon-intensity/latest"
        headers = {"auth-token": api_token}
        params = {"zone": zone}
        
        response = requests.get(url, headers=headers, params=params, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        return {
            'region': zone,
            'carbon_intensity': data.get('carbonIntensity', 0),
            'unit': 'gCO2eq/kWh',
            'timestamp': data.get('datetime', datetime.now().isoformat()),
            'source': 'ElectricityMap',
            'fossil_percentage': data.get('fossilFreePercentage', None)
        }
    
    def _get_demo_data(self, region: str) -> Dict:
        demo_regions = {
            'US-CAL-CISO': {'base': 250, 'variance': 100, 'name': 'California'},
            'US-MIDA-PJM': {'base': 400, 'variance': 120, 'name': 'Mid-Atlantic'},
            'US-TEX-ERCO': {'base': 450, 'variance': 150, 'name': 'Texas'},
            'US-NW-PACW': {'base': 180, 'variance': 80, 'name': 'Pacific Northwest'},
            'US-NE-ISNE': {'base': 300, 'variance': 90, 'name': 'New England'},
            'DE': {'base': 350, 'variance': 100, 'name': 'Germany'},
            'FR': {'base': 80, 'variance': 40, 'name': 'France'},
            'GB': {'base': 220, 'variance': 80, 'name': 'United Kingdom'},
            'DK-DK1': {'base': 150, 'variance': 70, 'name': 'Denmark West'},
            'NO': {'base': 40, 'variance': 20, 'name': 'Norway'},
        }
        
        region_data = demo_regions.get(region, {'base': 300, 'variance': 100, 'name': region})
        
        hour = datetime.now().hour
        day_factor = abs(12 - hour) / 12
        
        import random
        random.seed(int(time.time() / 300))
        
        base_intensity = region_data['base']
        variance = region_data['variance']
        current_intensity = base_intensity + (variance * day_factor * (random.random() - 0.5) * 2)
        
        fossil_pct = min(95, max(5, (current_intensity / 500) * 100))
        
        return {
            'region': region,
            'region_name': region_data['name'],
            'carbon_intensity': round(current_intensity, 1),
            'unit': 'gCO2eq/kWh',
            'timestamp': datetime.now().isoformat(),
            'source': 'Demo Data',
            'fossil_percentage': round(100 - fossil_pct, 1),
            'renewable_percentage': round(fossil_pct, 1)
        }
    
    def get_forecast(self, region: str = "US-CAL-CISO", hours: int = 24) -> List[Dict]:
        forecast_data = []
        base_data = self.get_carbon_intensity(region, "demo")
        
        if not base_data:
            return []
        
        base_intensity = base_data['carbon_intensity']
        
        for i in range(hours):
            future_time = datetime.now() + timedelta(hours=i)
            hour = future_time.hour
            
            if 6 <= hour <= 18:
                intensity_factor = 0.7 + (abs(12 - hour) / 12) * 0.3
            else:
                intensity_factor = 1.1 + (abs(0 - hour) / 12) * 0.2
            
            import random
            random.seed(int(time.time() / 300) + i)
            noise = (random.random() - 0.5) * 0.2
            
            intensity = base_intensity * intensity_factor * (1 + noise)
            
            forecast_data.append({
                'timestamp': future_time.isoformat(),
                'carbon_intensity': round(intensity, 1),
                'hour': hour,
                'is_optimal': intensity < base_intensity * 0.85
            })
        
        return forecast_data
    
    def get_available_regions(self) -> List[Dict]:
        return [
            {'code': 'US-CAL-CISO', 'name': 'California (CAISO)', 'country': 'USA'},
            {'code': 'US-MIDA-PJM', 'name': 'Mid-Atlantic (PJM)', 'country': 'USA'},
            {'code': 'US-TEX-ERCO', 'name': 'Texas (ERCOT)', 'country': 'USA'},
            {'code': 'US-NW-PACW', 'name': 'Pacific Northwest', 'country': 'USA'},
            {'code': 'US-NE-ISNE', 'name': 'New England (ISO-NE)', 'country': 'USA'},
            {'code': 'DE', 'name': 'Germany', 'country': 'Germany'},
            {'code': 'FR', 'name': 'France', 'country': 'France'},
            {'code': 'GB', 'name': 'United Kingdom', 'country': 'UK'},
            {'code': 'DK-DK1', 'name': 'Denmark (West)', 'country': 'Denmark'},
            {'code': 'NO', 'name': 'Norway', 'country': 'Norway'},
        ]
    
    def calculate_emissions(self, carbon_intensity: float, compute_hours: float, 
                          server_power_kw: float = 0.3) -> Dict:
        energy_kwh = server_power_kw * compute_hours
        
        emissions_kg = (carbon_intensity * energy_kwh) / 1000
        
        emissions_lbs = emissions_kg * 2.20462
        
        trees_needed = emissions_kg / 21
        
        car_miles = emissions_kg / 0.404
        
        return {
            'energy_kwh': round(energy_kwh, 3),
            'emissions_kg_co2': round(emissions_kg, 3),
            'emissions_lbs_co2': round(emissions_lbs, 3),
            'trees_to_offset': round(trees_needed, 2),
            'car_miles_equivalent': round(car_miles, 1)
        }
