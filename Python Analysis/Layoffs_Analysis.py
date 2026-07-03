# Import Libraries
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import logger_setup
import logging
from sklearn.linear_model import LinearRegression

# Create buffer
buffer = io.StringIO()

# Load and Read Data
df = pd.read_csv("../SQL Structured Storage and Aggregation/SQL Output as CSV/Layoffs_Data_for_Python_Analysis.csv")
logging.info("Data loaded Successfully !")
df['layoff_date'] = pd.to_datetime(df['layoff_date'])
df['date_added'] = pd.to_datetime(df['date_added'])

logging.info(f"Top 5 Rows Data Sample:\n {df.head()}")
logging.info(f"Bottom 5 Rows Data Sample:\n {df.tail()}")
logging.info(f"Data Shape: {df.shape}")

logging.info("="*100)

# Store the info into buffer
df.info(buf=buffer)

# Extract the info from buffer
info_string = buffer.getvalue()

logging.info(f"Data Information:\n {info_string}")

logging.info("="*100)

logging.info(f"Data Summary:\n {df.describe()}")

logging.info("="*100)

logging.info(f"Total Industry: {df['industry'].nunique()}")
logging.info(f"Total Company: {df['company'].nunique()}")

logging.info(f"Max Funding: {df['fund'].max()}")
logging.info(f"Min Funding: {df['fund'].min()}")

logging.info("="*100)

# Sanitation check - Null/NAN values check
logging.info(f"Total Null/NAN Values:\n {df.isnull().sum()}")
logging.info(f"Total Duplicates Values: {df.duplicated().sum()}")

logging.info("="*100)

# Create Monthly Trend:
df['year_month'] = df['layoff_date'].dt.to_period('M')
monthly_trend = df.groupby('year_month')['total_laid_off'].sum().reset_index()
monthly_trend['year_month'] = monthly_trend['year_month'].astype(str)
logging.info(f"Monthly Trend Layoffs:\n {monthly_trend}")

# Plot Monthly Trend
plt.figure(figsize=(12,5))
plt.plot(monthly_trend['year_month'], monthly_trend['total_laid_off'], marker='o', markersize=3)
plt.xticks(rotation=90, fontsize=6)
plt.title('Monthly Tech Layoffs Trend (2020-2026)')
plt.tight_layout()
plt.savefig("../Graph/monthly_trend.png")
plt.show()

logging.info("="*100)

# Monthly Rolling Average for Smooth Trend:
monthly_trend['rolling_avg'] = monthly_trend['total_laid_off'].rolling(3).mean()
logging.info(f"Rolling Average Monthly Trend:\n {monthly_trend}")

# Plot Monthly Rolling Avg
plt.figure(figsize=(12,5))
plt.plot(monthly_trend['year_month'],monthly_trend['rolling_avg'], color='darkred')
plt.xticks(rotation=90, fontsize=6)
plt.title('3-Month Rolling Average - Smoothed Layoff Trend')
plt.tight_layout()
plt.savefig('../Graph/rolling_avg_trend.png')
plt.show()

logging.info("="*100)

# Funds Raised Vs Layoffs Correlation:
corr_data = df[['fund','total_laid_off']].dropna()
correlation = corr_data.corr().iloc[0,1]
logging.info(f"Correlation:{round(correlation, 2)}")

# Plot Correlation:
plt.figure(figsize=(8,6))
sns.scatterplot(data=corr_data, x='fund', y='total_laid_off', alpha=0.5)
plt.title(f"Fund Raised vs Total Laid Off (correlation = {round(correlation,2)})")
plt.tight_layout()
plt.savefig('../Graph/funds_vs_layoffs.png')
plt.show()

logging.info("="*100)

# Simple Next-Quarter Forecast (Linear Regression)
# 1. Data Preparation & Feature Engineering
# Create a copy of the original DataFrame to avoid modifying the source data
quarterly = df.copy() 

# Generate a continuous unique number for each quarter, starting from the base year 2020
quarterly['quarter_num'] = (quarterly['layoff_date'].dt.year - 2020) * 4 + quarterly['layoff_date'].dt.quarter 

# Group by the unique quarter number and calculate the total layoffs for each quarter
quarterly_trend = quarterly.groupby('quarter_num')['total_laid_off'].sum().reset_index() 
logging.info(f"Quarterly Trend of Layoffs:\n {quarterly_trend}")

# 2. Splitting Features (X) and Target (y)
# Extract X and reshape it into a 2D array, as Scikit-Learn's fit() requires a 2D matrix for features
X = quarterly_trend['quarter_num'].values.reshape(-1, 1) 
# Extract y as a 1D Series representing the target variable we want to predict
y = quarterly_trend['total_laid_off'] 

# 3. Model Initialization & Training
# Initialize the Linear Regression model
model = LinearRegression() 
# Train (fit) the model on historical data to learn the trend
model.fit(X, y) 

# 4. Future Prediction
# Identify the next upcoming quarter by adding 1 to the maximum quarter number in the dataset
next_quarter = quarterly_trend['quarter_num'].max() + 1 
# Predict layoffs for the next quarter (passing the value inside double brackets [[]] to keep it 2D)
prediction = model.predict([[next_quarter]]) 

# Convert the prediction to an integer and log the final estimate to the console/file
logging.info(f"Predicted Next-Quarter Layoffs (Rough Estimate): {int(prediction[0])}")

logging.info("="*100)

# Final Export as CSV
monthly_trend.to_csv("Monthly_Trend_Layoffs_Final.csv", index=False)
corr_data.to_csv("Funds_vs_Layoffs_Final.csv", index=False)
logging.info("Final Analysis CSV Files Exported !")