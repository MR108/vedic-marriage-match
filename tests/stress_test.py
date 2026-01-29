
import sys
import os
import random
import time
from datetime import datetime, timedelta

# Ensure we can import the app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from app.engine.calculator import VedicCalculator
except ImportError:
    # If running from root directory
    from app.engine.calculator import VedicCalculator

# Diverse locations (Lat, Lon, Approx TZ)
LOCATIONS = [
    ("Chennai, India", 13.0827, 80.2707, 5.5),
    ("New York, USA", 40.7128, -74.0060, -5.0),
    ("London, UK", 51.5074, -0.1278, 0.0),
    ("Tokyo, Japan", 35.6762, 139.6503, 9.0),
    ("Sydney, Australia", -33.8688, 151.2093, 10.0), # Southern Hemisphere
    ("Rio de Janeiro, Brazil", -22.9068, -43.1729, -3.0),
    ("Moscow, Russia", 55.7558, 37.6173, 3.0),
    ("Cape Town, South Africa", -33.9249, 18.4241, 2.0),
    ("Reykjavik, Iceland", 64.1466, -21.9426, 0.0), # High Latitude default
    ("Anchorage, USA", 61.2181, -149.9003, -9.0), # High Latitude
    ("Singapore", 1.3521, 103.8198, 8.0), # Near Equator
    ("Quito, Ecuador", -0.1807, -78.4678, -5.0), # Near Equator
    ("Wellington, NZ", -41.2866, 174.7756, 12.0), # Date Line edge
    ("Honolulu, USA", 21.3069, -157.8583, -10.0),
    ("Dubai, UAE", 25.2048, 55.2708, 4.0),
]

def generate_random_date():
    start_date = datetime(1950, 1, 1)
    end_date = datetime(2030, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    random_date = start_date + timedelta(days=random_number_of_days)
    return random_date

def run_stress_test(num_tests=100):
    print(f"Starting Stress Test: {num_tests} iterations...")
    calc = VedicCalculator()
    
    success_count = 0
    failure_count = 0
    start_time = time.time()
    
    errors = []

    for i in range(num_tests):
        loc_name, lat, lon, tz = random.choice(LOCATIONS)
        date = generate_random_date()
        
        # Random time
        h = random.randint(0, 23)
        m = random.randint(0, 59)
        
        try:
            # print(f"[{i+1}/{num_tests}] Testing {loc_name} on {date.strftime('%Y-%m-%d')} at {h}:{m}...")
            res = calc.calculate_planetary_positions(
                date.year, date.month, date.day,
                h, m, lat, lon, tz
            )
            
            # Basic Validation
            if not res.get('Sun') or not res.get('Ascendant'):
                raise ValueError("Missing critical bodies")
                
            asc = res['Ascendant']['longitude']
            if not (0 <= asc < 360):
                raise ValueError(f"Ascendant out of range: {asc}")
                
            success_count += 1
            
        except Exception as e:
            failure_count += 1
            error_msg = f"FAIL: {loc_name}, {date.date()} {h}:{m} -> {str(e)}"
            print(error_msg)
            errors.append(error_msg)

    end_time = time.time()
    duration = end_time - start_time
    
    print("\n" + "="*40)
    print(f"STRESS TEST COMPLETE")
    print(f"Total Tests: {num_tests}")
    print(f"Success: {success_count}")
    print(f"Failures: {failure_count}")
    print(f"Duration: {duration:.2f} seconds ({duration/num_tests:.3f} s/test)")
    print("="*40)
    
    if errors:
        print("ERRORS:")
        for e in errors:
            print(e)
    else:
        print("No errors encountered. Engine is robust.")

if __name__ == "__main__":
    run_stress_test(100)
