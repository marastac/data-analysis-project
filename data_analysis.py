# data_analysis.py
# Author: Mario Alberto Astonitas Acuña
# Module 2 - Data Analysis Project
#
# This program loads a supermarket sales dataset,
# cleans the data, explores it, and answers two analytical questions
# using Pandas. It also generates a graph using Matplotlib.

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------------------------
# 1. Load Dataset
# -------------------------------------------------------

def load_dataset():
    """
    Loads the supermarket sales dataset.
    Returns a pandas DataFrame.
    """
    try:
        df = pd.read_csv("supermarket_sales.csv")
        print("Dataset loaded successfully!")
        return df
    except Exception as e:
        print("Error loading dataset:", e)
        return None

# -------------------------------------------------------
# 2. Clean Dataset (remove missing values, fix types)
# -------------------------------------------------------

def clean_dataset(df):
    """
    Cleans the dataset by removing missing values
    and converting the 'Date' column into datetime format.
    """
    df = df.dropna()
    df["Date"] = pd.to_datetime(df["Date"])
    return df

# -------------------------------------------------------
# 3. Display basic information
# -------------------------------------------------------

def explore_dataset(df):
    """
    Displays the first rows, descriptive statistics,
    and general information about the dataset.
    """
    print("\n===== FIRST ROWS =====")
    print(df.head())

    print("\n===== DESCRIPTIVE STATISTICS =====")
    print(df.describe())

    print("\n===== COLUMNS =====")
    print(df.columns)

# -------------------------------------------------------
# 4. Analytical Question #1
# -------------------------------------------------------

def question_1(df):
    """
    QUESTION 1:
    Which city has the highest total sales?
    """
    result = df.groupby("City")["Total"].sum().sort_values(ascending=False)
    print("\n===== QUESTION 1: Total sales by city =====")
    print(result)
    return result

# -------------------------------------------------------
# 5. Analytical Question #2
# -------------------------------------------------------

def question_2(df):
    """
    QUESTION 2:
    What is the average customer rating per product line?
    """
    result = df.groupby("Product line")["Rating"].mean().sort_values(ascending=False)
    print("\n===== QUESTION 2: Average rating per product line =====")
    print(result)
    return result

# -------------------------------------------------------
# 6. Optional extra requirement: Graph
# -------------------------------------------------------

def create_graph(df):
    """
    Creates a bar chart showing total sales per city.
    Saves the graph as 'sales_by_city.png'.
    """
    sales_by_city = df.groupby("City")["Total"].sum()

    plt.figure(figsize=(8, 5))
    plt.bar(sales_by_city.index, sales_by_city.values)
    plt.title("Total Sales by City")
    plt.xlabel("City")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("sales_by_city.png")

    print("\nGraph saved as 'sales_by_city.png'")

# -------------------------------------------------------
# 7. Main Function
# -------------------------------------------------------

def main():
    df = load_dataset()
    if df is None:
        return

    df = clean_dataset(df)
    explore_dataset(df)

    q1 = question_1(df)
    q2 = question_2(df)

    create_graph(df)

    print("\n===== ANALYSIS COMPLETED SUCCESSFULLY =====")


# Run the program
if __name__ == "__main__":
    main()
