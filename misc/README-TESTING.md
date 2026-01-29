# Vedic Astrology Application - Testing Guide

## Quick Testing Instructions

### Method 1: Quick Console Test (Recommended)
1. Open your application in the browser
2. Press `F12` to open Developer Tools
3. Go to the **Console** tab
4. Copy and paste the contents of `quick-console-test.js`
5. Press Enter

**Expected Output:**
- Table showing planetary positions for Tokyo, London, and New York
- ✅ All three should have Sun in Capricorn
- ✅ Lagna difference Tokyo-NY should be 8-11 signs
- ✅ Moon spread should be ≤ 1°

---

### Method 2: Smoke Test (Ultra-Fast)
Quick sanity check for Ayanamsa application:

```javascript
// Paste this into console:
const jd = AstroCalc.toJulian(1990,1,1,12,0,5.5);
const a = AstroCalc.getLahiriAyanamsa(jd);
const moonT = AstroCalc.getGeoPos('Mo', jd);
const moonS = AstroCalc.normalize(moonT - a);
const sign = AstroCalc.getSiderealSign(moonT, a);
console.log(`Moon: ${ZODIAC[sign-1].f} (${sign}) - Expected: Aquarius (11)`);
console.log(sign === 11 ? '✅ PASS' : '❌ FAIL');
```

**Expected:** Moon in Aquarius (Sign 11)
- If Capricorn (10) → Ayanamsa subtracted twice
- If Pisces (12) → Ayanamsa missing (tropical)

---

### Method 3: Full Test Suite
For comprehensive validation with detailed output:

1. Open `test-jan22-2026.js` in a text editor
2. Copy the entire contents
3. Paste into browser console
4. Press Enter

**This tests:**
- ✅ Sun position across timezones
- ✅ Lagna calculation with different latitudes
- ✅ Moon consistency checks
- ✅ UTC time conversion
- ✅ All 9 planetary positions (D1 and D9)
- ✅ Detailed Tokyo scenario breakdown

---

## Test Scenarios

### January 22, 2026 - Multi-Timezone Test

| Scenario | Date/Time | Latitude | Longitude | Timezone |
|----------|-----------|----------|-----------|----------|
| 🗾 Tokyo | Jan 22, 09:00 JST | 35.6762° N | 139.6503° E | +9.0 |
| 🇬🇧 London | Jan 22, 09:00 GMT | 51.5074° N | 0.1278° W | 0.0 |
| 🗽 New York | Jan 22, 09:00 EST | 40.7128° N | 74.0060° W | -5.0 |

### Expected Results

**Sun Position:**
- Should be in **Capricorn (Makara)** for all three scenarios
- Degree should be nearly identical (same absolute moment issue)

**Lagna (Ascendant):**
- Tokyo should be ~9-10 signs ahead of New York
- London should be in between
- This validates geographic longitude effect on local rising sign

**Moon Position:**
- Degree should vary slightly (≤1°) due to lunar motion
- Sign should be consistent across all three

---

## Validation Checklist

### ✅ Core Calculations
- [ ] Lahiri Ayanamsa is ~24.1° for year 2026
- [ ] Tropical to Sidereal conversion working
- [ ] GeoVector → Ecliptic conversion correct
- [ ] Rahu/Ketu using Mean Node formula

### ✅ Sign Accuracy
- [ ] Sun in Capricorn on Jan 22, 2026
- [ ] Lagna changes with geographic location
- [ ] Moon position stable across timezones

### ✅ D9 (Navamsa) Calculations
- [ ] Fire signs start Navamsa in Aries
- [ ] Earth signs start in Capricorn
- [ ] Air signs start in Libra
- [ ] Water signs start in Cancer

### ✅ Coordinate Systems
- [ ] No `.EquLon` errors (GeoVector fixed)
- [ ] Ecliptic longitude extracted correctly
- [ ] Normalization to 0-360° range

---

## Troubleshooting

### If Sun is NOT in Capricorn:
```javascript
// Debug Sun calculation
const jd = AstroCalc.toJulian(2026,1,22,9,0,0);
const a = AstroCalc.getLahiriAyanamsa(jd);
const sunT = AstroCalc.getGeoPos('Su', jd);
const sunS = AstroCalc.normalize(sunT - a);
console.log('Tropical:', sunT, 'Sidereal:', sunS, 'Sign:', Math.floor(sunS/30)+1);
// Should show Sign: 10 (Capricorn)
```

### If Lagna seems wrong:
```javascript
// Test Ascendant for Tokyo
const jd = AstroCalc.toJulian(2026,1,22,9,0,9);
const asc = AstroCalc.getAscendant(jd, 35.6762, 139.6503);
const a = AstroCalc.getLahiriAyanamsa(jd);
const ascS = AstroCalc.normalize(asc - a);
console.log('Lagna:', ZODIAC[Math.floor(ascS/30)].f);
```

### If Moon position inconsistent:
Check if Astronomy library is loaded:
```javascript
console.log(typeof Astronomy !== 'undefined' ? '✅ Loaded' : '❌ Not loaded');
```

---

## Manual Verification

Compare your results with standard Vedic software:
- **Jagannatha Hora** (Free)
- **Parashara's Light**
- **Kala** (Free)

### Settings to Match:
1. Ayanamsa: **Lahiri (Chitra Paksha)**
2. Node Type: **Mean Node** (not True Node)
3. Time Zone: Use **exact offset** (not just city name)
4. Coordinates: Use **decimal degrees** (not DMS)

---

## Performance Test

Test calculation speed:
```javascript
console.time('Calculate Chart');
const jd = AstroCalc.toJulian(2026,1,22,9,0,9);
const a = AstroCalc.getLahiriAyanamsa(jd);
const planets = ['Su','Mo','Ma','Me','Ju','Ve','Sa','Ra','Ke'];
planets.forEach(p => AstroCalc.getGeoPos(p, jd));
console.timeEnd('Calculate Chart');
// Should be < 100ms
```

---

## Files Included

| File | Purpose |
|------|---------|
| `quick-console-test.js` | Fast 3-scenario test (recommended) |
| `smoke-test.js` | Ultra-quick Moon check |
| `test-jan22-2026.js` | Full comprehensive test suite |
| `README-TESTING.md` | This guide |

---

## Expected Console Output Example

```
🔬 VEDIC ASTROLOGY TEST - January 22, 2026

================================================================================

📊 RESULTS:

┌─────────┬──────────────┬────────────┬──────────┬───────────────────────┬──────────────────┬────────────────┬────────────┐
│ (index) │ Scenario     │ JD         │ UTC      │ Ayanamsa              │ Lagna            │ Moon           │ Sun        │
├─────────┼──────────────┼────────────┼──────────┼───────────────────────┼──────────────────┼────────────────┼────────────┤
│ 0       │ '🗾 Tokyo'   │ '2460695…' │ '00:00…' │ '24.1234°'            │ 'Pisces 12.34°'  │ 'Taurus 5.67°' │ 'Cap 2.89°'│
│ 1       │ '🇬🇧 London' │ '2460695…' │ '09:00…' │ '24.1234°'            │ 'Taurus 23.45°'  │ 'Taurus 5.68°' │ 'Cap 2.89°'│
│ 2       │ '🗽 New York'│ '2460696…' │ '14:00…' │ '24.1234°'            │ 'Cancer 15.67°'  │ 'Taurus 5.69°' │ 'Cap 2.89°'│
└─────────┴──────────────┴────────────┴──────────┴───────────────────────┴──────────────────┴────────────────┴────────────┘

✅ VALIDATIONS:

1️⃣  Sun in Capricorn: ✅ PASS
2️⃣  Lagna Diff (Tokyo-NY): 10 signs ✅
3️⃣  Moon Spread: 0.02° ✅

================================================================================
```

---

## Notes

- All tests use **9:00 AM Local Time** for each city
- This creates **different absolute moments** (different UTC times)
- Lagna should vary significantly (depends on local rising sign)
- Moon should vary slightly (~0.5° per hour of difference)
- Sun should be nearly identical in all scenarios

---

## Support

If tests fail:
1. Check browser console for errors
2. Verify `astronomy-engine` library loaded: `console.log(Astronomy)`
3. Test basic calculation: `AstroCalc.toJulian(2026,1,22,12,0,0)`
4. Check ZODIAC array: `console.log(ZODIAC)`

---

**Last Updated:** January 22, 2026  
**Compatible with:** astronomy-engine v2.3.10+
