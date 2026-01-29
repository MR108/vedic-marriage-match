# 🧪 Quick Start: Testing Your Vedic Astrology App

## ⚡ 60-Second Smoke Test

**Copy-paste this ONE line into your browser console (F12):**

```javascript
(function(){const jd=AstroCalc.toJulian(1990,1,1,12,0,5.5);const a=AstroCalc.getLahiriAyanamsa(jd);const m=AstroCalc.getGeoPos('Mo',jd);const s=AstroCalc.getSiderealSign(m,a);console.log(`Moon: ${ZODIAC[s-1].f} (${s}) | Expected: Aquarius (11) | ${s===11?'✅ PASS':'❌ FAIL'}`);})();
```

**Expected:** `Moon: Aquarius (11) | Expected: Aquarius (11) | ✅ PASS`

---

## 🎯 Full 3-Timezone Test (2 minutes)

**Steps:**
1. Open your app in browser
2. Press **F12** → **Console** tab
3. Paste the code from [quick-console-test.js](./quick-console-test.js)
4. Press Enter

**What it tests:**
- ✅ Tokyo (9 AM JST)
- ✅ London (9 AM GMT)  
- ✅ New York (9 AM EST)

**Expected results:**
- Sun in **Capricorn** for all three ✅
- Lagna **9-10 signs** different Tokyo vs NY ✅
- Moon position **stable** (≤1° spread) ✅

---

## 📋 Test Files Available

| File | Use Case | Time |
|------|----------|------|
| `smoke-test.js` | Quick Moon check | 30 sec |
| `quick-console-test.js` | 3-scenario validation | 2 min |
| `test-jan22-2026.js` | Full planetary positions | 5 min |
| `README-TESTING.md` | Complete testing guide | Reference |

---

## 🔍 What to Check

### ✅ Sun Position
- Should be in **Capricorn (Makara)** on Jan 22, 2026
- Should be at approximately **2-3°** within Capricorn

### ✅ Lagna (Ascendant)
- **Tokyo**: Should be significantly ahead of New York (Earth rotates)
- **London**: Should be between Tokyo and New York
- **Difference**: ~9-10 zodiac signs between Tokyo and NY

### ✅ Moon Position
- Should be nearly **identical** across all three scenarios
- Small variation (< 1°) is normal due to lunar motion
- Should be in the **same sign** for all three

---

## 🚨 Common Issues & Fixes

### If Sun NOT in Capricorn:
❌ **Problem:** Ayanamsa calculation wrong  
✅ **Fix:** Check `getLahiriAyanamsa()` - should return ~24.1° for 2026

### If Moon in Capricorn (instead of Aquarius):
❌ **Problem:** Ayanamsa subtracted TWICE  
✅ **Fix:** Check if subtraction happens in both `getGeoPos()` AND `getSiderealSign()`

### If Moon in Pisces (instead of Aquarius):
❌ **Problem:** Ayanamsa NOT subtracted (showing tropical)  
✅ **Fix:** Check `getSiderealSign()` - must subtract Ayanamsa

### If "Astronomy is not defined":
❌ **Problem:** astronomy-engine library not loaded  
✅ **Fix:** Check CDN script tag, wait 3 seconds after page load

---

## 💡 Pro Tips

1. **Always refresh** (Ctrl+F5) after code changes
2. **Clear console** before running tests
3. **Use console.table()** for clean output
4. **Compare** with standard software (Jagannatha Hora, Kala)
5. **Test edge cases**: 0°, 30°, midnight, date changes

---

## 📱 Mobile Testing

For mobile browsers:
1. Enable **Developer Mode** in browser settings
2. Use **Eruda** console: Add to HTML:
   ```html
   <script src="https://cdn.jsdelivr.net/npm/eruda"></script>
   <script>eruda.init();</script>
   ```
3. Or use **desktop remote debugging**

---

## 🎓 Understanding the Output

### Console Table Columns:

| Column | Meaning | Expected |
|--------|---------|----------|
| **Scenario** | City name + emoji | 🗾🇬🇧🗽 |
| **JD** | Julian Date | ~2460695 |
| **UTC** | Universal Time | Varies by TZ |
| **Ayanamsa** | Precession offset | ~24.12° |
| **Lagna** | Rising sign + degree | Different per city |
| **Moon** | Moon sign + degree | Similar all cities |
| **Sun** | Sun sign + degree | Same all cities |
| **Sun=Cap?** | Validation check | ✅ ✅ ✅ |

---

## 📊 Sample Output

```
🔬 VEDIC ASTROLOGY TEST - January 22, 2026

📊 RESULTS:

┌─────┬─────────────┬──────────┬──────────┬───────────┬──────────────┬──────────────┬──────────────┬─────────┐
│  #  │  Scenario   │    JD    │   UTC    │ Ayanamsa  │    Lagna     │     Moon     │     Sun      │Sun=Cap? │
├─────┼─────────────┼──────────┼──────────┼───────────┼──────────────┼──────────────┼──────────────┼─────────┤
│  0  │  🗾 Tokyo   │2460695.13│ 00:00:00 │  24.1234° │ Pisces 12.3° │ Taurus 5.67° │Capricorn 2.8°│   ✅    │
│  1  │  🇬🇧 London │2460695.38│ 09:00:00 │  24.1234° │ Taurus 23.4° │ Taurus 5.68° │Capricorn 2.8°│   ✅    │
│  2  │ 🗽 New York │2460695.58│ 14:00:00 │  24.1234° │ Cancer 15.6° │ Taurus 5.69° │Capricorn 2.8°│   ✅    │
└─────┴─────────────┴──────────┴──────────┴───────────┴──────────────┴──────────────┴──────────────┴─────────┘

✅ VALIDATIONS:

1️⃣  Sun in Capricorn: ✅ PASS
2️⃣  Lagna Diff (Tokyo-NY): 10 signs ✅
3️⃣  Moon Spread: 0.02° ✅
```

---

## 🔗 Related Documents

- [Full Testing Guide](./README-TESTING.md) - Comprehensive documentation
- [Technical Integration](./TECHNICAL_INTEGRATION.md) - Implementation details
- [Navamsa Testing](./NAVAMSA_TEST_GUIDE.md) - D9 chart validation

---

## ✨ That's It!

You now have:
- ✅ Quick smoke test (30 seconds)
- ✅ Multi-timezone validation (2 minutes)
- ✅ Full planetary test suite (5 minutes)
- ✅ Complete documentation

**Happy Testing! 🎉**
