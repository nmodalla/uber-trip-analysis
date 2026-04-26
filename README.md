# Uber Trip Analysis Project

A comprehensive Python project for analyzing Uber trip data with advanced visualization, statistical analysis, and reporting capabilities.

## Project Structure

```
uber_trip_analysis/
├── data/                   # Data files (CSV format)
├── src/                    # Source code
│   ├── uber_analysis.py    # Main analysis module
│   └── data_generator.py  # Sample data generator
├── notebooks/              # Jupyter notebooks for exploration
├── tests/                  # Unit tests
├── outputs/                # Generated reports and visualizations
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Features

### Core Analysis Capabilities
- **Data Loading & Preprocessing**: Clean and prepare Uber trip data
- **Statistical Analysis**: Generate comprehensive trip statistics
- **Time Series Analysis**: Analyze patterns by hour, day, and month
- **Geographic Analysis**: Calculate distances and analyze location patterns
- **Visualization**: Create insightful charts and graphs
- **Reporting**: Generate detailed text reports

### Key Metrics Analyzed
- Trip duration and distance
- Fare amounts and revenue
- Peak hours and demand patterns
- Geographic distribution
- Passenger count trends

## Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

### 1. Generate Sample Data (for testing)

```python
from src.data_generator import UberDataGenerator

# Create generator
generator = UberDataGenerator(seed=42)

# Generate 10,000 sample trips
sample_data = generator.generate_trip_data(
    num_trips=10000,
    start_date='2024-01-01',
    end_date='2024-01-31'
)

# Save to data directory
generator.save_data(sample_data, 'data/sample_uber_trips.csv')
```

### 2. Analyze Your Data

```python
from src.uber_analysis import UberTripAnalyzer

# Initialize analyzer
analyzer = UberTripAnalyzer()

# Load your data
analyzer.load_data('data/sample_uber_trips.csv')

# Preprocess the data
analyzer.preprocess_data()

# Get basic statistics
stats = analyzer.basic_statistics()
print("Basic Statistics:", stats)

# Analyze hourly patterns
hourly_stats = analyzer.hourly_analysis()
print("Peak hour:", hourly_stats['peak_hour'])

# Create visualizations
analyzer.create_visualizations()

# Generate comprehensive report
analyzer.generate_report()
```

## Data Format

The analysis expects CSV files with the following columns (minimum required):

### Required Columns
- `pickup_datetime`: Pickup timestamp (YYYY-MM-DD HH:MM:SS)
- `dropoff_datetime`: Dropoff timestamp (YYYY-MM-DD HH:MM:SS)

### Optional Columns (enhanced analysis)
- `pickup_latitude`, `pickup_longitude`: Pickup coordinates
- `dropoff_latitude`, `dropoff_longitude`: Dropoff coordinates
- `passenger_count`: Number of passengers
- `fare_amount`: Trip fare
- `tip_amount`: Tip amount
- `total_amount`: Total amount paid
- `payment_type`: Payment method
- `rate_code`: Service type (Standard, UberX, etc.)

## Usage Examples

### Basic Analysis
```python
# Load and analyze data
analyzer = UberTripAnalyzer('data/your_uber_data.csv')
analyzer.preprocess_data()

# Get key insights
stats = analyzer.basic_statistics()
print(f"Total trips: {stats['total_trips']}")
print(f"Average fare: ${stats['avg_fare']:.2f}")
print(f"Average distance: {stats['avg_distance']:.2f} km")
```

### Time-Based Analysis
```python
# Analyze peak hours
hourly = analyzer.hourly_analysis()
print(f"Peak hour: {hourly['peak_hour']}:00 with {hourly['peak_hour_trips']} trips")

# Create time-based visualizations
analyzer.create_visualizations('outputs/my_analysis')
```

### Custom Analysis
```python
# Access processed data directly
df = analyzer.processed_data

# Custom analysis examples
weekend_trips = df[df['pickup_day_of_week'].isin([5, 6])]
long_trips = df[df['trip_duration_minutes'] > 60]

print(f"Weekend trips: {len(weekend_trips)}")
print(f"Long trips (>1hr): {len(long_trips)}")
```

## Output Files

The analysis generates several output files in the `outputs/` directory:

- `uber_analysis_dashboard.png`: Comprehensive visualization dashboard
- `uber_trip_report.txt`: Detailed text report with key statistics

## Advanced Features

### Geographic Analysis
- Automatic distance calculation using Haversine formula
- Support for coordinate-based analysis
- Location pattern identification

### Data Cleaning
- Automatic datetime parsing
- Invalid trip removal
- Outlier detection and filtering
- Missing value handling

### Visualization Types
- Hourly trip distribution
- Trip duration histograms
- Distance distribution charts
- Fare amount analysis
- Revenue trends

## Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Basic plotting
- **seaborn**: Statistical visualization
- **plotly**: Interactive charts
- **folium**: Geographic visualization
- **scikit-learn**: Machine learning utilities

## Customization

### Adding New Analysis
```python
# Extend the UberTripAnalyzer class
class CustomAnalyzer(UberTripAnalyzer):
    def custom_metric(self):
        # Your custom analysis logic
        pass
```

### Custom Visualizations
```python
# Add your own visualization methods
def create_custom_plot(self):
    df = self.processed_data
    # Your plotting code
    plt.show()
```

## Performance Tips

- For large datasets (>1M trips), consider sampling
- Use pandas optimizations for memory efficiency
- Filter data by date ranges for faster analysis

## Troubleshooting

### Common Issues
1. **Memory errors**: Reduce dataset size or use chunking
2. **Missing columns**: Ensure CSV has required columns
3. **Date parsing errors**: Check datetime format consistency

### Data Quality
- Remove trips with unrealistic durations (>5 hours)
- Filter coordinates to valid geographic ranges
- Handle missing fare amounts appropriately

## Contributing

1. Add new analysis methods to `uber_analysis.py`
2. Include unit tests in `tests/` directory
3. Update documentation for new features
4. Follow PEP 8 coding standards

## License

This project is open source and available under the MIT License.

## Support

For questions or issues:
1. Check the documentation above
2. Review the example usage
3. Examine the generated reports for insights
