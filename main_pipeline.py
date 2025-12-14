"""
Main Pipeline for Data Weaver Dashboard
Orchestrates the complete data processing workflow:
1. Fetch weather data
2. Generate music mood data  
3. Merge and correlate data
4. Save results to CSV files
"""

import os
import sys
import logging
from datetime import datetime
import pandas as pd

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from weather_client import WeatherClient
from data_generator import DataGenerator
from merge_processor import MergeProcessor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DataPipeline:
    """Main data processing pipeline for the Data Weaver Dashboard"""
    
    def __init__(self, data_dir='data'):
        """
        Initialize the data pipeline
        
        Args:
            data_dir (str): Directory to save CSV files
        """
        self.data_dir = data_dir
        self.weather_client = WeatherClient()
        self.data_generator = DataGenerator()
        self.merge_processor = MergeProcessor()
        
        # Ensure data directory exists
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Define output file paths
        self.weather_csv = os.path.join(self.data_dir, 'weather.csv')
        self.music_csv = os.path.join(self.data_dir, 'music_mood.csv')
        self.merged_csv = os.path.join(self.data_dir, 'merged_data.csv')
        
    def run_pipeline(self):
        """
        Execute the complete data processing pipeline
        
        Returns:
            bool: True if pipeline completed successfully, False otherwise
        """
        logger.info("Starting Data Weaver Pipeline")
        
        try:
            # Step 1: Fetch weather data
            logger.info("Step 1: Fetching weather data...")
            weather_data = self._fetch_weather_data()
            if weather_data is None:
                logger.error("Failed to fetch weather data")
                return False
            
            # Step 2: Generate music mood data
            logger.info("Step 2: Generating music mood data...")
            music_data = self._generate_music_data()
            if music_data is None:
                logger.error("Failed to generate music data")
                return False
            
            # Step 3: Merge and correlate data
            logger.info("Step 3: Merging data and calculating correlations...")
            merged_data = self._merge_and_correlate(weather_data, music_data)
            if merged_data is None:
                logger.error("Failed to merge and correlate data")
                return False
            
            # Step 4: Save all results to CSV files
            logger.info("Step 4: Saving results to CSV files...")
            success = self._save_results(weather_data, music_data, merged_data)
            if not success:
                logger.error("Failed to save results")
                return False
            
            # Step 5: Generate and display summary
            self._display_pipeline_summary(weather_data, music_data, merged_data)
            
            logger.info("Data Weaver Pipeline completed successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Pipeline failed with error: {e}")
            return False
    
    def _fetch_weather_data(self):
        """
        Fetch weather data using WeatherClient
        
        Returns:
            pandas.DataFrame or None: Weather data or None if failed
        """
        try:
            weather_data = self.weather_client.fetch_weather_data()
            logger.info(f"Successfully fetched weather data: {len(weather_data)} records")
            return weather_data
        except Exception as e:
            logger.error(f"Error fetching weather data: {e}")
            return None
    
    def _generate_music_data(self):
        """
        Generate synthetic music mood data
        
        Returns:
            pandas.DataFrame or None: Music data or None if failed
        """
        try:
            music_data = self.data_generator.generate_music_data()
            logger.info(f"Successfully generated music data: {len(music_data)} records")
            return music_data
        except Exception as e:
            logger.error(f"Error generating music data: {e}")
            return None
    
    def _merge_and_correlate(self, weather_data, music_data):
        """
        Merge weather and music data and calculate correlations
        
        Args:
            weather_data (pandas.DataFrame): Weather dataset
            music_data (pandas.DataFrame): Music dataset
            
        Returns:
            pandas.DataFrame or None: Merged data or None if failed
        """
        try:
            merged_data = self.merge_processor.merge_and_correlate(weather_data, music_data)
            logger.info(f"Successfully merged data: {len(merged_data)} records")
            return merged_data
        except Exception as e:
            logger.error(f"Error merging data: {e}")
            return None
    
    def _save_results(self, weather_data, music_data, merged_data):
        """
        Save all datasets to CSV files in the data directory
        
        Args:
            weather_data (pandas.DataFrame): Weather dataset
            music_data (pandas.DataFrame): Music dataset
            merged_data (pandas.DataFrame): Merged dataset
            
        Returns:
            bool: True if all saves successful, False otherwise
        """
        try:
            # Save weather data
            weather_data.to_csv(self.weather_csv, index=False)
            logger.info(f"Saved weather data to {self.weather_csv}")
            
            # Save music data
            music_data.to_csv(self.music_csv, index=False)
            logger.info(f"Saved music data to {self.music_csv}")
            
            # Save merged data
            merged_data.to_csv(self.merged_csv, index=False)
            logger.info(f"Saved merged data to {self.merged_csv}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
            return False
    
    def _display_pipeline_summary(self, weather_data, music_data, merged_data):
        """
        Display summary of pipeline results
        
        Args:
            weather_data (pandas.DataFrame): Weather dataset
            music_data (pandas.DataFrame): Music dataset
            merged_data (pandas.DataFrame): Merged dataset
        """
        logger.info("=== PIPELINE SUMMARY ===")
        logger.info(f"Weather records: {len(weather_data)}")
        logger.info(f"Music records: {len(music_data)}")
        logger.info(f"Merged records: {len(merged_data)}")
        
        # Display correlation summary
        summary = self.merge_processor.get_correlation_summary(merged_data)
        logger.info(f"Average correlation: {summary['average_correlation']:.3f}")
        logger.info(f"Strong correlations: {summary['strong_correlations']}")
        
        # Display insights
        insights = self.merge_processor.generate_insights(merged_data)
        logger.info("Generated Insights:")
        for i, insight in enumerate(insights, 1):
            logger.info(f"  {i}. {insight}")
        
        # Display file locations
        logger.info("Output Files:")
        logger.info(f"  Weather data: {self.weather_csv}")
        logger.info(f"  Music data: {self.music_csv}")
        logger.info(f"  Merged data: {self.merged_csv}")
    
    def validate_data_integrity(self):
        """
        Validate that all saved CSV files exist and contain expected data
        
        Returns:
            bool: True if all validations pass, False otherwise
        """
        logger.info("Validating data integrity...")
        
        try:
            # Check if all files exist
            files_to_check = [self.weather_csv, self.music_csv, self.merged_csv]
            for file_path in files_to_check:
                if not os.path.exists(file_path):
                    logger.error(f"Missing file: {file_path}")
                    return False
            
            # Load and validate each file
            weather_df = pd.read_csv(self.weather_csv)
            music_df = pd.read_csv(self.music_csv)
            merged_df = pd.read_csv(self.merged_csv)
            
            # Validate weather data structure
            expected_weather_cols = ['date', 'temperature', 'humidity', 'rainfall']
            if not all(col in weather_df.columns for col in expected_weather_cols):
                logger.error("Weather data missing required columns")
                return False
            
            # Validate music data structure
            expected_music_cols = ['date', 'mood', 'mood_score']
            if not all(col in music_df.columns for col in expected_music_cols):
                logger.error("Music data missing required columns")
                return False
            
            # Validate merged data structure
            expected_merged_cols = expected_weather_cols + expected_music_cols + ['correlation_strength']
            if not all(col in merged_df.columns for col in expected_merged_cols):
                logger.error("Merged data missing required columns")
                return False
            
            # Validate data ranges
            if not (1 <= music_df['mood_score'].min() and music_df['mood_score'].max() <= 10):
                logger.error("Music mood scores outside valid range (1-10)")
                return False
            
            if not (0 <= merged_df['correlation_strength'].min() and merged_df['correlation_strength'].max() <= 1):
                logger.error("Correlation strength outside valid range (0-1)")
                return False
            
            logger.info("Data integrity validation passed!")
            return True
            
        except Exception as e:
            logger.error(f"Data integrity validation failed: {e}")
            return False


def main():
    """Main function to run the data pipeline"""
    print("Data Weaver Dashboard Pipeline")
    print("=" * 50)
    
    # Initialize and run pipeline
    pipeline = DataPipeline()
    
    # Run the complete pipeline
    success = pipeline.run_pipeline()
    
    if success:
        # Validate data integrity
        validation_success = pipeline.validate_data_integrity()
        
        if validation_success:
            print("\nPipeline completed successfully!")
            print("Data is ready for the dashboard!")
            print("\nNext steps:")
            print("1. Run the dashboard: streamlit run dashboard/app.py")
            print("2. View your weather-music correlations!")
        else:
            print("\nPipeline completed but data validation failed!")
            sys.exit(1)
    else:
        print("\nPipeline failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()