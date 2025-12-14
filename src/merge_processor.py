"""
Merge Processor for Data Weaver Dashboard
Combines weather and music data and calculates correlations using rule-based logic
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, List, Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MergeProcessor:
    """Processor for merging weather and music data with correlation analysis"""
    
    def __init__(self):
        """Initialize merge processor with correlation rules"""
        
        # Define correlation rules for weather-mood relationships
        self.correlation_rules = {
            'hot_weather': {
                'temperature_threshold': 25.0,  # Celsius
                'preferred_moods': ['energetic', 'happy'],
                'mood_boost': 1.5
            },
            'rainy_weather': {
                'rainfall_threshold': 2.0,  # mm
                'preferred_moods': ['calm', 'sad'],
                'mood_boost': 1.2
            },
            'humid_weather': {
                'humidity_threshold': 70.0,  # percentage
                'preferred_moods': ['calm'],
                'mood_boost': 1.1
            },
            'cold_weather': {
                'temperature_threshold': 15.0,  # Celsius (below this)
                'preferred_moods': ['sad', 'calm'],
                'mood_boost': 1.3
            }
        }
    
    def merge_and_correlate(self, weather_df: pd.DataFrame, music_df: pd.DataFrame) -> pd.DataFrame:
        """
        Merge weather and music data by date and calculate correlations
        
        Args:
            weather_df (pd.DataFrame): Weather data with columns: date, temperature, humidity, rainfall
            music_df (pd.DataFrame): Music data with columns: date, mood, mood_score
            
        Returns:
            pd.DataFrame: Merged data with correlation indicators
        """
        logger.info("Starting data merge and correlation analysis")
        
        # Ensure date columns are in the same format
        weather_df = weather_df.copy()
        music_df = music_df.copy()
        
        # Convert dates to datetime if they aren't already
        if not pd.api.types.is_datetime64_any_dtype(weather_df['date']):
            weather_df['date'] = pd.to_datetime(weather_df['date']).dt.date
        if not pd.api.types.is_datetime64_any_dtype(music_df['date']):
            music_df['date'] = pd.to_datetime(music_df['date']).dt.date
        
        # Merge datasets on date
        merged_df = pd.merge(music_df, weather_df, on='date', how='inner')
        
        logger.info(f"Merged {len(merged_df)} records from {len(music_df)} music entries and {len(weather_df)} weather entries")
        
        # Calculate correlation strength for each record
        merged_df['correlation_strength'] = merged_df.apply(
            lambda row: self._calculate_correlation_strength(row), axis=1
        )
        
        # Add weather condition labels
        merged_df['weather_condition'] = merged_df.apply(
            lambda row: self._classify_weather_condition(row), axis=1
        )
        
        # Add correlation explanation
        merged_df['correlation_explanation'] = merged_df.apply(
            lambda row: self._generate_correlation_explanation(row), axis=1
        )
        
        # Sort by date for better readability
        merged_df = merged_df.sort_values('date').reset_index(drop=True)
        
        logger.info("Correlation analysis completed")
        return merged_df
    
    def _calculate_correlation_strength(self, row: pd.Series) -> float:
        """
        Calculate correlation strength between weather and mood for a single record
        
        Args:
            row (pd.Series): Single row with weather and mood data
            
        Returns:
            float: Correlation strength (0.0 to 1.0)
        """
        temperature = row['temperature']
        humidity = row['humidity']
        rainfall = row['rainfall']
        mood = row['mood']
        mood_score = row['mood_score']
        
        correlation_strength = 0.0
        
        # Hot weather correlation
        if temperature >= self.correlation_rules['hot_weather']['temperature_threshold']:
            if mood in self.correlation_rules['hot_weather']['preferred_moods']:
                correlation_strength += 0.3
                # Bonus for high mood scores with energetic/happy moods
                if mood_score >= 7:
                    correlation_strength += 0.2
        
        # Rainy weather correlation
        if rainfall >= self.correlation_rules['rainy_weather']['rainfall_threshold']:
            if mood in self.correlation_rules['rainy_weather']['preferred_moods']:
                correlation_strength += 0.3
                # Bonus for appropriate mood scores
                if mood == 'calm' and mood_score >= 6:
                    correlation_strength += 0.15
                elif mood == 'sad' and mood_score <= 5:
                    correlation_strength += 0.15
        
        # High humidity correlation
        if humidity >= self.correlation_rules['humid_weather']['humidity_threshold']:
            if mood in self.correlation_rules['humid_weather']['preferred_moods']:
                correlation_strength += 0.2
        
        # Cold weather correlation
        if temperature <= self.correlation_rules['cold_weather']['temperature_threshold']:
            if mood in self.correlation_rules['cold_weather']['preferred_moods']:
                correlation_strength += 0.25
        
        # Normalize to 0-1 range
        correlation_strength = min(1.0, correlation_strength)
        
        return round(correlation_strength, 3)
    
    def _classify_weather_condition(self, row: pd.Series) -> str:
        """
        Classify weather condition based on temperature, humidity, and rainfall
        
        Args:
            row (pd.Series): Single row with weather data
            
        Returns:
            str: Weather condition label
        """
        temperature = row['temperature']
        humidity = row['humidity']
        rainfall = row['rainfall']
        
        conditions = []
        
        # Temperature classification
        if temperature >= 25.0:
            conditions.append('hot')
        elif temperature <= 15.0:
            conditions.append('cold')
        else:
            conditions.append('mild')
        
        # Rainfall classification
        if rainfall >= 5.0:
            conditions.append('heavy_rain')
        elif rainfall >= 2.0:
            conditions.append('light_rain')
        elif rainfall > 0:
            conditions.append('drizzle')
        else:
            conditions.append('dry')
        
        # Humidity classification
        if humidity >= 80:
            conditions.append('very_humid')
        elif humidity >= 70:
            conditions.append('humid')
        
        return '_'.join(conditions)
    
    def _generate_correlation_explanation(self, row: pd.Series) -> str:
        """
        Generate human-readable explanation for the correlation
        
        Args:
            row (pd.Series): Single row with weather and mood data
            
        Returns:
            str: Correlation explanation
        """
        temperature = row['temperature']
        humidity = row['humidity']
        rainfall = row['rainfall']
        mood = row['mood']
        mood_score = row['mood_score']
        correlation_strength = row['correlation_strength']
        
        explanations = []
        
        # Hot weather explanations
        if temperature >= 25.0 and mood in ['energetic', 'happy']:
            explanations.append(f"Hot weather ({temperature:.1f}°C) correlates with {mood} mood")
        
        # Rainy weather explanations
        if rainfall >= 2.0 and mood in ['calm', 'sad']:
            explanations.append(f"Rainy conditions ({rainfall:.1f}mm) align with {mood} music preference")
        
        # Cold weather explanations
        if temperature <= 15.0 and mood in ['sad', 'calm']:
            explanations.append(f"Cool weather ({temperature:.1f}°C) matches {mood} listening patterns")
        
        # High humidity explanations
        if humidity >= 70 and mood == 'calm':
            explanations.append(f"High humidity ({humidity:.1f}%) supports calm music choice")
        
        # Default explanation if no specific correlations
        if not explanations:
            if correlation_strength > 0.1:
                explanations.append(f"Moderate weather-mood alignment for {mood} music")
            else:
                explanations.append(f"Weather conditions show minimal influence on {mood} music choice")
        
        return '; '.join(explanations)
    
    def get_correlation_summary(self, merged_df: pd.DataFrame) -> Dict:
        """
        Generate summary statistics for correlations
        
        Args:
            merged_df (pd.DataFrame): Merged dataset with correlations
            
        Returns:
            Dict: Summary statistics
        """
        summary = {
            'total_records': len(merged_df),
            'average_correlation': merged_df['correlation_strength'].mean(),
            'strong_correlations': len(merged_df[merged_df['correlation_strength'] >= 0.5]),
            'mood_weather_patterns': {},
            'weather_condition_distribution': merged_df['weather_condition'].value_counts().to_dict()
        }
        
        # Analyze mood-weather patterns
        for mood in merged_df['mood'].unique():
            mood_data = merged_df[merged_df['mood'] == mood]
            summary['mood_weather_patterns'][mood] = {
                'count': len(mood_data),
                'avg_correlation': mood_data['correlation_strength'].mean(),
                'avg_temperature': mood_data['temperature'].mean(),
                'avg_rainfall': mood_data['rainfall'].mean()
            }
        
        return summary
    
    def generate_insights(self, merged_df: pd.DataFrame) -> List[str]:
        """
        Generate AI-like insights from the correlation analysis
        
        Args:
            merged_df (pd.DataFrame): Merged dataset with correlations
            
        Returns:
            List[str]: List of insight strings
        """
        insights = []
        summary = self.get_correlation_summary(merged_df)
        
        # Overall correlation insight
        avg_correlation = summary['average_correlation']
        if avg_correlation >= 0.4:
            insights.append(f"Strong weather-music correlation detected (avg: {avg_correlation:.2f})")
        elif avg_correlation >= 0.2:
            insights.append(f"Moderate weather influence on music choices (avg: {avg_correlation:.2f})")
        else:
            insights.append(f"Subtle weather-music relationships observed (avg: {avg_correlation:.2f})")
        
        # Mood-specific insights
        mood_patterns = summary['mood_weather_patterns']
        
        # Find strongest mood correlations
        strongest_mood = max(mood_patterns.keys(), 
                           key=lambda m: mood_patterns[m]['avg_correlation'])
        insights.append(f"{strongest_mood.title()} music shows strongest weather correlation")
        
        # Temperature-based insights
        hot_days = merged_df[merged_df['temperature'] >= 25.0]
        if len(hot_days) > 0:
            popular_hot_mood = hot_days['mood'].mode().iloc[0] if len(hot_days['mood'].mode()) > 0 else 'energetic'
            insights.append(f"Hot days favor {popular_hot_mood} music preferences")
        
        # Rainfall-based insights
        rainy_days = merged_df[merged_df['rainfall'] >= 2.0]
        if len(rainy_days) > 0:
            popular_rain_mood = rainy_days['mood'].mode().iloc[0] if len(rainy_days['mood'].mode()) > 0 else 'calm'
            insights.append(f"Rainy weather increases {popular_rain_mood} music listening")
        
        # Strong correlation insight
        strong_correlations = summary['strong_correlations']
        total_records = summary['total_records']
        if strong_correlations > 0:
            percentage = (strong_correlations / total_records) * 100
            insights.append(f"{percentage:.1f}% of music choices show strong weather correlation")
        
        return insights


def main():
    """Test function for merge processor"""
    from weather_client import WeatherClient
    from data_generator import DataGenerator
    
    # Generate test data
    weather_client = WeatherClient()
    data_generator = DataGenerator()
    
    weather_data = weather_client.fetch_weather_data()
    music_data = data_generator.generate_music_data()
    
    print("Weather Data Sample:")
    print(weather_data.head())
    print(f"\nMusic Data Sample:")
    print(music_data.head())
    
    # Test merge processor
    processor = MergeProcessor()
    merged_data = processor.merge_and_correlate(weather_data, music_data)
    
    print(f"\nMerged Data Sample:")
    print(merged_data.head())
    print(f"\nMerged data shape: {merged_data.shape}")
    print(f"Columns: {list(merged_data.columns)}")
    
    # Show correlation summary
    summary = processor.get_correlation_summary(merged_data)
    print(f"\nCorrelation Summary:")
    for key, value in summary.items():
        if key != 'mood_weather_patterns':
            print(f"{key}: {value}")
    
    # Show insights
    insights = processor.generate_insights(merged_data)
    print(f"\nGenerated Insights:")
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}")


if __name__ == "__main__":
    main()