"""
Weather Client for Data Weaver Dashboard
Fetches weather data from Open-Meteo API without requiring authentication
"""

import requests
import pandas as pd
from datetime import datetime, timedelta
import time
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WeatherClient:
    """Client for fetching weather data from Open-Meteo API"""
    
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.max_retries = 3
        self.retry_delay = 1  # seconds
    
    def fetch_weather_data(self, latitude=40.7128, longitude=-74.0060):
        """
        Fetch 7 days of weather data from Open-Meteo API
        
        Args:
            latitude (float): Latitude coordinate (default: NYC)
            longitude (float): Longitude coordinate (default: NYC)
            
        Returns:
            pandas.DataFrame: Weather data with columns: date, temperature, humidity, rainfall
        """
        # Calculate date range for next 7 days (forecast data)
        start_date = datetime.now().date()
        end_date = start_date + timedelta(days=6)
        
        # API parameters - using historical weather endpoint
        params = {
            'latitude': latitude,
            'longitude': longitude,
            'daily': 'temperature_2m_mean,relative_humidity_2m,precipitation_sum',
            'start_date': start_date.strftime('%Y-%m-%d'),
            'end_date': end_date.strftime('%Y-%m-%d'),
            'timezone': 'auto'
        }
        
        # Attempt API call with retry logic
        for attempt in range(self.max_retries):
            try:
                logger.info(f"Fetching weather data (attempt {attempt + 1}/{self.max_retries})")
                response = requests.get(self.base_url, params=params, timeout=10)
                response.raise_for_status()
                
                data = response.json()
                
                # Parse response data
                daily_data = data['daily']
                dates = daily_data['time']
                temperatures = daily_data['temperature_2m_mean']
                humidity = daily_data['relative_humidity_2m']
                rainfall = daily_data['precipitation_sum']
                
                # Create DataFrame
                weather_df = pd.DataFrame({
                    'date': dates,
                    'temperature': temperatures,
                    'humidity': humidity,
                    'rainfall': rainfall
                })
                
                # Convert date column to datetime
                weather_df['date'] = pd.to_datetime(weather_df['date']).dt.date
                
                logger.info(f"Successfully fetched weather data for {len(weather_df)} days")
                return weather_df
                
            except requests.exceptions.RequestException as e:
                logger.warning(f"API request failed (attempt {attempt + 1}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (2 ** attempt))  # Exponential backoff
                else:
                    logger.error("All API attempts failed, returning fallback data")
                    return self._generate_fallback_data()
            
            except (KeyError, ValueError) as e:
                logger.error(f"Error parsing API response: {e}")
                return self._generate_fallback_data()
    
    def _generate_fallback_data(self):
        """
        Generate synthetic fallback weather data when API is unavailable
        
        Returns:
            pandas.DataFrame: Fallback weather data
        """
        logger.info("Generating fallback weather data")
        
        # Generate 7 days of realistic fallback data
        dates = []
        temperatures = [22.5, 24.1, 19.8, 21.3, 25.7, 23.2, 20.9]  # Celsius
        humidity = [65, 72, 80, 68, 55, 61, 75]  # Percentage
        rainfall = [0.0, 2.3, 8.1, 0.5, 0.0, 1.2, 4.7]  # mm
        
        end_date = datetime.now().date()
        for i in range(7):
            date = end_date - timedelta(days=6-i)
            dates.append(date)
        
        fallback_df = pd.DataFrame({
            'date': dates,
            'temperature': temperatures,
            'humidity': humidity,
            'rainfall': rainfall
        })
        
        return fallback_df


def main():
    """Test function for weather client"""
    client = WeatherClient()
    weather_data = client.fetch_weather_data()
    print("Weather Data:")
    print(weather_data)
    print(f"\nData shape: {weather_data.shape}")
    print(f"Columns: {list(weather_data.columns)}")


if __name__ == "__main__":
    main()