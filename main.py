print("E-Commerce Sales Analysis Project")

import os

print("\nRunning Data Cleaning...")
os.system("python src/data_cleaning.py")

print("\nRunning Sales Analysis...")
os.system("python src/analysis.py")

print("\nRunning RFM Analysis...")
os.system("python src/rfm_analysis.py")

print("\nProject Completed Successfully")