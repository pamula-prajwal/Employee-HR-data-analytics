import os
# pyrefly: ignore [missing-import]
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np

def clean_data():
    raw_path = os.path.join("Dataset", "hr_employee_attrition_raw.csv")
    clean_path = os.path.join("Dataset", "hr_employee_attrition_clean.csv")
    
    print("--- Starting Data Cleaning Process ---")
    
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at: {raw_path}")
        
    # Read the dataset
    df = pd.read_csv(raw_path)
    print(f"Loaded raw dataset with {df.shape[0]} rows and {df.shape[1]} columns.")
    
    # 1. Check for duplicates
    duplicates_count = df.duplicated().sum()
    print(f"Duplicate rows detected: {duplicates_count}")
    if duplicates_count > 0:
        df = df.drop_duplicates()
        print("Dropped duplicate rows.")
        
    # 2. Check for missing values
    null_counts = df.isnull().sum()
    total_nulls = null_counts.sum()
    print(f"Total missing values: {total_nulls}")
    if total_nulls > 0:
        print("Missing values per column:")
        print(null_counts[null_counts > 0])
        # Impute or drop if necessary, but this dataset is typically complete.
        df = df.dropna()
        print("Dropped rows with missing values.")
    else:
        print("No missing values found. Dataset is complete.")
        
    # 3. Handle constant (redundant) columns
    # Columns like EmployeeCount (always 1), StandardHours (always 80), Over18 (always 'Y')
    # do not contain any useful variance for prediction or dashboards.
    constant_cols = [col for col in df.columns if df[col].nunique() == 1]
    print(f"Constant/redundant columns identified for removal: {constant_cols}")
    if constant_cols:
        df = df.drop(columns=constant_cols)
        print(f"Columns dropped. Remaining columns: {df.shape[1]}")
        
    # 4. Inconsistent text data checking & standardization
    # Standardize string fields to title case and remove leading/trailing whitespace
    string_cols = df.select_dtypes(include=['object']).columns
    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()
        # For columns like Attrition, Gender, BusinessTravel, etc., ensure they are clean
        
    # 5. Feature Engineering / Binning for visualization convenience
    # Bin Age into groups
    def bin_age(age):
        if age < 25:
            return "Under 25"
        elif age <= 34:
            return "25-34"
        elif age <= 44:
            return "35-44"
        elif age <= 54:
            return "45-54"
        else:
            return "55 & Over"
            
    df['AgeGroup'] = df['Age'].apply(bin_age)
    print("Created 'AgeGroup' column.")
    
    # Map Satisfaction numbers to readable text for descriptive charts
    satisfaction_map = {
        1: "Low",
        2: "Medium",
        3: "High",
        4: "Very High"
    }
    df['JobSatisfactionLabel'] = df['JobSatisfaction'].map(satisfaction_map)
    df['EnvironmentSatisfactionLabel'] = df['EnvironmentSatisfaction'].map(satisfaction_map)
    df['RelationshipSatisfactionLabel'] = df['RelationshipSatisfaction'].map(satisfaction_map)
    print("Mapped numeric satisfaction metrics to descriptive text labels.")
    
    # Convert financial columns to INR (using multiplier of 22 to keep average monthly salary between 120,000 and 150,000)
    rate_cols = ['MonthlyIncome', 'HourlyRate', 'DailyRate', 'MonthlyRate']
    for col in rate_cols:
        if col in df.columns:
            df[col] = df[col] * 22
    print("Converted monthly income and rates to Rupees (multiplier of 22 to keep average in 120k-150k range).")
    
    # Save the cleaned dataset
    df.to_csv(clean_path, index=False)
    print(f"Cleaned dataset saved successfully to: {clean_path}")
    print(f"Final dataset shape: {df.shape[0]} rows, {df.shape[1]} columns.")
    print("--- Data Cleaning Process Complete ---")

if __name__ == "__main__":
    clean_data()
