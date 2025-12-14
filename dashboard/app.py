"""
Data Weaver Dashboard - Streamlit Application
Beautiful dashboard showing weather-music mood correlations
"""

import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import sys
from datetime import datetime

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'src'))

try:
    from insights_generator import InsightsGenerator
except ImportError:
    # Fallback if insights generator not available
    InsightsGenerator = None

# Configure Streamlit page
st.set_page_config(
    page_title="🌤️ Data Weaver Dashboard 🎵",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1, #96CEB4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2E86AB;
        margin: 1rem 0;
        padding: 0.5rem;
        border-left: 4px solid #4ECDC4;
        background-color: #F8F9FA;
    }
    
    .metric-container {
        background-color: #FFFFFF;
        color: #2C3E50;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
        border: 1px solid #E8E8E8;
    }
    
    .metric-container h2 {
        color: #2E86AB;
        font-weight: bold;
        margin: 0.5rem 0;
    }
    
    .metric-container h3 {
        color: #34495E;
        font-weight: 600;
        margin: 0.3rem 0;
    }
    
    .metric-container p {
        color: #7F8C8D;
        font-size: 0.9rem;
        margin: 0.2rem 0;
    }
    
    .insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .weather-card {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .weather-card h2, .weather-card h3 {
        color: white;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        margin: 0.5rem 0;
    }
    
    .weather-card p {
        color: rgba(255,255,255,0.9);
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    .music-card {
        background: linear-gradient(135deg, #fd79a8 0%, #e84393 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .music-card h2, .music-card h3, .music-card h4 {
        color: white;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        margin: 0.5rem 0;
    }
    
    .music-card p {
        color: rgba(255,255,255,0.9);
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    /* Ensure all Streamlit metrics have good contrast */
    .metric-container .metric-value {
        color: #2E86AB !important;
        font-weight: bold;
    }
    
    .metric-container .metric-label {
        color: #34495E !important;
        font-weight: 600;
    }
    
    .metric-container .metric-delta {
        color: #7F8C8D !important;
    }
    
    /* Fix any remaining white text on white background issues */
    .stMetric > div {
        background-color: transparent;
    }
    
    .stMetric label {
        color: #34495E !important;
        font-weight: 600;
    }
    
    .stMetric [data-testid="metric-container"] > div {
        color: #2E86AB !important;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


class DataWeaver:
    """Main dashboard class for Data Weaver application"""
    
    def __init__(self):
        """Initialize dashboard with data loading"""
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        self.weather_data = None
        self.music_data = None
        self.merged_data = None
        self.insights_generator = InsightsGenerator() if InsightsGenerator else None
        
    def load_data(self):
        """Load all CSV data files"""
        try:
            # Load weather data
            weather_path = os.path.join(self.data_dir, 'weather.csv')
            if os.path.exists(weather_path):
                self.weather_data = pd.read_csv(weather_path)
                self.weather_data['date'] = pd.to_datetime(self.weather_data['date'])
            
            # Load music data
            music_path = os.path.join(self.data_dir, 'music_mood.csv')
            if os.path.exists(music_path):
                self.music_data = pd.read_csv(music_path)
                self.music_data['date'] = pd.to_datetime(self.music_data['date'])
            
            # Load merged data
            merged_path = os.path.join(self.data_dir, 'merged_data.csv')
            if os.path.exists(merged_path):
                self.merged_data = pd.read_csv(merged_path)
                self.merged_data['date'] = pd.to_datetime(self.merged_data['date'])
            
            return True
            
        except Exception as e:
            st.error(f"Error loading data: {e}")
            return False
    
    def render_header(self):
        """Render main dashboard header"""
        st.markdown('<h1 class="main-header">🌤️ Data Weaver Dashboard 🎵</h1>', unsafe_allow_html=True)
        
        st.markdown("""
        <div style="text-align: center; font-size: 1.2rem; color: #666; margin-bottom: 2rem;">
            Discover how weather conditions influence music mood trends
        </div>
        """, unsafe_allow_html=True)
    
    def render_overview_metrics(self):
        """Render overview metrics section"""
        if self.merged_data is None:
            st.warning("No data available. Please run the pipeline first: `python main_pipeline.py`")
            return
        
        st.markdown('<div class="section-header">📊 Overview Metrics</div>', unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="🌡️ Weather Records",
                value=len(self.weather_data) if self.weather_data is not None else 0
            )
        
        with col2:
            st.metric(
                label="🎵 Music Records",
                value=len(self.music_data) if self.music_data is not None else 0
            )
        
        with col3:
            avg_correlation = self.merged_data['correlation_strength'].mean()
            st.metric(
                label="🔗 Avg Correlation",
                value=f"{avg_correlation:.3f}"
            )
        
        with col4:
            strong_correlations = len(self.merged_data[self.merged_data['correlation_strength'] >= 0.5])
            st.metric(
                label="💪 Strong Correlations",
                value=strong_correlations
            )
    
    def render_weather_section(self):
        """Render weather trends visualization section"""
        if self.weather_data is None:
            return
        
        st.markdown('<div class="section-header">🌤️ Weather Trends</div>', unsafe_allow_html=True)
        
        # Weather summary cards
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_temp = self.weather_data['temperature'].mean()
            min_temp = self.weather_data['temperature'].min()
            max_temp = self.weather_data['temperature'].max()
            st.markdown(f"""
            <div class="weather-card">
                <h3>🌡️ Temperature</h3>
                <h2>{avg_temp:.1f}°C</h2>
                <p>Range: {min_temp:.1f}°C - {max_temp:.1f}°C</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            avg_humidity = self.weather_data['humidity'].mean()
            min_humidity = self.weather_data['humidity'].min()
            max_humidity = self.weather_data['humidity'].max()
            st.markdown(f"""
            <div class="weather-card">
                <h3>💧 Humidity</h3>
                <h2>{avg_humidity:.1f}%</h2>
                <p>Range: {min_humidity:.1f}% - {max_humidity:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            total_rainfall = self.weather_data['rainfall'].sum()
            max_rainfall = self.weather_data['rainfall'].max()
            rainy_days = len(self.weather_data[self.weather_data['rainfall'] > 0])
            st.markdown(f"""
            <div class="weather-card">
                <h3>🌧️ Rainfall</h3>
                <h2>{total_rainfall:.1f}mm</h2>
                <p>{rainy_days} rainy days (max: {max_rainfall:.1f}mm)</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Weather trend charts
        st.markdown("### 📈 Weather Trends Over Time")
        
        # Create subplots for weather metrics
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('🌡️ Temperature (°C)', '💧 Humidity (%)', '🌧️ Rainfall (mm)', '🌤️ Weather Summary'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"type": "table"}]]
        )
        
        # Temperature line chart
        fig.add_trace(
            go.Scatter(
                x=self.weather_data['date'],
                y=self.weather_data['temperature'],
                mode='lines+markers',
                name='Temperature',
                line=dict(color='#FF6B6B', width=3),
                marker=dict(size=8)
            ),
            row=1, col=1
        )
        
        # Humidity line chart
        fig.add_trace(
            go.Scatter(
                x=self.weather_data['date'],
                y=self.weather_data['humidity'],
                mode='lines+markers',
                name='Humidity',
                line=dict(color='#4ECDC4', width=3),
                marker=dict(size=8)
            ),
            row=1, col=2
        )
        
        # Rainfall bar chart
        fig.add_trace(
            go.Bar(
                x=self.weather_data['date'],
                y=self.weather_data['rainfall'],
                name='Rainfall',
                marker_color='#45B7D1',
                opacity=0.7
            ),
            row=2, col=1
        )
        
        # Weather summary table
        weather_summary = self.weather_data.describe().round(2)
        fig.add_trace(
            go.Table(
                header=dict(
                    values=['Metric'] + list(weather_summary.columns),
                    fill_color='#4ECDC4',
                    font=dict(color='white', size=12)
                ),
                cells=dict(
                    values=[list(weather_summary.index)] + [list(weather_summary[col]) for col in weather_summary.columns],
                    fill_color='#F8F9FA',
                    font=dict(color='#2C3E50', size=11)
                )
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            height=600,
            showlegend=False,
            title_text="Weather Patterns Analysis",
            title_x=0.5
        )
        
        st.plotly_chart(fig, width="stretch")
        
        # Weather condition analysis
        st.markdown("### 🌈 Weather Condition Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Temperature distribution
            fig_temp_dist = px.histogram(
                self.weather_data,
                x='temperature',
                title='🌡️ Temperature Distribution',
                nbins=5,
                color_discrete_sequence=['#4ECDC4']
            )
            fig_temp_dist.update_traces(
                marker=dict(line=dict(color='#2C3E50', width=1)),
                opacity=0.7
            )
            fig_temp_dist.update_layout(
                xaxis_title="Temperature (°C)",
                yaxis_title="Frequency"
            )
            st.plotly_chart(fig_temp_dist, width="stretch")
        
        with col2:
            # Humidity vs Rainfall scatter
            fig_scatter = px.scatter(
                self.weather_data,
                x='humidity',
                y='rainfall',
                size='temperature',
                title='💧 Humidity vs Rainfall (sized by temperature)',
                color='temperature',
                color_continuous_scale='RdYlBu_r'
            )
            fig_scatter.update_layout(
                xaxis_title="Humidity (%)",
                yaxis_title="Rainfall (mm)"
            )
            st.plotly_chart(fig_scatter, width="stretch")
        
        # Weather insights
        st.markdown("### 🔍 Weather Insights")
        
        # Calculate weather insights
        hottest_day = self.weather_data.loc[self.weather_data['temperature'].idxmax()]
        wettest_day = self.weather_data.loc[self.weather_data['rainfall'].idxmax()]
        most_humid_day = self.weather_data.loc[self.weather_data['humidity'].idxmax()]
        
        insight_col1, insight_col2, insight_col3 = st.columns(3)
        
        with insight_col1:
            st.info(f"""
            **🔥 Hottest Day**  
            {hottest_day['date'].strftime('%Y-%m-%d')}  
            Temperature: {hottest_day['temperature']:.1f}°C
            """)
        
        with insight_col2:
            st.info(f"""
            **🌧️ Wettest Day**  
            {wettest_day['date'].strftime('%Y-%m-%d')}  
            Rainfall: {wettest_day['rainfall']:.1f}mm
            """)
        
        with insight_col3:
            st.info(f"""
            **💧 Most Humid Day**  
            {most_humid_day['date'].strftime('%Y-%m-%d')}  
            Humidity: {most_humid_day['humidity']:.1f}%
            """)
    
    def render_music_section(self):
        """Render music mood trends section"""
        if self.music_data is None:
            return
        
        st.markdown('<div class="section-header">🎵 Music Mood Trends</div>', unsafe_allow_html=True)
        
        # Music overview metrics
        total_songs = len(self.music_data)
        avg_mood_score = self.music_data['mood_score'].mean()
        unique_moods = self.music_data['mood'].nunique()
        date_range = self.music_data['date'].nunique()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="music-card">
                <h3>🎵 Total Songs</h3>
                <h2>{total_songs}</h2>
                <p>Analyzed</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="music-card">
                <h3>📊 Avg Score</h3>
                <h2>{avg_mood_score:.1f}</h2>
                <p>Out of 10</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="music-card">
                <h3>🎭 Moods</h3>
                <h2>{unique_moods}</h2>
                <p>Categories</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="music-card">
                <h3>📅 Days</h3>
                <h2>{date_range}</h2>
                <p>Tracked</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Mood analysis charts
        st.markdown("### 🎭 Mood Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Mood distribution pie chart
            mood_counts = self.music_data['mood'].value_counts()
            fig_pie = px.pie(
                values=mood_counts.values,
                names=mood_counts.index,
                title="🎭 Mood Distribution",
                color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
            )
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_pie, width="stretch")
        
        with col2:
            # Mood score distribution by mood
            fig_box = px.box(
                self.music_data,
                x='mood',
                y='mood_score',
                title='📊 Mood Score Distribution by Category',
                color='mood',
                color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
            )
            fig_box.update_layout(
                xaxis_title="Mood Category",
                yaxis_title="Mood Score (1-10)"
            )
            st.plotly_chart(fig_box, width="stretch")
        
        # Mood trends over time
        st.markdown("### 📈 Mood Trends Over Time")
        
        # Daily mood analysis
        daily_mood_stats = self.music_data.groupby(['date', 'mood']).size().reset_index(name='count')
        daily_avg_scores = self.music_data.groupby(['date', 'mood'])['mood_score'].mean().reset_index()
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Mood count over time
            fig_line = px.line(
                daily_mood_stats,
                x='date',
                y='count',
                color='mood',
                title='🎵 Daily Mood Frequency',
                color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
            )
            fig_line.update_layout(
                xaxis_title="Date",
                yaxis_title="Number of Songs"
            )
            st.plotly_chart(fig_line, width="stretch")
        
        with col2:
            # Average mood scores over time
            fig_scores = px.line(
                daily_avg_scores,
                x='date',
                y='mood_score',
                color='mood',
                title='📊 Daily Average Mood Scores',
                color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
            )
            fig_scores.update_layout(
                xaxis_title="Date",
                yaxis_title="Average Mood Score"
            )
            st.plotly_chart(fig_scores, width="stretch")
        
        # Detailed mood statistics
        st.markdown("### 📊 Detailed Mood Statistics")
        
        mood_stats = self.music_data.groupby('mood')['mood_score'].agg([
            'count', 'mean', 'std', 'min', 'max'
        ]).round(2)
        
        # Emoji mapping for moods
        mood_emojis = {
            'happy': '😊',
            'sad': '😢',
            'energetic': '⚡',
            'calm': '😌'
        }
        
        # Create enhanced mood statistics cards
        cols = st.columns(len(mood_stats))
        
        for i, (mood, stats) in enumerate(mood_stats.iterrows()):
            with cols[i]:
                emoji = mood_emojis.get(mood, '🎵')
                
                st.markdown(f"""
                <div class="music-card">
                    <h3>{emoji} {mood.title()}</h3>
                    <p><strong>Count:</strong> {stats['count']}</p>
                    <p><strong>Avg Score:</strong> {stats['mean']:.1f}</p>
                    <p><strong>Range:</strong> {stats['min']:.0f} - {stats['max']:.0f}</p>
                    <p><strong>Std Dev:</strong> {stats['std']:.1f}</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Mood score heatmap
        st.markdown("### 🔥 Mood Intensity Heatmap")
        
        # Create pivot table for heatmap
        mood_pivot = self.music_data.pivot_table(
            values='mood_score',
            index='mood',
            columns=self.music_data['date'].dt.strftime('%m-%d'),
            aggfunc='mean'
        ).fillna(0)
        
        fig_heatmap = px.imshow(
            mood_pivot.values,
            labels=dict(x="Date", y="Mood", color="Avg Score"),
            x=mood_pivot.columns,
            y=mood_pivot.index,
            title="🔥 Daily Mood Intensity Heatmap",
            color_continuous_scale='RdYlBu_r'
        )
        fig_heatmap.update_layout(
            xaxis_title="Date",
            yaxis_title="Mood Category"
        )
        st.plotly_chart(fig_heatmap, width="stretch")
        
        # Music insights
        st.markdown("### 🔍 Music Insights")
        
        # Calculate music insights
        most_popular_mood = mood_counts.index[0]
        highest_scoring_mood = mood_stats['mean'].idxmax()
        most_consistent_mood = mood_stats['std'].idxmin()
        
        insight_col1, insight_col2, insight_col3 = st.columns(3)
        
        with insight_col1:
            emoji = mood_emojis.get(most_popular_mood, '🎵')
            st.success(f"""
            **{emoji} Most Popular Mood**  
            {most_popular_mood.title()}  
            {mood_counts[most_popular_mood]} songs ({mood_counts[most_popular_mood]/total_songs*100:.1f}%)
            """)
        
        with insight_col2:
            emoji = mood_emojis.get(highest_scoring_mood, '🎵')
            st.info(f"""
            **⭐ Highest Scoring Mood**  
            {highest_scoring_mood.title()}  
            Average Score: {mood_stats.loc[highest_scoring_mood, 'mean']:.1f}/10
            """)
        
        with insight_col3:
            emoji = mood_emojis.get(most_consistent_mood, '🎵')
            st.warning(f"""
            **🎯 Most Consistent Mood**  
            {most_consistent_mood.title()}  
            Std Dev: {mood_stats.loc[most_consistent_mood, 'std']:.1f}
            """)
    
    def render_correlation_section(self):
        """Render correlation analysis section"""
        if self.merged_data is None:
            return
        
        st.markdown('<div class="section-header">🔗 Weather-Music Correlations</div>', unsafe_allow_html=True)
        
        # Correlation overview metrics
        avg_correlation = self.merged_data['correlation_strength'].mean()
        max_correlation = self.merged_data['correlation_strength'].max()
        strong_correlations = len(self.merged_data[self.merged_data['correlation_strength'] >= 0.5])
        total_records = len(self.merged_data)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-container">
                <h3>📊 Avg Correlation</h3>
                <h2>{avg_correlation:.3f}</h2>
                <p>Overall Strength</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-container">
                <h3>⭐ Max Correlation</h3>
                <h2>{max_correlation:.3f}</h2>
                <p>Strongest Link</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-container">
                <h3>💪 Strong Links</h3>
                <h2>{strong_correlations}</h2>
                <p>≥ 0.5 Strength</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            percentage = (strong_correlations / total_records) * 100
            st.markdown(f"""
            <div class="metric-container">
                <h3>📈 Strong %</h3>
                <h2>{percentage:.1f}%</h2>
                <p>of Total</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Correlation analysis charts
        st.markdown("### 📊 Correlation Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Correlation strength distribution
            fig_hist = px.histogram(
                self.merged_data,
                x='correlation_strength',
                title="📊 Correlation Strength Distribution",
                nbins=20,
                color_discrete_sequence=['#4ECDC4']
            )
            fig_hist.update_layout(
                xaxis_title="Correlation Strength",
                yaxis_title="Frequency"
            )
            st.plotly_chart(fig_hist, width="stretch")
        
        with col2:
            # Correlation by mood
            mood_correlation = self.merged_data.groupby('mood')['correlation_strength'].mean().sort_values(ascending=False)
            
            fig_bar = px.bar(
                x=mood_correlation.index,
                y=mood_correlation.values,
                title="🎭 Average Correlation by Mood",
                color=mood_correlation.values,
                color_continuous_scale='Viridis'
            )
            fig_bar.update_layout(
                xaxis_title="Mood",
                yaxis_title="Average Correlation",
                showlegend=False
            )
            st.plotly_chart(fig_bar, width="stretch")
        
        # Weather-mood correlation matrix
        st.markdown("### 🌡️ Weather-Mood Correlation Matrix")
        
        # Create correlation matrix data
        weather_mood_corr = []
        weather_conditions = ['hot', 'cold', 'rainy', 'dry', 'humid']
        moods = self.merged_data['mood'].unique()
        
        for weather in weather_conditions:
            for mood in moods:
                if weather == 'hot':
                    subset = self.merged_data[self.merged_data['temperature'] >= 25.0]
                elif weather == 'cold':
                    subset = self.merged_data[self.merged_data['temperature'] <= 15.0]
                elif weather == 'rainy':
                    subset = self.merged_data[self.merged_data['rainfall'] >= 2.0]
                elif weather == 'dry':
                    subset = self.merged_data[self.merged_data['rainfall'] == 0.0]
                elif weather == 'humid':
                    subset = self.merged_data[self.merged_data['humidity'] >= 70.0]
                
                mood_subset = subset[subset['mood'] == mood]
                avg_correlation = mood_subset['correlation_strength'].mean() if len(mood_subset) > 0 else 0
                
                weather_mood_corr.append({
                    'weather': weather,
                    'mood': mood,
                    'correlation': avg_correlation
                })
        
        corr_df = pd.DataFrame(weather_mood_corr)
        corr_pivot = corr_df.pivot(index='weather', columns='mood', values='correlation').fillna(0)
        
        fig_heatmap = px.imshow(
            corr_pivot.values,
            labels=dict(x="Mood", y="Weather Condition", color="Correlation"),
            x=corr_pivot.columns,
            y=corr_pivot.index,
            title="🔥 Weather-Mood Correlation Heatmap",
            color_continuous_scale='RdYlBu_r'
        )
        st.plotly_chart(fig_heatmap, width="stretch")
        
        # Correlation scatter plots
        st.markdown("### 🔍 Detailed Correlation Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Temperature vs Mood Score
            fig_temp_mood = px.scatter(
                self.merged_data,
                x='temperature',
                y='mood_score',
                color='correlation_strength',
                size='correlation_strength',
                hover_data=['mood', 'date'],
                title='🌡️ Temperature vs Mood Score',
                color_continuous_scale='Viridis'
            )
            fig_temp_mood.update_layout(
                xaxis_title="Temperature (°C)",
                yaxis_title="Mood Score (1-10)"
            )
            st.plotly_chart(fig_temp_mood, width="stretch")
        
        with col2:
            # Rainfall vs Mood Score
            fig_rain_mood = px.scatter(
                self.merged_data,
                x='rainfall',
                y='mood_score',
                color='correlation_strength',
                size='correlation_strength',
                hover_data=['mood', 'date'],
                title='🌧️ Rainfall vs Mood Score',
                color_continuous_scale='Viridis'
            )
            fig_rain_mood.update_layout(
                xaxis_title="Rainfall (mm)",
                yaxis_title="Mood Score (1-10)"
            )
            st.plotly_chart(fig_rain_mood, width="stretch")
        
        # Correlation strength by weather conditions
        st.markdown("### 🌤️ Correlation by Weather Conditions")
        
        # Analyze correlation by weather condition categories
        weather_corr_analysis = []
        
        for _, row in self.merged_data.iterrows():
            temp = row['temperature']
            rainfall = row['rainfall']
            humidity = row['humidity']
            correlation = row['correlation_strength']
            
            # Categorize weather
            if temp >= 25.0:
                weather_cat = 'Hot (≥25°C)'
            elif temp <= 15.0:
                weather_cat = 'Cold (≤15°C)'
            else:
                weather_cat = 'Mild (15-25°C)'
            
            if rainfall >= 5.0:
                rain_cat = 'Heavy Rain (≥5mm)'
            elif rainfall >= 2.0:
                rain_cat = 'Light Rain (2-5mm)'
            elif rainfall > 0:
                rain_cat = 'Drizzle (0-2mm)'
            else:
                rain_cat = 'Dry (0mm)'
            
            weather_corr_analysis.append({
                'temperature_category': weather_cat,
                'rainfall_category': rain_cat,
                'correlation': correlation
            })
        
        weather_corr_df = pd.DataFrame(weather_corr_analysis)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Correlation by temperature category
            temp_corr = weather_corr_df.groupby('temperature_category')['correlation'].mean().sort_values(ascending=False)
            
            fig_temp_corr = px.bar(
                x=temp_corr.index,
                y=temp_corr.values,
                title='🌡️ Correlation by Temperature Category',
                color=temp_corr.values,
                color_continuous_scale='RdYlBu_r'
            )
            fig_temp_corr.update_layout(
                xaxis_title="Temperature Category",
                yaxis_title="Average Correlation",
                showlegend=False
            )
            st.plotly_chart(fig_temp_corr, width="stretch")
        
        with col2:
            # Correlation by rainfall category
            rain_corr = weather_corr_df.groupby('rainfall_category')['correlation'].mean().sort_values(ascending=False)
            
            fig_rain_corr = px.bar(
                x=rain_corr.index,
                y=rain_corr.values,
                title='🌧️ Correlation by Rainfall Category',
                color=rain_corr.values,
                color_continuous_scale='Blues'
            )
            fig_rain_corr.update_layout(
                xaxis_title="Rainfall Category",
                yaxis_title="Average Correlation",
                showlegend=False
            )
            st.plotly_chart(fig_rain_corr, width="stretch")
        
        # Top correlations table
        st.markdown("### 🏆 Top Correlations")
        
        # Get top 10 strongest correlations
        top_correlations = self.merged_data.nlargest(10, 'correlation_strength')[
            ['date', 'mood', 'mood_score', 'temperature', 'humidity', 'rainfall', 'correlation_strength', 'correlation_explanation']
        ].round(3)
        
        st.dataframe(
            top_correlations,
            width="stretch",
            column_config={
                "date": "Date",
                "mood": "Mood",
                "mood_score": "Score",
                "temperature": "Temp (°C)",
                "humidity": "Humidity (%)",
                "rainfall": "Rain (mm)",
                "correlation_strength": "Correlation",
                "correlation_explanation": "Explanation"
            }
        )
    
    def render_insights_section(self):
        """Render AI-generated insights section"""
        if self.merged_data is None or self.insights_generator is None:
            return
        
        st.markdown('<div class="section-header">🤖 AI-Generated Insights</div>', unsafe_allow_html=True)
        
        # Generate insights
        insights = self.insights_generator.generate_insights(self.merged_data)
        
        # Display insights in styled boxes
        for i, insight in enumerate(insights):
            st.markdown(f"""
            <div class="insight-box">
                <strong>💡 Insight {i+1}:</strong> {insight}
            </div>
            """, unsafe_allow_html=True)
    
    def render_data_explorer(self):
        """Render interactive data explorer"""
        if self.merged_data is None:
            return
        
        st.markdown('<div class="section-header">🔍 Data Explorer</div>', unsafe_allow_html=True)
        
        # Filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            selected_moods = st.multiselect(
                "Select Moods",
                options=self.merged_data['mood'].unique(),
                default=self.merged_data['mood'].unique()
            )
        
        with col2:
            min_correlation = st.slider(
                "Minimum Correlation",
                min_value=0.0,
                max_value=1.0,
                value=0.0,
                step=0.1
            )
        
        with col3:
            show_raw_data = st.checkbox("Show Raw Data", value=False)
        
        # Filter data
        filtered_data = self.merged_data[
            (self.merged_data['mood'].isin(selected_moods)) &
            (self.merged_data['correlation_strength'] >= min_correlation)
        ]
        
        # Display filtered results
        st.write(f"📊 Showing {len(filtered_data)} records")
        
        if show_raw_data:
            st.dataframe(filtered_data, width="stretch")
        
        # Scatter plot of temperature vs mood score colored by correlation
        if len(filtered_data) > 0:
            fig_scatter = px.scatter(
                filtered_data,
                x='temperature',
                y='mood_score',
                color='correlation_strength',
                size='correlation_strength',
                hover_data=['mood', 'rainfall', 'humidity'],
                title="🌡️ Temperature vs Mood Score (sized by correlation)",
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig_scatter, width="stretch")
    
    def run(self):
        """Run the main dashboard application"""
        # Load data
        if not self.load_data():
            st.error("Failed to load data. Please run the pipeline first: `python main_pipeline.py`")
            return
        
        # Render dashboard sections
        self.render_header()
        self.render_overview_metrics()
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🌤️ Weather", "🎵 Music", "🔗 Correlations", "🤖 Insights", "🔍 Explorer"
        ])
        
        with tab1:
            self.render_weather_section()
        
        with tab2:
            self.render_music_section()
        
        with tab3:
            self.render_correlation_section()
        
        with tab4:
            self.render_insights_section()
        
        with tab5:
            self.render_data_explorer()
        
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; color: #666; margin-top: 2rem;">
            🌤️ Data Weaver Dashboard - Connecting Weather & Music 🎵<br>
            Built with Streamlit, Plotly, and ❤️
        </div>
        """, unsafe_allow_html=True)


def main():
    """Main function to run the Streamlit dashboard"""
    dashboard = DataWeaver()
    dashboard.run()


if __name__ == "__main__":
    main()