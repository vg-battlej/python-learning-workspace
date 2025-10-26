# Sample datasets for machine learning practice
# This file creates and saves sample datasets for learning purposes

import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

print("Creating sample datasets for machine learning practice...")

# Dataset 1: House Prices (Regression)
n_houses = 1000
house_data = {
    'size_sqft': np.random.normal(2000, 500, n_houses),
    'bedrooms': np.random.randint(1, 6, n_houses),
    'bathrooms': np.random.randint(1, 4, n_houses),
    'age_years': np.random.randint(0, 50, n_houses),
    'garage': np.random.choice([0, 1, 2], n_houses, p=[0.2, 0.5, 0.3]),
    'location_score': np.random.uniform(1, 10, n_houses)
}

# Calculate price based on features with some noise
house_data['price'] = (
    house_data['size_sqft'] * 100 +
    house_data['bedrooms'] * 5000 +
    house_data['bathrooms'] * 8000 +
    (50 - house_data['age_years']) * 500 +
    house_data['garage'] * 10000 +
    house_data['location_score'] * 15000 +
    np.random.normal(0, 20000, n_houses)
)

# Ensure positive values
house_data['size_sqft'] = np.clip(house_data['size_sqft'], 800, 5000)
house_data['price'] = np.clip(house_data['price'], 50000, 800000)

house_df = pd.DataFrame(house_data)
house_df.to_csv('../datasets/house_prices.csv', index=False)
print("✓ House prices dataset created (house_prices.csv)")

# Dataset 2: Customer Classification (Classification)
n_customers = 800
customer_data = {
    'age': np.random.randint(18, 80, n_customers),
    'income': np.random.normal(50000, 20000, n_customers),
    'spending_score': np.random.randint(1, 101, n_customers),
    'years_customer': np.random.randint(0, 20, n_customers),
    'support_calls': np.random.poisson(2, n_customers),
    'online_purchases': np.random.randint(0, 50, n_customers)
}

# Create target variable (customer segment)
# High value: high income, high spending, low support calls
# Regular: medium values
# At risk: low spending, high support calls
segments = []
for i in range(n_customers):
    income_norm = (customer_data['income'][i] - 30000) / 40000
    spending_norm = customer_data['spending_score'][i] / 100
    support_norm = customer_data['support_calls'][i] / 10
    
    score = income_norm + spending_norm - support_norm
    
    if score > 1.2:
        segments.append('High Value')
    elif score < 0.3:
        segments.append('At Risk')
    else:
        segments.append('Regular')

customer_data['segment'] = segments
customer_data['income'] = np.clip(customer_data['income'], 20000, 150000)

customer_df = pd.DataFrame(customer_data)
customer_df.to_csv('../datasets/customer_segments.csv', index=False)
print("✓ Customer segments dataset created (customer_segments.csv)")

# Dataset 3: Sales Time Series (Time Series Analysis)
dates = pd.date_range('2020-01-01', periods=365*3, freq='D')
n_days = len(dates)

# Create seasonal pattern with trend and noise
trend = np.linspace(1000, 1500, n_days)
seasonal = 200 * np.sin(2 * np.pi * np.arange(n_days) / 365.25)
weekly = 100 * np.sin(2 * np.pi * np.arange(n_days) / 7)
noise = np.random.normal(0, 50, n_days)

sales = trend + seasonal + weekly + noise
sales = np.clip(sales, 0, None)  # No negative sales

sales_data = pd.DataFrame({
    'date': dates,
    'sales': sales,
    'day_of_week': dates.dayofweek,
    'month': dates.month,
    'year': dates.year
})

sales_data.to_csv('../datasets/daily_sales.csv', index=False)
print("✓ Daily sales dataset created (daily_sales.csv)")

# Dataset 4: Text Classification (NLP)
categories = ['Technology', 'Sports', 'Politics', 'Entertainment', 'Science']
tech_words = ['software', 'AI', 'machine learning', 'computer', 'data', 'algorithm', 'programming']
sports_words = ['football', 'basketball', 'soccer', 'tennis', 'championship', 'team', 'player']
politics_words = ['government', 'election', 'policy', 'senator', 'congress', 'vote', 'democracy']
entertainment_words = ['movie', 'actor', 'music', 'celebrity', 'award', 'film', 'concert']
science_words = ['research', 'study', 'experiment', 'discovery', 'scientist', 'theory', 'analysis']

word_lists = [tech_words, sports_words, politics_words, entertainment_words, science_words]

texts = []
labels = []

for i, (category, words) in enumerate(zip(categories, word_lists)):
    for _ in range(100):  # 100 samples per category
        # Create a sentence with 5-15 words
        sentence_length = np.random.randint(5, 16)
        sentence_words = []
        
        # Add some category-specific words
        category_word_count = np.random.randint(2, 5)
        sentence_words.extend(np.random.choice(words, category_word_count, replace=True))
        
        # Add some common words
        common_words = ['the', 'and', 'is', 'in', 'to', 'of', 'a', 'that', 'it', 'with', 'for', 'as', 'was', 'on', 'are']
        remaining_words = sentence_length - len(sentence_words)
        sentence_words.extend(np.random.choice(common_words, remaining_words, replace=True))
        
        # Shuffle and create sentence
        np.random.shuffle(sentence_words)
        text = ' '.join(sentence_words).capitalize() + '.'
        
        texts.append(text)
        labels.append(category)

text_df = pd.DataFrame({
    'text': texts,
    'category': labels
})

text_df.to_csv('../datasets/text_classification.csv', index=False)
print("✓ Text classification dataset created (text_classification.csv)")

# Dataset 5: Image Data Simulation (for OCR practice)
# Create metadata for simulated OCR images
image_types = ['receipt', 'document', 'form', 'invoice', 'label']
difficulties = ['easy', 'medium', 'hard']

ocr_data = []
for i in range(200):
    ocr_data.append({
        'image_id': f'img_{i:03d}',
        'type': np.random.choice(image_types),
        'difficulty': np.random.choice(difficulties),
        'text_length': np.random.randint(10, 500),
        'has_tables': np.random.choice([True, False], p=[0.3, 0.7]),
        'handwritten': np.random.choice([True, False], p=[0.2, 0.8]),
        'quality_score': np.random.uniform(0.5, 1.0),
        'expected_accuracy': np.random.uniform(0.7, 0.99)
    })

ocr_df = pd.DataFrame(ocr_data)
ocr_df.to_csv('../datasets/ocr_metadata.csv', index=False)
print("✓ OCR metadata dataset created (ocr_metadata.csv)")

print("\nAll datasets created successfully!")
print("\nDataset Summary:")
print("- house_prices.csv: 1000 samples for regression")
print("- customer_segments.csv: 800 samples for classification") 
print("- daily_sales.csv: 3 years of daily sales for time series")
print("- text_classification.csv: 500 text samples for NLP")
print("- ocr_metadata.csv: 200 OCR image metadata records")

print("\nThese datasets are ready for your machine learning practice!")
print("You can load them using: df = pd.read_csv('../datasets/filename.csv')")