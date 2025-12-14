"""
Data Generator for Data Weaver Dashboard
Generates synthetic music mood datasets with realistic patterns
"""

import pandas as pd
import random
from datetime import datetime, timedelta
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataGenerator:
    """Generator for synthetic music mood data"""
    
    def __init__(self, seed=42):
        """
        Initialize data generator with optional seed for reproducibility
        
        Args:
            seed (int): Random seed for consistent data generation
        """
        self.seed = seed
        random.seed(seed)
        
        # Define mood categories and their characteristics
        self.moods = {
            'happy': {'base_score': 7, 'variance': 2},
            'sad': {'base_score': 3, 'variance': 2},
            'energetic': {'base_score': 8, 'variance': 1.5},
            'calm': {'base_score': 5, 'variance': 2.5}
        }
    
    def generate_music_data(self, num_days=7, entries_per_day=6):
        """
        Generate synthetic music mood dataset
        
        Args:
            num_days (int): Number of days to generate data for
            entries_per_day (int): Average number of mood entries per day
            
        Returns:
            pandas.DataFrame: Music data with columns: date, mood, mood_score
        """
        logger.info(f"Generating music mood data for {num_days} days")
        
        # Calculate date range
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=num_days-1)
        
        music_data = []
        
        for day_offset in range(num_days):
            current_date = start_date + timedelta(days=day_offset)
            
            # Vary entries per day (4-8 entries)
            daily_entries = random.randint(
                max(1, entries_per_day - 2), 
                entries_per_day + 2
            )
            
            # Generate mood distribution for the day
            daily_moods = self._generate_daily_mood_distribution(daily_entries)
            
            for mood in daily_moods:
                mood_score = self._generate_mood_score(mood)
                
                music_data.append({
                    'date': current_date,
                    'mood': mood,
                    'mood_score': mood_score
                })
        
        # Create DataFrame
        music_df = pd.DataFrame(music_data)
        
        # Ensure we have 30-60 rows as specified
        if len(music_df) < 30:
            logger.warning(f"Generated only {len(music_df)} rows, extending dataset")
            music_df = self._extend_dataset(music_df, target_min=30)
        elif len(music_df) > 60:
            logger.info(f"Generated {len(music_df)} rows, trimming to 60")
            music_df = music_df.head(60)
        
        logger.info(f"Generated {len(music_df)} music mood entries")
        return music_df
    
    def _generate_daily_mood_distribution(self, num_entries):
        """
        Generate realistic mood distribution for a single day
        
        Args:
            num_entries (int): Number of mood entries for the day
            
        Returns:
            list: List of mood strings for the day
        """
        # Define mood probabilities (realistic distribution)
        mood_weights = {
            'happy': 0.35,
            'calm': 0.30,
            'energetic': 0.20,
            'sad': 0.15
        }
        
        moods = []
        mood_list = list(mood_weights.keys())
        weights = list(mood_weights.values())
        
        for _ in range(num_entries):
            mood = random.choices(mood_list, weights=weights)[0]
            moods.append(mood)
        
        return moods
    
    def _generate_mood_score(self, mood):
        """
        Generate realistic mood score based on mood category
        
        Args:
            mood (str): Mood category
            
        Returns:
            int: Mood score between 1-10
        """
        mood_config = self.moods[mood]
        base_score = mood_config['base_score']
        variance = mood_config['variance']
        
        # Generate score with normal distribution around base score
        score = random.gauss(base_score, variance)
        
        # Clamp to 1-10 range
        score = max(1, min(10, round(score)))
        
        return int(score)
    
    def _extend_dataset(self, df, target_min=30):
        """
        Extend dataset if it's too small by adding more entries
        
        Args:
            df (pandas.DataFrame): Original dataset
            target_min (int): Minimum number of rows required
            
        Returns:
            pandas.DataFrame: Extended dataset
        """
        current_size = len(df)
        needed_rows = target_min - current_size
        
        # Get the date range from existing data
        if not df.empty:
            last_date = df['date'].max()
        else:
            last_date = datetime.now().date()
        
        additional_data = []
        
        for i in range(needed_rows):
            # Add entries to existing dates or extend to new dates
            if i < needed_rows // 2 and not df.empty:
                # Add to existing dates
                date = random.choice(df['date'].unique())
            else:
                # Extend to new dates
                date = last_date + timedelta(days=(i // 6) + 1)
            
            mood = random.choice(list(self.moods.keys()))
            mood_score = self._generate_mood_score(mood)
            
            additional_data.append({
                'date': date,
                'mood': mood,
                'mood_score': mood_score
            })
        
        additional_df = pd.DataFrame(additional_data)
        extended_df = pd.concat([df, additional_df], ignore_index=True)
        
        return extended_df
    
    def generate_realistic_patterns(self):
        """
        Generate music data with realistic seasonal/weekly patterns
        
        Returns:
            pandas.DataFrame: Music data with realistic patterns
        """
        logger.info("Generating music data with realistic patterns")
        
        # Generate base dataset
        music_df = self.generate_music_data(num_days=10, entries_per_day=5)
        
        # Add some pattern-based adjustments
        for idx, row in music_df.iterrows():
            date = row['date']
            mood = row['mood']
            
            # Weekend effect: more energetic and happy music
            if date.weekday() >= 5:  # Saturday or Sunday
                if mood in ['energetic', 'happy']:
                    music_df.at[idx, 'mood_score'] = min(10, row['mood_score'] + 1)
            
            # Evening effect: more calm music (simulate evening listening)
            if random.random() < 0.3:  # 30% chance of evening listening
                if mood == 'calm':
                    music_df.at[idx, 'mood_score'] = min(10, row['mood_score'] + 1)
        
        return music_df


def main():
    """Test function for data generator"""
    generator = DataGenerator()
    
    # Generate standard dataset
    music_data = generator.generate_music_data()
    print("Music Mood Data:")
    print(music_data.head(10))
    print(f"\nData shape: {music_data.shape}")
    print(f"Columns: {list(music_data.columns)}")
    
    # Show mood distribution
    print(f"\nMood distribution:")
    print(music_data['mood'].value_counts())
    
    # Show mood score statistics
    print(f"\nMood score statistics:")
    print(music_data['mood_score'].describe())
    
    # Verify score range
    min_score = music_data['mood_score'].min()
    max_score = music_data['mood_score'].max()
    print(f"\nScore range: {min_score} - {max_score}")
    
    # Check for all required moods
    unique_moods = set(music_data['mood'].unique())
    required_moods = {'happy', 'sad', 'energetic', 'calm'}
    print(f"\nRequired moods present: {required_moods.issubset(unique_moods)}")
    print(f"Moods found: {unique_moods}")


if __name__ == "__main__":
    main()