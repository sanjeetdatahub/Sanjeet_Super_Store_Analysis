<<<<<<< HEAD
# Sanjeet_Super_Store_Analysis
=======
📊 Superstore Sales Analysis Project (Python Data Analysis)
👋 Introduction

This project is a simple but powerful data analysis project using Python where I have worked on a Superstore dataset. The main idea of this project is to clean raw data, explore it, and extract meaningful business insights like sales, profit, top customers, and regional performance.

I built this project to improve my Data Analyst skills using Pandas, Matplotlib, and Seaborn, and also to create something useful for my portfolio.

🎯 Project Purpose

When we get raw data in real companies, it is never clean. So in this project I focused on:

Cleaning messy dataset
Fixing column names and data types
Handling missing values and duplicates
Performing data analysis (EDA)
Creating charts and visual insights
Understanding business performance
🛠️ Tools & Libraries Used
Python 🐍
Pandas (Data handling)
Matplotlib (Graphs)
Seaborn (Advanced visualization)
Tabulate (Clean table output in terminal)
📂 Dataset Used

This project uses three CSV files:

Orders.csv → Main sales data
People.csv → Region manager details
Returns.csv → Returned orders data
⚙️ How to Run This Project
Step 1: Install required libraries
pip install pandas matplotlib seaborn tabulate
Step 2: Place dataset files

Make sure these files are in the same folder:

Orders.csv
People.csv
Returns.csv
Step 3: Run the script
python analysis.py
✨ Features of This Project
🧹 Data Cleaning
Renamed confusing column names
Converted date columns into proper datetime format
Removed duplicate values
Checked missing values
Standardized city, state, and country names
📊 Data Analysis (EDA)

I performed multiple levels of analysis:

Total Sales
Total Profit
Total Quantity Sold
Number of unique products
City-wise profit
Category-wise sales
Sub-category performance
Region-wise profit
Monthly sales and profit trend
Top customers and top products
📈 Data Visualization

To make insights more clear, I created:

📉 Monthly Profit Trend (Line Chart)
📊 Category-wise Sales (Bar Chart)
🥧 Region-wise Sales (Pie Chart / Donut Chart)
📊 Sub-category wise Sales comparison
🧪 Example Outputs
💰 Total Summary (Terminal Output)
Total Sales: 2,297,201.68
Total Profit: 286,397.02
Total Quantity Sold: 37,873
📊 Category-wise Sales
Furniture     → High contribution
Office Supply → Medium contribution
Technology    → Highest sales category
🏙️ Top Cities by Profit
New York City
Los Angeles
Seattle
San Francisco
📷 Screenshots (Add in GitHub Repo)

You can add screenshots from VS Code or Jupyter output.

📌 Suggested Screenshots:

📍 Terminal Output
screenshots/terminal_output.png

📍 Monthly Profit Graph
screenshots/monthly_profit.png

📍 Category Sales Chart
screenshots/category_sales.png

📍 Final Dashboard View
screenshots/dashboard.png

Example:
![Monthly Profit](screenshots/monthly_profit.png)
![Category Sales](screenshots/category_sales.png)
![Dashboard](screenshots/dashboard.png)
📊 Key Insights

From this analysis, I found:

Technology category is the most profitable
A few cities contribute most of the revenue
Sales are not consistent every month
Top customers generate a large portion of revenue
Some sub-categories perform much better than others
⚠️ Common Issues & Fixes
❌ File Not Found Error

👉 Make sure CSV files are in correct folder

❌ Libraries not installed
pip install pandas matplotlib seaborn tabulate
❌ Graph not showing

👉 Add:

plt.show()
🚀 Future Improvements

I want to improve this project further by:

Creating a Tableau dashboard
Building a Streamlit web app
Adding predictive analysis (ML)
Automating report generation
Connecting SQL database
👨‍💻 About Me

Hi, I’m Sanjeet Kumar, currently learning Data Analytics.
I am focusing on Python, SQL, and Tableau to become a professional Data Analyst.

⭐ Final Note

This is a beginner-to-intermediate level project but it gives a clear idea of how real-world data analysis works in companies.

If you like this project, feel free to ⭐ star the repository.
>>>>>>> fb0934e (Initial commit: add Super Store analysis files)
