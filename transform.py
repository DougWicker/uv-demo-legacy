"""
Simple data transformation script using pandas.
This demonstrates a legacy setup with requirements.txt that can be migrated to UV.
"""

import pandas as pd

def transform_sales_data():
    """Read sample sales data and add revenue column."""
    data = {
        'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04'],
        'product': ['Widget A', 'Widget B', 'Widget A', 'Widget C'],
        'quantity': [10, 5, 8, 12],
        'price': [9.99, 19.99, 9.99, 14.99]
    }
    
    df = pd.DataFrame(data)
    df['date'] = pd.to_datetime(df['date'])
    df['revenue'] = df['quantity'] * df['price']
    
    print("Transformed Sales Data:")
    print("=" * 60)
    print(df.to_string(index=False))
    print("=" * 60)
    print(f"Total Revenue: ${df['revenue'].sum():.2f}")
    
    return df

if __name__ == '__main__':
    transform_sales_data()
