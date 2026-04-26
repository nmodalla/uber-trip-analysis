"""
Example Usage Script for Uber Trip Analysis

This script demonstrates how to use the Uber Trip Analysis tools
with sample data generation and comprehensive analysis.
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_generator import UberDataGenerator
from uber_analysis import UberTripAnalyzer

def main():
    """Main example usage function"""
    
    print("=" * 60)
    print("UBER TRIP ANALYSIS - EXAMPLE USAGE")
    print("=" * 60)
    
    # Step 1: Generate sample data
    print("\n1. Generating sample Uber trip data...")
    generator = UberDataGenerator(seed=42)
    
    # Generate 5,000 sample trips for January 2024
    sample_data = generator.generate_trip_data(
        num_trips=5000,
        start_date='2024-01-01',
        end_date='2024-01-31'
    )
    
    # Save the data
    data_path = 'data/sample_uber_trips.csv'
    generator.save_data(sample_data, data_path)
    
    print(f"✓ Generated {len(sample_data)} trip records")
    print(f"✓ Data saved to {data_path}")
    
    # Step 2: Analyze the data
    print("\n2. Analyzing trip data...")
    analyzer = UberTripAnalyzer()
    
    # Load and preprocess data
    analyzer.load_data(data_path)
    analyzer.preprocess_data()
    
    print("✓ Data loaded and preprocessed")
    
    # Step 3: Generate statistics
    print("\n3. Generating statistics...")
    stats = analyzer.basic_statistics()
    hourly_stats = analyzer.hourly_analysis()
    
    print("\n📊 BASIC STATISTICS:")
    print(f"   Total Trips: {stats.get('total_trips', 'N/A'):,}")
    print(f"   Average Trip Duration: {stats.get('avg_trip_duration', 'N/A'):.1f} minutes")
    print(f"   Average Distance: {stats.get('avg_distance', 'N/A'):.2f} km")
    print(f"   Average Fare: ${stats.get('avg_fare', 'N/A'):.2f}")
    print(f"   Total Revenue: ${stats.get('total_revenue', 'N/A'):,.2f}")
    
    print("\n⏰ HOURLY ANALYSIS:")
    print(f"   Peak Hour: {hourly_stats.get('peak_hour', 'N/A')}:00")
    print(f"   Peak Hour Trips: {hourly_stats.get('peak_hour_trips', 'N/A')}")
    
    # Step 4: Create visualizations
    print("\n4. Creating visualizations...")
    analyzer.create_visualizations()
    print("✓ Visualizations saved to outputs/uber_analysis_dashboard.png")
    
    # Step 5: Generate report
    print("\n5. Generating comprehensive report...")
    report = analyzer.generate_report()
    print("✓ Report saved to outputs/uber_trip_report.txt")
    
    # Step 6: Display sample data insights
    print("\n6. Sample Data Insights:")
    df = analyzer.processed_data
    
    if 'pickup_hour' in df.columns:
        busiest_hours = df['pickup_hour'].value_counts().head(3)
        print(f"   Top 3 Busiest Hours: {dict(busiest_hours)}")
    
    if 'passenger_count' in df.columns:
        passenger_dist = df['passenger_count'].value_counts().sort_index()
        print(f"   Passenger Distribution: {dict(passenger_dist)}")
    
    if 'payment_type' in df.columns:
        payment_dist = df['payment_type'].value_counts()
        print(f"   Payment Methods: {dict(payment_dist)}")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print("\n📁 Generated Files:")
    print(f"   📊 Data: {data_path}")
    print("   📈 Visualization: outputs/uber_analysis_dashboard.png")
    print("   📄 Report: outputs/uber_trip_report.txt")
    
    print("\n💡 Next Steps:")
    print("   1. Open the visualization to see trip patterns")
    print("   2. Review the detailed report for insights")
    print("   3. Use your own data by replacing the CSV file")
    print("   4. Extend the analysis with custom methods")

if __name__ == "__main__":
    main()
