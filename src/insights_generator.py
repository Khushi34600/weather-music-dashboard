"""
Insights Generator for Data Weaver Dashboard
Generates AI-like insights and explanations for weather-music correlations
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InsightsGenerator:
    """Generator for AI-like insights about weather-music correlations"""
    
    def __init__(self):
        """Initialize insights generator with analysis templates"""
        
        # Define insight templates for different correlation patterns
        self.insight_templates = {
            'strong_correlation': [
                "Strong weather influence detected: {pattern}",
                "Weather patterns significantly impact music choices: {pattern}",
                "Clear correlation found: {pattern}"
            ],
            'moderate_correlation': [
                "Moderate weather-music relationship: {pattern}",
                "Weather shows noticeable influence: {pattern}",
                "Interesting correlation observed: {pattern}"
            ],
            'weak_correlation': [
                "Subtle weather influence: {pattern}",
                "Minimal but measurable correlation: {pattern}",
                "Weak weather-music relationship: {pattern}"
            ],
            'mood_specific': [
                "{mood} music preferences align with {weather_condition}",
                "{weather_condition} weather correlates with {mood} listening patterns",
                "Users prefer {mood} music during {weather_condition} conditions"
            ],
            'temperature_based': [
                "Temperature drives music mood selection",
                "Thermal comfort influences musical preferences",
                "Hot/cold weather creates distinct listening patterns"
            ],
            'precipitation_based': [
                "Rainfall patterns influence music mood choices",
                "Precipitation creates atmospheric music preferences",
                "Rainy weather shifts musical emotional preferences"
            ]
        }
        
        # Define weather condition descriptions
        self.weather_descriptions = {
            'hot': 'hot weather (>25°C)',
            'cold': 'cold weather (<15°C)',
            'mild': 'mild temperatures',
            'rainy': 'rainy conditions',
            'dry': 'dry weather',
            'humid': 'high humidity',
            'very_humid': 'very humid conditions'
        }
    
    def generate_insights(self, merged_df: pd.DataFrame) -> List[str]:
        """
        Generate comprehensive insights from correlation analysis
        
        Args:
            merged_df (pd.DataFrame): Merged dataset with correlations
            
        Returns:
            List[str]: List of insight strings
        """
        logger.info("Generating correlation insights")
        
        insights = []
        
        # Generate overall correlation insights
        insights.extend(self._analyze_overall_correlations(merged_df))
        
        # Generate mood-specific insights
        insights.extend(self._analyze_mood_patterns(merged_df))
        
        # Generate weather-specific insights
        insights.extend(self._analyze_weather_patterns(merged_df))
        
        # Generate temporal insights
        insights.extend(self._analyze_temporal_patterns(merged_df))
        
        # Generate statistical insights
        insights.extend(self._analyze_statistical_patterns(merged_df))
        
        logger.info(f"Generated {len(insights)} insights")
        return insights
    
    def _analyze_overall_correlations(self, df: pd.DataFrame) -> List[str]:
        """Analyze overall correlation strength and patterns"""
        insights = []
        
        avg_correlation = df['correlation_strength'].mean()
        strong_correlations = len(df[df['correlation_strength'] >= 0.5])
        total_records = len(df)
        
        # Overall correlation strength
        if avg_correlation >= 0.4:
            insights.append(f"Strong weather-music correlation detected (avg: {avg_correlation:.2f})")
        elif avg_correlation >= 0.2:
            insights.append(f"Moderate weather influence on music choices (avg: {avg_correlation:.2f})")
        else:
            insights.append(f"Subtle weather-music relationships observed (avg: {avg_correlation:.2f})")
        
        # Strong correlation percentage
        if strong_correlations > 0:
            percentage = (strong_correlations / total_records) * 100
            insights.append(f"{percentage:.1f}% of music choices show strong weather correlation")
        
        return insights
    
    def _analyze_mood_patterns(self, df: pd.DataFrame) -> List[str]:
        """Analyze mood-specific correlation patterns"""
        insights = []
        
        # Calculate average correlation by mood
        mood_correlations = df.groupby('mood')['correlation_strength'].agg(['mean', 'count']).round(3)
        
        # Find strongest mood correlation
        if len(mood_correlations) > 0:
            strongest_mood = mood_correlations['mean'].idxmax()
            strongest_correlation = mood_correlations.loc[strongest_mood, 'mean']
            insights.append(f"{strongest_mood.title()} music shows strongest weather correlation ({strongest_correlation:.2f})")
        
        # Analyze specific mood-weather relationships
        for mood in df['mood'].unique():
            mood_data = df[df['mood'] == mood]
            
            # Find dominant weather conditions for this mood
            weather_conditions = mood_data['weather_condition'].value_counts()
            if len(weather_conditions) > 0:
                dominant_weather = weather_conditions.index[0]
                count = weather_conditions.iloc[0]
                
                if count >= 3:  # Only report if significant sample size
                    insights.append(f"{mood.title()} music is most common during {self._format_weather_condition(dominant_weather)}")
        
        return insights
    
    def _analyze_weather_patterns(self, df: pd.DataFrame) -> List[str]:
        """Analyze weather-specific correlation patterns"""
        insights = []
        
        # Temperature-based insights
        hot_days = df[df['temperature'] >= 25.0]
        cold_days = df[df['temperature'] <= 15.0]
        
        if len(hot_days) > 0:
            popular_hot_mood = hot_days['mood'].mode()
            if len(popular_hot_mood) > 0:
                insights.append(f"Hot days favor {popular_hot_mood.iloc[0]} music preferences")
        
        if len(cold_days) > 0:
            popular_cold_mood = cold_days['mood'].mode()
            if len(popular_cold_mood) > 0:
                insights.append(f"Cold weather increases {popular_cold_mood.iloc[0]} music listening")
        
        # Precipitation-based insights
        rainy_days = df[df['rainfall'] >= 2.0]
        dry_days = df[df['rainfall'] == 0.0]
        
        if len(rainy_days) > 0:
            popular_rain_mood = rainy_days['mood'].mode()
            if len(popular_rain_mood) > 0:
                insights.append(f"Rainy weather increases {popular_rain_mood.iloc[0]} music listening")
        
        if len(dry_days) > 0:
            popular_dry_mood = dry_days['mood'].mode()
            if len(popular_dry_mood) > 0:
                insights.append(f"Dry conditions favor {popular_dry_mood.iloc[0]} music choices")
        
        # Humidity-based insights
        humid_days = df[df['humidity'] >= 70]
        if len(humid_days) > 0:
            humid_correlation = humid_days['correlation_strength'].mean()
            if humid_correlation > 0.2:
                insights.append(f"High humidity creates stronger music-weather correlations ({humid_correlation:.2f})")
        
        return insights
    
    def _analyze_temporal_patterns(self, df: pd.DataFrame) -> List[str]:
        """Analyze temporal patterns in correlations"""
        insights = []
        
        # Analyze by date if multiple dates present
        if df['date'].nunique() > 1:
            daily_correlations = df.groupby('date')['correlation_strength'].mean()
            
            # Find day with strongest correlations
            strongest_day = daily_correlations.idxmax()
            strongest_correlation = daily_correlations.max()
            
            if strongest_correlation > 0.3:
                insights.append(f"Strongest weather-music correlation occurred on {strongest_day} ({strongest_correlation:.2f})")
            
            # Analyze correlation trends
            correlation_trend = daily_correlations.diff().mean()
            if abs(correlation_trend) > 0.05:
                trend_direction = "increasing" if correlation_trend > 0 else "decreasing"
                insights.append(f"Weather influence on music shows {trend_direction} trend over time")
        
        return insights
    
    def _analyze_statistical_patterns(self, df: pd.DataFrame) -> List[str]:
        """Analyze statistical patterns and outliers"""
        insights = []
        
        # Analyze mood score distributions by weather
        for weather_type in ['hot', 'cold', 'rainy']:
            if weather_type == 'hot':
                subset = df[df['temperature'] >= 25.0]
            elif weather_type == 'cold':
                subset = df[df['temperature'] <= 15.0]
            elif weather_type == 'rainy':
                subset = df[df['rainfall'] >= 2.0]
            
            if len(subset) > 0:
                avg_mood_score = subset['mood_score'].mean()
                overall_avg = df['mood_score'].mean()
                
                if abs(avg_mood_score - overall_avg) > 1.0:
                    direction = "higher" if avg_mood_score > overall_avg else "lower"
                    insights.append(f"{weather_type.title()} weather correlates with {direction} mood intensity ({avg_mood_score:.1f} vs {overall_avg:.1f})")
        
        # Analyze correlation variance
        correlation_std = df['correlation_strength'].std()
        if correlation_std > 0.2:
            insights.append("High variability in weather-music correlations suggests complex relationship patterns")
        elif correlation_std < 0.1:
            insights.append("Consistent weather-music correlation patterns across all conditions")
        
        return insights
    
    def _format_weather_condition(self, weather_condition: str) -> str:
        """Format weather condition string for human readability"""
        # Split compound weather conditions
        parts = weather_condition.split('_')
        
        formatted_parts = []
        for part in parts:
            if part in self.weather_descriptions:
                formatted_parts.append(self.weather_descriptions[part])
            else:
                formatted_parts.append(part.replace('_', ' '))
        
        return ', '.join(formatted_parts)
    
    def generate_correlation_explanations(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generate detailed explanations for each correlation
        
        Args:
            df (pd.DataFrame): Merged dataset
            
        Returns:
            pd.DataFrame: Dataset with enhanced explanations
        """
        df = df.copy()
        
        enhanced_explanations = []
        
        for _, row in df.iterrows():
            explanation = self._generate_detailed_explanation(row)
            enhanced_explanations.append(explanation)
        
        df['detailed_explanation'] = enhanced_explanations
        return df
    
    def _generate_detailed_explanation(self, row: pd.Series) -> str:
        """Generate detailed explanation for a single correlation"""
        temperature = row['temperature']
        humidity = row['humidity']
        rainfall = row['rainfall']
        mood = row['mood']
        mood_score = row['mood_score']
        correlation_strength = row['correlation_strength']
        
        explanations = []
        
        # Temperature explanations
        if temperature >= 25.0:
            if mood in ['energetic', 'happy'] and mood_score >= 7:
                explanations.append(f"Hot weather ({temperature:.1f}°C) strongly supports high-energy {mood} music (score: {mood_score})")
            elif mood in ['energetic', 'happy']:
                explanations.append(f"Hot weather ({temperature:.1f}°C) aligns with {mood} music preference")
            else:
                explanations.append(f"Hot weather ({temperature:.1f}°C) creates unexpected {mood} music choice")
        
        elif temperature <= 15.0:
            if mood in ['sad', 'calm']:
                explanations.append(f"Cool weather ({temperature:.1f}°C) naturally complements {mood} music")
            else:
                explanations.append(f"Cool weather ({temperature:.1f}°C) contrasts with {mood} music selection")
        
        # Precipitation explanations
        if rainfall >= 5.0:
            if mood in ['calm', 'sad']:
                explanations.append(f"Heavy rain ({rainfall:.1f}mm) creates perfect atmosphere for {mood} music")
            else:
                explanations.append(f"Heavy rain ({rainfall:.1f}mm) provides interesting contrast to {mood} music")
        
        elif rainfall >= 2.0:
            if mood in ['calm', 'sad']:
                explanations.append(f"Light rain ({rainfall:.1f}mm) enhances {mood} listening experience")
            else:
                explanations.append(f"Rainy conditions ({rainfall:.1f}mm) create unique backdrop for {mood} music")
        
        # Humidity explanations
        if humidity >= 80:
            explanations.append(f"Very humid conditions ({humidity:.1f}%) influence atmospheric music preferences")
        elif humidity >= 70:
            explanations.append(f"High humidity ({humidity:.1f}%) adds to the {mood} music ambiance")
        
        # Correlation strength context
        if correlation_strength >= 0.5:
            explanations.append("Strong weather-music alignment detected")
        elif correlation_strength >= 0.3:
            explanations.append("Moderate weather influence on music choice")
        elif correlation_strength > 0:
            explanations.append("Subtle weather-music relationship present")
        else:
            explanations.append("Weather conditions show minimal influence on music selection")
        
        return '; '.join(explanations) if explanations else f"Standard {mood} music choice with minimal weather influence"


def main():
    """Test function for insights generator"""
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    
    from weather_client import WeatherClient
    from data_generator import DataGenerator
    from merge_processor import MergeProcessor
    
    # Generate test data
    weather_client = WeatherClient()
    data_generator = DataGenerator()
    merge_processor = MergeProcessor()
    
    weather_data = weather_client.fetch_weather_data()
    music_data = data_generator.generate_music_data()
    merged_data = merge_processor.merge_and_correlate(weather_data, music_data)
    
    # Test insights generator
    insights_generator = InsightsGenerator()
    
    print("Testing Insights Generator:")
    print("=" * 40)
    
    # Generate insights
    insights = insights_generator.generate_insights(merged_data)
    print(f"\nGenerated {len(insights)} insights:")
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}")
    
    # Generate enhanced explanations
    enhanced_data = insights_generator.generate_correlation_explanations(merged_data)
    print(f"\nSample enhanced explanations:")
    for i in range(min(3, len(enhanced_data))):
        row = enhanced_data.iloc[i]
        print(f"\nRecord {i+1}:")
        print(f"  Weather: {row['temperature']:.1f}°C, {row['humidity']:.1f}% humidity, {row['rainfall']:.1f}mm rain")
        print(f"  Music: {row['mood']} (score: {row['mood_score']})")
        print(f"  Explanation: {row['detailed_explanation']}")


if __name__ == "__main__":
    main()