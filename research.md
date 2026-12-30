# Research: Daily Mandi Purchase Planning for Local Sabzi/Fruit Vendor

## The Problem (5 Lines)
Near my home in Ashok Nagar, Santosh Kumar runs a daily sabzi/fruit stall.
Every morning he buys fresh stock (tomatoes, onions, potatoes, greens, fruits) from the mandi based purely on guesswork and memory.
When he overbuys perishable items like tomatoes, coriander, or bananas, they spoil by the next day and cut into his thin daily margin.
When he underbuys fast-moving items, he runs out during evening rush hours and loses regular customers.
He needs a quick, zero-effort way to see how much stock to buy for the next mandi trip based on actual sales recorded at his stall.

## 2 Existing Solutions & Why They Don't Fit
1. **Inventory / POS Apps (Vyapar, Khatabook Inventory):** Entering every ₹20–₹50 vegetable weighing sale on a smartphone screen is too slow when customers are lined up and hands are dusty/wet.
2. **Spreadsheets (Excel / Google Sheets):** He does not use a laptop or know formulas. He only needs one simple quantity suggestion per item before heading to the mandi.

## 2 Sources I Read
1. **Newsvendor Model / Perishable Retail Basics:** Learned that sellers of perishable goods face a direct trade-off between *overage cost* (spoilage/throwing away unsold stock) and *underage cost* (missed profit). Simple historical demand + a small tuned buffer works better than guessing.
2. **Post-Harvest Losses in Indian Fresh Produce Supply Chains:** Small local vendors typically see noticeable daily wastage (often 10–20% on soft items like tomatoes, leafy greens, and ripe fruits) when demand fluctuates without basic tracking.