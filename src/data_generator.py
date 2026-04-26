"""
Sample Uber Trip Data Generator

This module generates realistic sample Uber trip data for testing and demonstration purposes.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from typing import Tuple

class UberDataGenerator:
    """
    Generate sample Uber trip data with realistic patterns
    """
    
    def __init__(self, seed: int = 42):
        """
        Initialize the data generator
        
        Args:
            seed: Random seed for reproducibility
        """
        np.random.seed(seed)
        random.seed(seed)
        
        # NYC area coordinates (approximate bounds)
        self.nyc_bounds = {
            'lat_min': 40.4774,
            'lat_max': 40.9176,
            'lon_min': -74.2591,
            'lon_max': -73.7004
        }
        
        # Popular NYC locations (lat, lon)
        self.popular_locations = [
            (40.7589, -73.9851),  # Times Square
            (40.7505, -73.9934),  # Empire State Building
            (40.6892, -74.0445),  # Statue of Liberty
            (40.7831, -73.9712),  # Central Park
            (40.7061, -73.9969),  # Brooklyn Bridge
            (40.7484, -73.9857),  # Grand Central
            (40.7614, -73.9776),  # MoMA
            (40.7282, -73.9942),  # Washington Square Park
            (40.7128, -74.0060),  # City Hall
            (40.7831, -73.9712),  # Upper East Side
        ]
    
    def generate_nyc_coordinate(self) -> Tuple[float, float]:
        """
        Generate a random coordinate within NYC bounds
        
        Returns:
            Tuple of (latitude, longitude)
        """
        lat = np.random.uniform(self.nyc_bounds['lat_min'], self.nyc_bounds['lat_max'])
        lon = np.random.uniform(self.nyc_bounds['lon_min'], self.nyc_bounds['lon_max'])
        return lat, lon
    
    def generate_popular_coordinate(self, probability: float = 0.3) -> Tuple[float, float]:
        """
        Generate coordinate, with higher probability near popular locations
        
        Args:
            probability: Chance of selecting a popular location
            
        Returns:
            Tuple of (latitude, longitude)
        """
        if np.random.random() < probability:
            # Select a popular location with some noise
            base_lat, base_lon = random.choice(self.popular_locations)
            lat = base_lat + np.random.normal(0, 0.005)
            lon = base_lon + np.random.normal(0, 0.005)
            return lat, lon
        else:
            return self.generate_nyc_coordinate()
    
    def calculate_fare(self, distance_km: float, duration_minutes: float, hour: int) -> float:
        """
        Calculate realistic fare based on distance, time, and demand
        
        Args:
            distance_km: Trip distance in kilometers
            duration_minutes: Trip duration in minutes
            hour: Hour of day (0-23)
            
        Returns:
            Fare amount in dollars
        """
        # Base fare
        base_fare = 3.00
        
        # Distance charge ($2.50 per mile ≈ $1.55 per km)
        distance_charge = distance_km * 1.55
        
        # Time charge ($0.35 per minute)
        time_charge = duration_minutes * 0.35
        
        # Surge pricing during peak hours
        surge_multiplier = 1.0
        if 7 <= hour <= 9 or 16 <= hour <= 19:  # Rush hours
            surge_multiplier = np.random.uniform(1.2, 2.5)
        elif 22 <= hour or hour <= 2:  # Late night
            surge_multiplier = np.random.uniform(1.1, 1.5)
        
        total_fare = (base_fare + distance_charge + time_charge) * surge_multiplier
        
        # Add some randomness
        total_fare += np.random.normal(0, 0.5)
        
        return max(total_fare, 3.00)  # Minimum fare
    
    def generate_trip_data(self, num_trips: int = 10000, 
                         start_date: str = '2024-01-01', 
                         end_date: str = '2024-01-31') -> pd.DataFrame:
        """
        Generate sample Uber trip data
        
        Args:
            num_trips: Number of trips to generate
            start_date: Start date for trip data
            end_date: End date for trip data
            
        Returns:
            DataFrame with trip data
        """
        trips = []
        
        start_dt = datetime.strptime(start_date, '%Y-%m-%d')
        end_dt = datetime.strptime(end_date, '%Y-%m-%d')
        
        for i in range(num_trips):
            # Generate random datetime within range
            random_days = np.random.randint(0, (end_dt - start_dt).days + 1)
            random_hours = np.random.uniform(0, 24)
            random_minutes = np.random.uniform(0, 60)
            
            pickup_time = start_dt + timedelta(days=random_days, 
                                              hours=random_hours, 
                                              minutes=random_minutes)
            
            # Generate coordinates
            pickup_lat, pickup_lon = self.generate_popular_coordinate()
            dropoff_lat, dropoff_lon = self.generate_popular_coordinate()
            
            # Calculate distance and duration
            distance_km = self._haversine_distance(pickup_lat, pickup_lon, 
                                                 dropoff_lat, dropoff_lon)
            
            # Duration based on distance and traffic conditions
            avg_speed = np.random.uniform(15, 35)  # km/h in NYC traffic
            duration_minutes = (distance_km / avg_speed) * 60
            
            # Add some randomness to duration
            duration_minutes *= np.random.uniform(0.8, 1.5)
            
            # Calculate fare
            fare = self.calculate_fare(distance_km, duration_minutes, pickup_time.hour)
            
            # Generate other trip details
            passenger_count = np.random.choice([1, 2, 3, 4, 5, 6], 
                                             p=[0.3, 0.35, 0.2, 0.1, 0.04, 0.01])
            
            trip_data = {
                'trip_id': f'TRIP_{i+1:06d}',
                'pickup_datetime': pickup_time,
                'dropoff_datetime': pickup_time + timedelta(minutes=duration_minutes),
                'pickup_longitude': pickup_lon,
                'pickup_latitude': pickup_lat,
                'dropoff_longitude': dropoff_lon,
                'dropoff_latitude': dropoff_lat,
                'passenger_count': passenger_count,
                'trip_distance': distance_km,
                'fare_amount': fare,
                'tip_amount': np.random.uniform(0, fare * 0.3) if fare > 10 else 0,
                'total_amount': fare + np.random.uniform(0, fare * 0.3),
                'payment_type': np.random.choice(['Credit Card', 'Cash', 'Digital'], 
                                               p=[0.7, 0.2, 0.1]),
                'rate_code': np.random.choice(['Standard', 'UberX', 'UberXL', 'UberBlack'], 
                                            p=[0.4, 0.35, 0.2, 0.05]),
                'store_and_fwd_flag': np.random.choice(['N', 'Y'], p=[0.95, 0.05])
            }
            
            trips.append(trip_data)
        
        df = pd.DataFrame(trips)
        
        # Sort by pickup datetime
        df = df.sort_values('pickup_datetime').reset_index(drop=True)
        
        print(f"Generated {len(df)} trip records from {start_date} to {end_date}")
        return df
    
    def _haversine_distance(self, lat1: float, lon1: float, 
                           lat2: float, lon2: float) -> float:
        """
        Calculate the great circle distance between two points on earth
        
        Args:
            lat1, lon1: First point coordinates
            lat2, lon2: Second point coordinates
            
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
    
    def save_data(self, df: pd.DataFrame, filename: str = 'data/sample_uber_trips.csv'):
        """
        Save generated data to CSV file
        
        Args:
            df: DataFrame to save
            filename: Output filename
        """
        df.to_csv(filename, index=False)
        print(f"Data saved to {filename}")

if __name__ == "__main__":
    # Generate sample data
    generator = UberDataGenerator(seed=42)
    
    # Generate 10,000 trips for January 2024
    sample_data = generator.generate_trip_data(
        num_trips=10000,
        start_date='2024-01-01',
        end_date='2024-01-31'
    )
    
    # Save the data
    generator.save_data(sample_data, '../data/sample_uber_trips.csv')
    
    print("\nSample data preview:")
    print(sample_data.head())
    print(f"\nData shape: {sample_data.shape}")
    print(f"Date range: {sample_data['pickup_datetime'].min()} to {sample_data['pickup_datetime'].max()}")
