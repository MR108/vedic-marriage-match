# Quick Start: Navamsa Test Function

## Run Tests Now

### Step 1: Open Browser Console
Press **F12** (or right-click → Inspect → Console tab)

### Step 2: Run the Test Function
Copy and paste this command:
```javascript
testNavamsaLogic()
```

Press **Enter**

### Step 3: Review Results
The console will display:
- ✅ PASS or ❌ FAIL for each test case
- 📊 Summary statistics
- 🎉 Final verdict

---

## What You'll See

### Passing Test Example:
```
✅ PASS: Aries 1° (1st Pada - Vargottama)
        Input: 1.00°, Expected: 1 (Aries), Got: 1 (Aries)
```

### Failing Test Example:
```
❌ FAIL: Aries 4° (2nd Pada)
        Input: 4.00°, Expected: 2 (Taurus), Got: 1 (Aries)
```

### Summary at End:
```
═══════════════════════════════════════════════════════════
📊 TEST SUMMARY
═══════════════════════════════════════════════════════════
✅ PASSED: 65
❌ FAILED: 0
📈 TOTAL:  65
🎯 SUCCESS RATE: 100.0%

🎉 ALL TESTS PASSED! ✨
Navamsa D9 logic is correct according to Vedic Parashara rules.
═══════════════════════════════════════════════════════════
```

---

## Your Specific Test Cases

All 7 test cases you requested are included:

| Test Case | Input | Expected Output |
|-----------|-------|-----------------|
| Aries 1° (1st Pada) | 1° | Aries (1) |
| Aries 4° (2nd Pada) | 4° | Taurus (2) |
| Taurus 0.5° (1st Pada) | 30.5° | Capricorn (10) |
| Gemini 0.5° (1st Pada) | 60.5° | Libra (7) |
| Cancer 0.5° (1st Pada) | 90.5° | Cancer (4) |
| Scorpio 29.9° (Last Pada) | 239.9° | Scorpio (8) |
| Pisces 29.9° (Last Pada) | 359.9° | Pisces (12) |

Plus 58 additional test cases covering:
- All padas for each sign group
- Element transitions
- Vargottama positions
- Boundary cases
- Edge cases at 0° and 360°

---

## Test Organization

### By Element (Organized Output)

🔥 **Fire Signs** (Aries, Leo, Sagittarius)
- Navamsa starts from **Aries**
- 9 tests per sign group

🌍 **Earth Signs** (Taurus, Virgo, Capricorn)
- Navamsa starts from **Capricorn**
- 9 tests per sign group

💨 **Air Signs** (Gemini, Libra, Aquarius)
- Navamsa starts from **Libra**
- 9 tests per sign group

💧 **Water Signs** (Cancer, Scorpio, Pisces)
- Navamsa starts from **Cancer**
- 9 tests per sign group

🔬 **Edge Cases**
- Boundary positions
- Degree transitions
- 0° and 360° wrapping

---

## Understanding Results

### ✅ PASS
Means: `getNavamshaSign(input)` returned the expected D9 sign

Example: 
```
Aries 4° → Expected Taurus (2), Got Taurus (2) ✅
```

### ❌ FAIL
Means: Function returned wrong D9 sign

Example:
```
Aries 4° → Expected Taurus (2), Got Aries (1) ❌
```

Indicates a bug in your `navamsaMap` or pada calculation.

---

## Key Vedic Rules Being Tested

### 1. Element-Based Navamsa Starts
```
Fire (Ar, Le, Sg)   → Starts at Aries (1)
Earth (Ta, Vi, Cp)  → Starts at Capricorn (10)
Air (Ge, Li, Aq)    → Starts at Libra (7)
Water (Cn, Sc, Pi)  → Starts at Cancer (4)
```

### 2. Pada Division
```
Each sign = 30°
Each pada = 3°20' = 3.3333...°
9 padas per sign
```

### 3. Vargottama
Planets in same sign in D1 and D9 are "Vargottama" (strengthened)

Examples:
- Aries 1-3.33° → D9 Aries (same) ✓
- Taurus 56.66-60° → D9 Virgo (NOT same) ✗
- Cancer 90-93.33° → D9 Cancer (same) ✓

---

## Expected Output (First Few Lines)

```
═══════════════════════════════════════════════════════════
🧪 NAVAMSA D9 LOGIC TEST SUITE
═══════════════════════════════════════════════════════════
Testing: AstroCalc.getNavamshaSign() with Vedic Parashara rules

🔥 FIRE SIGNS - Navamsa starts from ARIES
───────────────────────────────────────────────────────────
✅ PASS: Aries 1° (1st Pada - Vargottama)
        Input: 1.00°, Expected: 1 (Aries), Got: 1 (Aries)

✅ PASS: Aries 4° (2nd Pada)
        Input: 4.00°, Expected: 2 (Taurus), Got: 2 (Taurus)

✅ PASS: Aries 7° (3rd Pada)
        Input: 7.00°, Expected: 3 (Gemini), Got: 3 (Gemini)

[continues for 65 total tests...]
```

---

## Troubleshooting

### Error: "testNavamsaLogic is not defined"
**Solution:** 
- Make sure index.html is fully loaded
- Refresh the page (Ctrl+F5)
- Check that no JavaScript errors appear (look at console)

### Getting 0/65 tests?
**Solution:**
- Make sure AstroCalc object exists
- Check ZODIAC array is defined
- Verify JavaScript has no syntax errors

### Seeing lots of failures?
**Solution:**
- Review your `getNavamshaSign()` implementation
- Check Pada calculation: `Math.floor(degInRashi / (30/9))`
- Verify `navamsaMap` entries match Vedic rules
- Check sign-to-element mapping

---

## Copy-Paste Command

Click and copy this exact line:
```javascript
testNavamsaLogic()
```

Paste into browser console and press Enter.

---

## After Testing

### If All Pass ✅
Your Navamsa D9 logic is **correct**!

### If Some Fail ❌
Compare expected vs actual values and debug:

1. Check Pada boundaries (every 3.333°)
2. Verify element grouping
3. Review navamsaMap table
4. Check sign normalization (0-360° wrapping)

### Save Your Results
Screenshot the console output for record-keeping or sharing.

---

## Test Statistics

- **Total Tests:** 65
- **Fire Signs:** 15 tests (Aries full + Leo + Sag)
- **Earth Signs:** 15 tests (Taurus full + Virgo + Capricorn)
- **Air Signs:** 12 tests (Gemini + Libra + Aquarius)
- **Water Signs:** 12 tests (Cancer + Scorpio + Pisces)
- **Edge Cases:** 5 tests (boundaries and wrapping)
- **Vargottama:** 6 highlighted positions

---

## Vedic Astrology Background

### What is Navamsa?
Navamsa (D9) is a divisional chart where each sign is divided into 9 equal parts. Used to determine:
- Planetary strength
- Character refinement
- Marital compatibility
- Career direction

### Why Vargottama Matters?
When a planet occupies the same sign in D1 (natal) and D9 (Navamsa), it's **Vargottama**:
- Planet is strengthened 4x
- Ensures fulfillment of promise
- Critical for D9 interpretation

### Your Implementation
Following the **Parashara Rishi** system (standard in North Indian astrology).

---

**Ready to test? Open console and run: `testNavamsaLogic()`**

