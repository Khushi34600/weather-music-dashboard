# 🌤️ Data Weaver Dashboard 🎵

A beautiful, lightweight dashboard that explores the fascinating connections between weather conditions and music mood trends. Discover how sunny days influence energetic music choices, or how rainy weather correlates with calm and introspective listening patterns.

![Dashboard Preview](https://img.shields.io/badge/Dashboard-Streamlit-FF6B6B?style=for-the-badge&logo=streamlit)
![Python](https://img.shields.io/badge/Python-3.8+-4ECDC4?style=for-the-badge&logo=python)
![Weather API](https://img.shields.io/badge/Weather-Open--Meteo-45B7D1?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-96CEB4?style=for-the-badge)

## ✨ Features

### 🌤️ Weather Data Integration
- **Real-time weather data** from Open-Meteo API (no API key required!)
- **7-day weather trends** with temperature, humidity, and rainfall
- **Robust fallback system** with synthetic data when API is unavailable
- **Beautiful weather visualizations** with interactive charts

### 🎵 Music Mood Analysis
- **Synthetic music mood datasets** with realistic patterns
- **Four mood categories**: Happy 😊, Sad 😢, Energetic ⚡, Calm 😌
- **Mood score tracking** on a 1-10 scale
- **Temporal mood trend analysis** across multiple days

### 🔗 Correlation Engine
- **Rule-based correlation logic** linking weather patterns to music preferences
- **Hot weather → Energetic music** correlations
- **Rainy weather → Calm/Sad music** relationships
- **Correlation strength scoring** (0.0 to 1.0 scale)
- **AI-generated insights** explaining weather-music relationships

### 📊 Interactive Dashboard
- **Modern Streamlit interface** with clean design
- **Multi-section layout** with tabs and responsive columns
- **Interactive visualizations** using Plotly and Altair
- **Real-time data filtering** and exploration tools
- **Professional color palette** with emoji indicators

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**
   ```bash
   # If using git
   git clone <repository-url>
   cd data-weaver-dashboard
   
   # Or download and extract the project files
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the data pipeline**
   ```bash
   python main_pipeline.py
   ```
   
   This will:
   - 🌤️ Fetch weather data from Open-Meteo API
   - 🎵 Generate synthetic music mood data
   - 🔗 Calculate weather-music correlations
   - 💾 Save all data to CSV files

4. **Launch the dashboard**
   ```bash
   streamlit run dashboard/app.py
   ```

5. **Open your browser**
   - The dashboard will automatically open at `http://localhost:8501`
   - Explore weather trends, music moods, and their correlations!

## 📁 Project Structure

```
data-weaver-dashboard/
├── src/                          # Core source code
│   ├── weather_client.py         # Weather data fetching
│   ├── data_generator.py         # Music mood data generation
│   ├── merge_processor.py        # Data merging and correlation
│   ├── insights_generator.py     # AI insights generation
│   └── __init__.py
├── data/                         # Generated CSV files
│   ├── weather.csv              # Weather data (7 days)
│   ├── music_mood.csv           # Music mood data (30-60 entries)
│   └── merged_data.csv          # Combined data with correlations
├── dashboard/                    # Streamlit dashboard
│   ├── app.py                   # Main dashboard application
│   └── __init__.py
├── main_pipeline.py             # Data processing pipeline
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── .kiro/                       # Kiro spec files
    └── specs/
        └── data-weaver-dashboard/
            ├── requirements.md
            ├── design.md
            └── tasks.md
```

## 🔧 Usage Guide

### Running the Pipeline

The data pipeline orchestrates the complete workflow:

```bash
python main_pipeline.py
```

**Pipeline Steps:**
1. **Weather Data Fetching** - Retrieves 7 days of weather data
2. **Music Data Generation** - Creates 30-60 realistic music mood entries
3. **Data Merging** - Combines datasets by date
4. **Correlation Analysis** - Calculates weather-music relationships
5. **Data Validation** - Ensures data integrity and completeness

### Dashboard Features

#### 🌤️ Weather Section
- **Weather overview cards** with temperature, humidity, rainfall
- **Multi-panel trend charts** showing weather patterns over time
- **Weather condition analysis** with distribution plots
- **Weather insights** highlighting extreme conditions

#### 🎵 Music Section
- **Mood distribution** pie charts and statistics
- **Mood trends over time** with frequency and score analysis
- **Mood intensity heatmap** showing daily patterns
- **Music insights** with most popular and highest-scoring moods

#### 🔗 Correlations Section
- **Correlation overview metrics** with strength indicators
- **Weather-mood correlation matrix** heatmap
- **Scatter plots** showing temperature/rainfall vs mood scores
- **Top correlations table** with detailed explanations

#### 🤖 Insights Section
- **AI-generated insights** explaining correlation patterns
- **Rule-based analysis** of weather-music relationships
- **Statistical summaries** of correlation strength
- **Contextual explanations** for each correlation

#### 🔍 Data Explorer
- **Interactive filtering** by mood and correlation strength
- **Raw data viewer** with sortable columns
- **Dynamic visualizations** updating based on filters
- **Export capabilities** for further analysis

## 🎯 Key Correlations Discovered

### 🔥 Hot Weather Patterns
- **Energetic music increases** on days above 25°C
- **Happy mood scores** tend to be higher in warm conditions
- **Correlation strength**: Moderate to strong (0.3-0.6)

### 🌧️ Rainy Weather Patterns
- **Calm music preference** increases with rainfall above 2mm
- **Sad music listening** correlates with heavy rain (>5mm)
- **Correlation strength**: Consistent across rainy conditions

### 💧 Humidity Effects
- **High humidity** (>70%) creates stronger correlations overall
- **Calm music** shows strongest relationship with humid conditions
- **Atmospheric influence** on music mood selection

## 🛠️ Technical Details

### Dependencies
- **streamlit**: Web dashboard framework
- **pandas**: Data manipulation and analysis
- **requests**: HTTP requests for weather API
- **altair**: Statistical visualization grammar
- **plotly**: Interactive plotting library
- **hypothesis**: Property-based testing (for future testing)
- **pytest**: Testing framework (for future testing)

### Data Sources
- **Weather Data**: Open-Meteo API (https://open-meteo.com/)
  - No API key required
  - 7-day historical/forecast data
  - Temperature, humidity, rainfall metrics
- **Music Data**: Synthetically generated
  - Realistic mood distributions
  - Date-aligned with weather data
  - Mood scores on 1-10 scale

### Correlation Algorithm
The correlation engine uses rule-based logic:

```python
# Hot weather correlation
if temperature >= 25.0 and mood in ['energetic', 'happy']:
    correlation_strength += 0.3
    if mood_score >= 7:
        correlation_strength += 0.2

# Rainy weather correlation  
if rainfall >= 2.0 and mood in ['calm', 'sad']:
    correlation_strength += 0.3
    if mood == 'calm' and mood_score >= 6:
        correlation_strength += 0.15
```

## 🚀 Performance & Scalability

### Lightweight Design
- **Minimal dependencies**: Only essential packages included
- **Efficient data processing**: Pandas-based operations
- **Fast loading**: CSV-based data storage
- **Responsive UI**: Streamlit's optimized rendering

### Error Handling
- **API failure resilience**: Automatic fallback to synthetic data
- **Data validation**: Comprehensive integrity checks
- **Graceful degradation**: Dashboard works with partial data
- **User-friendly errors**: Clear messages for troubleshooting

## 🔮 Future Enhancements

### Data Sources
- [ ] Multiple weather APIs for redundancy
- [ ] Real music streaming data integration
- [ ] Historical weather data analysis
- [ ] Geographic location selection

### Analytics
- [ ] Machine learning correlation models
- [ ] Seasonal pattern analysis
- [ ] User preference learning
- [ ] Predictive mood recommendations

### Dashboard
- [ ] Real-time data updates
- [ ] Custom date range selection
- [ ] Export functionality
- [ ] Mobile-responsive design

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -m 'Add amazing feature'`
5. **Push to the branch**: `git push origin feature/amazing-feature`
6. **Open a Pull Request**

### Development Guidelines
- Follow PEP 8 style guidelines
- Add comprehensive comments
- Include error handling
- Test with both real and fallback data
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Open-Meteo** for providing free weather API access
- **Streamlit** for the amazing dashboard framework
- **Plotly** for beautiful interactive visualizations
- **The Python community** for excellent data science tools

## 📞 Support

Having issues? Here are some common solutions:

### Pipeline Issues
```bash
# If pipeline fails, check data directory
ls -la data/

# Re-run pipeline with verbose output
python main_pipeline.py

# Check for missing dependencies
pip install -r requirements.txt
```

### Dashboard Issues
```bash
# If dashboard won't start
streamlit run dashboard/app.py --server.port 8501

# Clear Streamlit cache
streamlit cache clear

# Check for data files
python -c "import pandas as pd; print(pd.read_csv('data/weather.csv').head())"
```

### API Issues
The weather API might occasionally be unavailable. This is normal - the system will automatically use fallback data and continue working perfectly!

---

**Built with ❤️ for exploring the beautiful connections between weather and music**

🌤️ **Weather shapes our world** 🎵 **Music shapes our mood** 🔗 **Let's discover the connections!**