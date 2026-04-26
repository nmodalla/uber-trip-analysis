"""
Uber Trip Analysis Module

This module provides comprehensive analysis tools for Uber trip data including:
- Data loading and preprocessing
- Exploratory data analysis
- Visualization and reporting
- Geographic analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import folium
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class UberTripAnalyzer:
    """
    Main class for Uber trip data analysis
    """
    
    def __init__(self, data_path: Optional[str] = None):
        """
        Initialize the analyzer
        
        Args:
            data_path: Path to the Uber trip data file
        """
        self.data_path = data_path
        self.data = None
        self.processed_data = None
        
    def load_data(self, file_path: str = None) -> pd.DataFrame:
        """
        Load Uber trip data from CSV file
        
        Args:
            file_path: Path to the CSV file
            
        Returns:
            Loaded DataFrame
        """
        if file_path is None:
            file_path = self.data_path
            
        if file_path is None:
            raise ValueError("No data file path provided")
            
        try:
            self.data = pd.read_csv(file_path)
            print(f"Data loaded successfully: {self.data.shape[0]} rows, {self.data.shape[1]} columns")
            return self.data
        except Exception as e:
            raise Exception(f"Error loading data: {str(e)}")
    
    def preprocess_data(self) -> pd.DataFrame:
        """
        Clean and preprocess the trip data
        
        Returns:
            Processed DataFrame
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_data() first.")
            
        df = self.data.copy()
        
        # Convert datetime columns
        datetime_cols = ['pickup_datetime', 'dropoff_datetime']
        for col in datetime_cols:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
        
        # Extract time features
        if 'pickup_datetime' in df.columns:
            df['pickup_hour'] = df['pickup_datetime'].dt.hour
            df['pickup_day_of_week'] = df['pickup_datetime'].dt.dayofweek
            df['pickup_month'] = df['pickup_datetime'].dt.month
            df['pickup_year'] = df['pickup_datetime'].dt.year
        
        # Calculate trip duration in minutes
        if 'pickup_datetime' in df.columns and 'dropoff_datetime' in df.columns:
            df['trip_duration_minutes'] = (df['dropoff_datetime'] - df['pickup_datetime']).dt.total_seconds() / 60
        
        # Calculate distance if coordinates are available
        if all(col in df.columns for col in ['pickup_latitude', 'pickup_longitude', 
                                            'dropoff_latitude', 'dropoff_longitude']):
            df['distance_km'] = self._calculate_haversine_distance(
                df['pickup_latitude'], df['pickup_longitude'],
                df['dropoff_latitude'], df['dropoff_longitude']
            )
        
        # Remove invalid trips
        if 'trip_duration_minutes' in df.columns:
            df = df[(df['trip_duration_minutes'] > 0) & (df['trip_duration_minutes'] < 300)]
        
        if 'distance_km' in df.columns:
            df = df[(df['distance_km'] > 0) & (df['distance_km'] < 200)]
        
        self.processed_data = df
        print(f"Data preprocessed: {df.shape[0]} rows remaining after cleaning")
        return df
    
    def _calculate_haversine_distance(self, lat1, lon1, lat2, lon2):
        """
        Calculate the great circle distance between two points on earth
        
        Args:
            lat1, lon1: Pickup coordinates
            lat2, lon2: Dropoff coordinates
            
        Returns:
            Distance in kilometers
        """
        R = 6371  # Earth radius in kilometers
        
        lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
        c = 2 * np.arcsin(np.sqrt(a))
        
        return R * c
    
    def basic_statistics(self) -> Dict:
        """
        Generate basic statistics for the trip data
        
        Returns:
            Dictionary containing key statistics
        """
        if self.processed_data is None:
            raise ValueError("No processed data available. Call preprocess_data() first.")
        
        df = self.processed_data
        stats = {}
        
        # Trip statistics
        if 'trip_duration_minutes' in df.columns:
            stats['avg_trip_duration'] = df['trip_duration_minutes'].mean()
            stats['median_trip_duration'] = df['trip_duration_minutes'].median()
            stats['total_trips'] = len(df)
        
        if 'distance_km' in df.columns:
            stats['avg_distance'] = df['distance_km'].mean()
            stats['median_distance'] = df['distance_km'].median()
            stats['total_distance'] = df['distance_km'].sum()
        
        if 'fare_amount' in df.columns:
            stats['avg_fare'] = df['fare_amount'].mean()
            stats['median_fare'] = df['fare_amount'].median()
            stats['total_revenue'] = df['fare_amount'].sum()
        
        return stats
    
    def hourly_analysis(self) -> Dict:
        """
        Analyze trip patterns by hour of day
        
        Returns:
            Dictionary containing hourly analysis results
        """
        if self.processed_data is None:
            raise ValueError("No processed data available. Call preprocess_data() first.")
        
        df = self.processed_data
        hourly_stats = {}
        
        if 'pickup_hour' in df.columns:
            hourly_trips = df.groupby('pickup_hour').size()
            hourly_stats['trips_by_hour'] = hourly_trips.to_dict()
            hourly_stats['peak_hour'] = hourly_trips.idxmax()
            hourly_stats['peak_hour_trips'] = hourly_trips.max()
            
            if 'fare_amount' in df.columns:
                hourly_revenue = df.groupby('pickup_hour')['fare_amount'].sum()
                hourly_stats['revenue_by_hour'] = hourly_revenue.to_dict()
        
        return hourly_stats
    
    def create_visualizations(self, output_dir: str = 'outputs'):
        """
        Create various visualizations for the trip data
        
        Args:
            output_dir: Directory to save visualization files
        """
        if self.processed_data is None:
            raise ValueError("No processed data available. Call preprocess_data() first.")
        
        df = self.processed_data
        
        # Set up the plotting style
        plt.style.use('seaborn-v0_8')
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Uber Trip Analysis Dashboard', fontsize=16, fontweight='bold')
        
        # 1. Trips by Hour
        if 'pickup_hour' in df.columns:
            hourly_trips = df.groupby('pickup_hour').size()
            axes[0, 0].bar(hourly_trips.index, hourly_trips.values, color='skyblue')
            axes[0, 0].set_title('Trips by Hour of Day')
            axes[0, 0].set_xlabel('Hour')
            axes[0, 0].set_ylabel('Number of Trips')
            axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Trip Duration Distribution
        if 'trip_duration_minutes' in df.columns:
            axes[0, 1].hist(df['trip_duration_minutes'], bins=50, color='lightgreen', alpha=0.7)
            axes[0, 1].set_title('Trip Duration Distribution')
            axes[0, 1].set_xlabel('Duration (minutes)')
            axes[0, 1].set_ylabel('Frequency')
            axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Distance Distribution
        if 'distance_km' in df.columns:
            axes[1, 0].hist(df['distance_km'], bins=50, color='orange', alpha=0.7)
            axes[1, 0].set_title('Trip Distance Distribution')
            axes[1, 0].set_xlabel('Distance (km)')
            axes[1, 0].set_ylabel('Frequency')
            axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Fare Amount Distribution
        if 'fare_amount' in df.columns:
            # Filter extreme values for better visualization
            fare_filtered = df[df['fare_amount'].between(0, 100)]
            axes[1, 1].hist(fare_filtered['fare_amount'], bins=50, color='purple', alpha=0.7)
            axes[1, 1].set_title('Fare Amount Distribution (0-$100)')
            axes[1, 1].set_xlabel('Fare Amount ($)')
            axes[1, 1].set_ylabel('Frequency')
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save the plot
        import os
        os.makedirs(output_dir, exist_ok=True)
        plt.savefig(f'{output_dir}/uber_analysis_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"Visualizations saved to {output_dir}/uber_analysis_dashboard.png")
    
    def generate_report(self, output_file: str = 'outputs/uber_trip_report.txt'):
        """
        Generate a comprehensive text report
        
        Args:
            output_file: Path to save the report
        """
        if self.processed_data is None:
            raise ValueError("No processed data available. Call preprocess_data() first.")
        
        stats = self.basic_statistics()
        hourly = self.hourly_analysis()
        
        report = f"""
UBER TRIP ANALYSIS REPORT
========================
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

OVERVIEW
--------
Total Trips: {stats.get('total_trips', 'N/A')}
Total Distance: {stats.get('total_distance', 'N/A'):.2f} km
Total Revenue: ${stats.get('total_revenue', 'N/A'):,.2f}

TRIP STATISTICS
---------------
Average Trip Duration: {stats.get('avg_trip_duration', 'N/A'):.2f} minutes
Median Trip Duration: {stats.get('median_trip_duration', 'N/A'):.2f} minutes
Average Distance: {stats.get('avg_distance', 'N/A'):.2f} km
Median Distance: {stats.get('median_distance', 'N/A'):.2f} km
Average Fare: ${stats.get('avg_fare', 'N/A'):.2f}
Median Fare: ${stats.get('median_fare', 'N/A'):.2f}

HOURLY ANALYSIS
---------------
Peak Hour: {hourly.get('peak_hour', 'N/A')}:00
Peak Hour Trips: {hourly.get('peak_hour_trips', 'N/A')}
"""
        
        import os
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        with open(output_file, 'w') as f:
            f.write(report)
        
        print(f"Report saved to {output_file}")
        return report

if __name__ == "__main__":
    # Example usage
    analyzer = UberTripAnalyzer()
    
    # Load and process data (uncomment when you have data)
    # analyzer.load_data('data/uber_trips.csv')
    # analyzer.preprocess_data()
    
    # Generate analysis
    # stats = analyzer.basic_statistics()
    # print("Basic Statistics:", stats)
    
    # Create visualizations
    # analyzer.create_visualizations()
    
    # Generate report
    # analyzer.generate_report()
    
    print("Uber Trip Analyzer initialized. Load data to begin analysis.")
