# Billing Bug Fixes

## Bug 1: Weight Rounding
- **Function:** `round_up_kg()`
- **Problem:** Decimal weights were truncated instead of rounded up.
- **Cause:** Using `int()` instead of `math.ceil()`.
- **Fix:** Replaced `int()` with `math.ceil()`.
- **Test:** Verified that 2.3 kg rounds up to 3 kg.

## Bug 2: Chargeable Weight
- **Function:** `chargeable_weight()`
- **Problem:** The lower of actual and volumetric weight was selected.
- **Cause:** Using `min()` instead of `max()`.
- **Fix:** Select the higher weight and round it up.
- **Test:** Verified that actual weight 2 kg and volumetric weight 4.8 kg produce 5 kg chargeable weight.

## Bug 3: Amount Parsing
- **Function:** `parse_amount()`
- **Problem:** Amounts containing commas caused a ValueError.
- **Cause:** Commas were not removed before integer conversion.
- **Fix:** Remove commas and whitespace before calling `int()`.
- **Test:** Verified that "Rs 1,250" returns 1250.

## Bug 4: Discount Thresholds
- **Function:** `discount_percent()`
- **Problem:** Discounts were not applied at the exact threshold values.
- **Cause:** Using `>` instead of `>=`.
- **Fix:** Changed comparisons to `>=`.
- **Test:** Verified discounts at 5000 and 20000.

## Bug 5: Shared Mutable Default
- **Function:** `add_line()`
- **Problem:** Invoice lines from separate calls were added to the same list.
- **Cause:** Using a mutable default argument `lines=[]`.
- **Fix:** Changed the default to `None` and created a new list when needed.
- **Test:** Verified separate calls create independent lists.

## Bug 6: Invoice Subtotal
- **Function:** `invoice_total()`
- **Problem:** The first invoice line was ignored.
- **Cause:** The loop started at index 1.
- **Fix:** Changed the loop to iterate over all invoice lines.
- **Test:** Verified the correct subtotal, discount, GST, and total for two invoice lines.