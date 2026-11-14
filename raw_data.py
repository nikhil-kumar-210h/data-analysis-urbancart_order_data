import pandas as pd
import numpy as np

np.random.seed(42)
n = 2500

categories = ['Audio & Headsets', 'Smartwatches', 'Laptop Accessories', 'Home Appliances', 'Gaming Gear']
cities = ['Mumbai', 'Delhi', 'Bengaluru', 'Hyderabad', 'Patna', 'Pune', 'Kolkata', 'Lucknow']
payment_modes = ['UPI', 'Credit Card', 'COD', 'Debit Card']
statuses = ['Delivered', 'Returned', 'Cancelled']

data = {
    'order_id': [f'ORD-{10000 + i}' for i in range(n)],
    'order_date': pd.date_range(start='2026-05-01', periods=n, freq='3h').strftime('%Y-%m-%d %H:%M:%S'),
    'customer_id': [f'CUST-{np.random.randint(100, 950)}' for _ in range(n)],
    'city': np.random.choice(cities, n, p=[0.22, 0.20, 0.18, 0.10, 0.08, 0.08, 0.07, 0.07]),
    'category': np.random.choice(categories, n, p=[0.30, 0.25, 0.20, 0.15, 0.10]),
    'unit_price': np.random.choice([799, 1299, 1499, 2499, 3999, 5499, 8999], n),
    'quantity': np.random.choice([1, 2, 3, 4], n, p=[0.75, 0.15, 0.07, 0.03]),
    'discount_pct': np.random.choice([0, 5, 10, 15, 25, 40], n, p=[0.30, 0.20, 0.20, 0.15, 0.10, 0.05]),
    'payment_mode': np.random.choice(payment_modes, n, p=[0.45, 0.20, 0.25, 0.10]),
    'delivery_days': np.random.randint(1, 12, n),
    'customer_rating': np.random.choice([1.0, 2.0, 3.0, 4.0, 5.0, np.nan], n, p=[0.08, 0.10, 0.15, 0.35, 0.22, 0.10])
}

df = pd.DataFrame(data)

# Real-world business logic patterns inject karna (Jo aapko discover karne hain)
# Pattern 1: COD + Smartwatches + Slow Delivery = High Returns
cond_return = (df['payment_mode'] == 'COD') & (df['category'].isin(['Smartwatches', 'Audio & Headsets'])) | (df['delivery_days'] > 8)
df['order_status'] = np.where(cond_return & (np.random.rand(n) < 0.45), 'Returned',
                     np.where(np.random.rand(n) < 0.08, 'Cancelled', 'Delivered'))

# Cost Price (COGS) & Shipping Cost
df['cost_price'] = (df['unit_price'] * np.random.uniform(0.55, 0.70, n)).round(2)
df['shipping_cost'] = np.where(df['order_status'] == 'Returned', 180, 70) # Return par double shipping lagti hai!

# Real-world Messiness (Ganda Data) inject karna:
# 1. Price mein '₹' symbol aur string format
df['unit_price'] = df['unit_price'].astype(str)
mask_rupee = np.random.rand(n) < 0.15
df.loc[mask_rupee, 'unit_price'] = '₹' + df.loc[mask_rupee, 'unit_price']

# 2. City names mein typo/case issues
mask_city = np.random.rand(n) < 0.08
df.loc[mask_city, 'city'] = df.loc[mask_city, 'city'].str.lower() + ' '

# 3. Missing values in discount_pct & delivery_days
df.loc[np.random.rand(n) < 0.05, 'discount_pct'] = np.nan
df.loc[np.random.rand(n) < 0.03, 'delivery_days'] = -99 # System glitch value

# 4. Duplicate Rows (System double entry)
duplicates = df.sample(45)
df = pd.concat([df, duplicates], ignore_index=True)

df.to_csv('urbancart_raw_orders.csv', index=False)
print("✅ Client Dataset Ready: 'urbancart_raw_orders.csv' बन गया है!")