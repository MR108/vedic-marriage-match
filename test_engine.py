from app.engine.calculator import VedicCalculator
import json

def test_engine():
    calc = VedicCalculator()
    
    # Test Data: 
    # Date: 2023-01-01
    # Time: 12:00 PM
    # Place: Bangalore (12.9716 N, 77.5946 E)
    # Timezone: +5.5
    
    results = calc.calculate_planetary_positions(
        year=2023, 
        month=1, 
        day=1, 
        hour=12, 
        minute=0, 
        lat=12.9716, 
        lon=77.5946, 
        timezone=5.5
    )
    
    print(json.dumps(results, indent=2))
    
    # Basic assertions
    assert "Sun" in results
    assert "Ascendant" in results
    assert "Ketu" in results
    
    sun = results["Sun"]
    assert 1 <= sun["rasi"] <= 12
    assert 1 <= sun["nakshatra"] <= 27
    
    print("\nTest passed successfully!")

if __name__ == "__main__":
    test_engine()
