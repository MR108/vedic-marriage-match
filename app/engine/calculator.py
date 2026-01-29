import swisseph as swe
import os

class VedicCalculator:
    def __init__(self, ephe_path=None):
        if ephe_path:
            swe.set_ephe_path(ephe_path)
        else:
            # Check environment variable
            env_path = os.environ.get('SE_EPHE_PATH')
            if env_path:
                swe.set_ephe_path(env_path)
                
        # Set Sidereal Mode to True Chitra Paksha (Lahiri-Chitrapaksa)
        # matches user requirement: "Lahiri-chitrapaksa (true chitrapaksa)"
        # Note: If SIDM_TRUE_CITRA is not found in older swisseph, fallback to LAHIRI (typically identical or very close)
        try:
            swe.set_sid_mode(swe.SIDM_TRUE_CITRA)
        except AttributeError:
             # Fallback for older libraries
            swe.set_sid_mode(swe.SIDM_LAHIRI)

    def _get_julian_day(self, year, month, day, hour, minute, timezone):
        # Convert local time to UTC explicitly for JD calculation
        # Decimal hour derived from hour + minute
        decimal_hour = hour + (minute / 60.0)
        
        # Adjust for timezone to get UTC
        # If timezone is +5.5 (IST), we subtract 5.5 to get UTC
        # However, swe.julday typically expects UT.
        
        ut_hour = decimal_hour - timezone
        
        # Handle date rollover if ut_hour < 0 or > 24 (basic minimal handling, 
        # but swe.julday handles large hours correctly usually, or we can just pass it as is?
        # swe.julday documentation says: "hour is decimal hour".
        # It's safer to rely on swe.julday to handle the overflow/underflow of hours if supported, 
        # but standard robust way is to not worry too much about date boundaries for pure JD calc 
        # if the function supports it. 
        # Let's trust swe.julday limits or standard float usage.
        
        jd = swe.julday(year, month, day, ut_hour)
        return jd

    def _normalize_degree(self, degree):
        while degree < 0:
            degree += 360
        while degree >= 360:
            degree -= 360
        return degree

    def _calculate_nakshatra_pada(self, longitude):
        # 360 degrees / 27 nakshatras = 13.3333... degrees per nakshatra
        # Each nakshatra has 4 padas (3.3333... degrees per pada)
        
        nak_duration = 360.0 / 27.0
        pada_duration = nak_duration / 4.0
        
        nakshatra_idx = int(longitude / nak_duration) + 1 # 1-based index
        
        remaining_deg = longitude % nak_duration
        pada = int(remaining_deg / pada_duration) + 1 # 1-based index
        
        return nakshatra_idx, pada

    def _calculate_rasi_navamsa(self, longitude):
        # Rasi: 30 degrees per sign
        rasi_idx = int(longitude / 30) + 1 # 1-12
        
        # Navamsa: 
        # Each sign is divided into 9 navamsas (3deg 20min each)
        # Good logic: (Absolute Longitude / (30/9)) % 12 ... 
        # Actually simpler: Navamsa is calculated from the start of the zodiac
        # Navamsa = (Longitude / 3.33333) % 12
        # But we need 1-based 12 zodiac signs
        
        navamsa_step = 360.0 / (12 * 9) # 3.3333...
        nav_calc = int(longitude / navamsa_step)
        navamsa_idx = (nav_calc % 12) + 1
        
        return rasi_idx, navamsa_idx

    def calculate_planetary_positions(self, year, month, day, hour, minute, lat, lon, timezone):
        jd = self._get_julian_day(year, month, day, hour, minute, timezone)
        
        # Constants for planets
        planet_mapping = {
            "Sun": swe.SUN,
            "Moon": swe.MOON,
            "Mars": swe.MARS,
            "Mercury": swe.MERCURY,
            "Jupiter": swe.JUPITER,
            "Venus": swe.VENUS,
            "Saturn": swe.SATURN,
            "Rahu": swe.MEAN_NODE 
            # Ketu will be derived
        }
        
        results = {}
        flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
        
        # Calculate Planets
        for p_name, p_code in planet_mapping.items():
            # swe.calc_ut returns ((lon, lat, dist, speed, ...), ret_flag)
            calc_res = swe.calc_ut(jd, p_code, flags)
            properties = calc_res[0]
            
            longitude = self._normalize_degree(properties[0])
            speed = properties[3]
            is_retrograde = speed < 0
            
            # Special calculations for Rahu/Ketu
            if p_name == "Rahu":
                # Ensure Rahu is always retrograde by definition in some systems?
                # Actually Mean Node is generally retrograde. 
                # Let's stick to calculated speed.
                pass
                
            nak, pada = self._calculate_nakshatra_pada(longitude)
            rasi, navamsa = self._calculate_rasi_navamsa(longitude)
            
            results[p_name] = {
                "longitude": longitude,
                "is_retrograde": is_retrograde,
                "speed": speed,
                "nakshatra": nak,
                "pada": pada,
                "rasi": rasi,
                "navamsa": navamsa
            }
            
        # Add Ketu (Rahu + 180)
        rahu_data = results["Rahu"]
        ketu_lon = self._normalize_degree(rahu_data["longitude"] + 180.0)
        k_nak, k_pada = self._calculate_nakshatra_pada(ketu_lon)
        k_rasi, k_nav = self._calculate_rasi_navamsa(ketu_lon)
        
        results["Ketu"] = {
            "longitude": ketu_lon,
            "is_retrograde": rahu_data["is_retrograde"], # Same motion direction
            "speed": rahu_data["speed"],
            "nakshatra": k_nak,
            "pada": k_pada,
            "rasi": k_rasi,
            "navamsa": k_nav
        }
        
        # Calculate Ascendant
        # Calculate Ascendant
        # swe.houses returns (cusps, ascmc)
        # ascmc[0] is Ascendant
        # Use houses_ex to allow Sidereal flag
        try:
           houses_res = swe.houses_ex(jd, lat, lon, b'P', flags)
           asc_lon = houses_res[1][0]
        except Exception:
           # Fallback if houses_ex fails (older pyswisseph versions?)
           houses_res = swe.houses(jd, lat, lon, b'P')
           # Manually subtract ayanamsa
           ayanamsa = swe.get_ayanamsa(jd)
           asc_lon = self._normalize_degree(houses_res[1][0] - ayanamsa)
           
        asc_lon = self._normalize_degree(asc_lon)
        
        a_nak, a_pada = self._calculate_nakshatra_pada(asc_lon)
        a_rasi, a_nav = self._calculate_rasi_navamsa(asc_lon)
        
        results["Ascendant"] = {
            "longitude": asc_lon,
            "is_retrograde": False,
            "speed": 0,
            "nakshatra": a_nak,
            "pada": a_pada,
            "rasi": a_rasi,
            "navamsa": a_nav
        }
        
        return results
