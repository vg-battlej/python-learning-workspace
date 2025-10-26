"""
Machine Learning: Introduction and Setup
========================================

This module introduces machine learning concepts and sets up the ML environment.
"""

# Essential ML libraries (you'll need to install these)
try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_squared_error, r2_score
    print("All ML libraries imported successfully!")
except ImportError as e:
    print(f"Missing library: {e}")
    print("Please install with: pip install numpy pandas matplotlib seaborn scikit-learn")

# What is Machine Learning?
print("""
Machine Learning Overview:
=========================

Machine Learning is a subset of AI that enables computers to learn and make 
decisions from data without being explicitly programmed for every scenario.

Types of Machine Learning:
1. Supervised Learning: Learning with labeled examples
   - Classification: Predicting categories (spam/not spam)
   - Regression: Predicting continuous values (house prices)

2. Unsupervised Learning: Finding patterns in unlabeled data
   - Clustering: Grouping similar items
   - Dimensionality Reduction: Simplifying data

3. Reinforcement Learning: Learning through trial and error
   - Agent learns by receiving rewards/penalties

Common ML Workflow:
1. Data Collection
2. Data Preprocessing
3. Feature Selection/Engineering
4. Model Selection
5. Training
6. Evaluation
7. Deployment
""")

# Sample data for demonstration
print("\n--- Creating Sample Data ---")

# Generate synthetic dataset
np.random.seed(42)
n_samples = 100

# Feature: House size (square feet)
house_sizes = np.random.normal(2000, 500, n_samples)
house_sizes = np.clip(house_sizes, 1000, 4000)  # Keep realistic values

# Target: House price (with some noise)
# Simple relationship: price = 100 * size + some random noise
house_prices = 100 * house_sizes + np.random.normal(0, 10000, n_samples)
house_prices = np.clip(house_prices, 50000, 500000)  # Keep realistic

# Create DataFrame
df = pd.DataFrame({
    'size_sqft': house_sizes,
    'price': house_prices
})

print("Sample data created:")
print(df.head())
print(f"\nDataset shape: {df.shape}")

# Basic data exploration
print("\n--- Data Exploration ---")
print("Dataset statistics:")
print(df.describe())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

# Data visualization
print("\n--- Data Visualization ---")
plt.figure(figsize=(12, 4))

# Scatter plot
plt.subplot(1, 2, 1)
plt.scatter(df['size_sqft'], df['price'], alpha=0.6)
plt.xlabel('House Size (sq ft)')
plt.ylabel('Price ($)')
plt.title('House Size vs Price')

# Distribution plot
plt.subplot(1, 2, 2)
plt.hist(df['price'], bins=20, alpha=0.7)
plt.xlabel('Price ($)')
plt.ylabel('Frequency')
plt.title('Price Distribution')

plt.tight_layout()
plt.show()

# Correlation analysis
print("\n--- Correlation Analysis ---")
correlation = df.corr()
print("Correlation matrix:")
print(correlation)

plt.figure(figsize=(6, 4))
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')
plt.show()

# Data preprocessing
print("\n--- Data Preprocessing ---")

# Prepare features and target
X = df[['size_sqft']]  # Features (2D array for sklearn)
y = df['price']        # Target (1D array)

print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")

# Feature scaling (standardization)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\nOriginal features (first 5 training samples):")
print(X_train.head())
print("\nScaled features (first 5 training samples):")
print(X_train_scaled[:5])

# Simple Linear Regression Model
print("\n--- Building Your First ML Model ---")

# Create and train the model
model = LinearRegression()
model.fit(X_train, y_train)  # Using original features for interpretability

# Make predictions
y_pred_train = model.predict(X_train)
y_pred_test = model.predict(X_test)

# Model evaluation
train_mse = mean_squared_error(y_train, y_pred_train)
test_mse = mean_squared_error(y_test, y_pred_test)
train_r2 = r2_score(y_train, y_pred_train)
test_r2 = r2_score(y_test, y_pred_test)

print(f"Model coefficients: {model.coef_}")
print(f"Model intercept: {model.intercept_}")
print(f"\nTraining MSE: {train_mse:.2f}")
print(f"Test MSE: {test_mse:.2f}")
print(f"Training R²: {train_r2:.3f}")
print(f"Test R²: {test_r2:.3f}")

# Visualize results
plt.figure(figsize=(12, 4))

# Training data with predictions
plt.subplot(1, 2, 1)
plt.scatter(X_train, y_train, alpha=0.6, label='Actual')
plt.plot(X_train, y_pred_train, color='red', label='Predicted')
plt.xlabel('House Size (sq ft)')
plt.ylabel('Price ($)')
plt.title('Training Data: Actual vs Predicted')
plt.legend()

# Test data with predictions
plt.subplot(1, 2, 2)
plt.scatter(X_test, y_test, alpha=0.6, label='Actual')
plt.plot(X_test, y_pred_test, color='red', label='Predicted')
plt.xlabel('House Size (sq ft)')
plt.ylabel('Price ($)')
plt.title('Test Data: Actual vs Predicted')
plt.legend()

plt.tight_layout()
plt.show()

# Making predictions on new data
print("\n--- Making Predictions ---")
new_house_sizes = np.array([[1500], [2500], [3500]])
predicted_prices = model.predict(new_house_sizes)

for size, price in zip(new_house_sizes.flatten(), predicted_prices):
    print(f"House size: {size} sq ft → Predicted price: ${price:,.2f}")

# Key ML concepts explained
print("""
Key ML Concepts:
===============

1. Training Set: Data used to train the model
2. Test Set: Data used to evaluate model performance
3. Features: Input variables (X)
4. Target: Output variable we want to predict (y)
5. Overfitting: Model performs well on training but poorly on test data
6. Underfitting: Model is too simple to capture patterns
7. Cross-validation: Technique to better estimate model performance
8. Feature scaling: Normalizing features to similar ranges
9. Regularization: Techniques to prevent overfitting

Evaluation Metrics:
- MSE (Mean Squared Error): Average squared difference between actual and predicted
- R² (R-squared): Proportion of variance explained by the model (0-1, higher is better)
- MAE (Mean Absolute Error): Average absolute difference
""")

print("\n--- Next Steps ---")
print("""
Next Steps in Your ML Journey:
1. Learn more algorithms (Decision Trees, Random Forest, SVM)
2. Practice with real datasets
3. Learn feature engineering techniques
4. Understand cross-validation
5. Explore different types of problems (classification, clustering)
6. Learn about model selection and hyperparameter tuning
""")

print("\n--- Exercises ---")
# TODO: Try different features (add house age, number of bedrooms)
# TODO: Experiment with polynomial features
# TODO: Compare multiple algorithms on the same dataset