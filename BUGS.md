# Billing Module - Bug Fix Report

| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
| --- | --- | --- | --- | --- | --- |
| 1 | `round_up_kg` | Parcels with decimal weights are charged less than expected. | `int()` removes the decimal part instead of rounding up. | Replace `int()` with `math.ceil()` and maintain the minimum weight of 1 kg. | I tested weights of 2.3 kg and 4.01 kg. The results were 2 and 4 instead of 3 and 5. |
| 2 | `chargeable_weight` | The lower weight is used for billing instead of the higher weight. | `min()` selects the smaller weight. | Replace `min()` with `max()` before rounding. | I tested an actual weight of 2 kg and a volumetric weight of 4.8 kg. It returned 2 kg instead of 5 kg. |
| 3 | `parse_amount` | Invoice amounts containing commas cause an error. | The comma remains even after removing Rs and spaces. | Remove commas before converting the amount into an integer. | I tested `Rs 1,250` and received a `ValueError`. After the fix, the amount was converted correctly. |
| 4 | `discount_percent` | Customers receive a lower discount when the amount exactly reaches the discount limit. | The `>` operator does not include equal values. | Replace `>` with `>=`. | I tested Rs 5,000 and Rs 20,000. Both returned a lower discount than expected. |
| 5 | `add_line` | A new invoice contains items from the previous invoice. | Python reuses the same default list for multiple function calls. | Set the default value to `None` and create a new list when required. | I created two separate invoices and noticed that the second invoice also contained the parcel from the first invoice. |
| 6 | `invoice_total` | The first parcel charge is not included in the total bill. | The loop starts from index 1 instead of index 0. | Start the loop from index 0 to include every charge. | I tested charges of Rs 3,000 and Rs 2,500. The subtotal was Rs 2,500 instead of Rs 5,500. After fixing it, the final bill was Rs 6,165. |
