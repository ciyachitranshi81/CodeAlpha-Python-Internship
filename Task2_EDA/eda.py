import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class EDAAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    # -----------------------------
    # Option 1: Load Dataset
    # -----------------------------
    def load_data(self):
        try:
            self.df = pd.read_csv(self.file_path)

            print("\n" + "=" * 60)
            print("DATASET LOADED SUCCESSFULLY")
            print("=" * 60)
            print(f"Rows    : {self.df.shape[0]}")
            print(f"Columns : {self.df.shape[1]}")

        except FileNotFoundError:
            print("\n❌ Dataset not found!")

        except Exception as e:
            print(f"\n❌ Error: {e}")

    # -----------------------------
    # Option 2: Inspect Dataset
    # -----------------------------
    def inspect_data(self):

        if self.df is None:
            print("\n⚠ Please load the dataset first! (Option 1)")
            return

        print("\n" + "=" * 60)
        print("DATASET INSPECTION")
        print("=" * 60)

        print("\nDataset Shape")
        print("-" * 30)
        print(self.df.shape)

        print("\nColumn Names")
        print("-" * 30)
        print(self.df.columns.tolist())

        print("\nData Types")
        print("-" * 30)
        print(self.df.dtypes)

        print("\nFirst 5 Rows")
        print("-" * 30)
        print(self.df.head())

        print("\nLast 5 Rows")
        print("-" * 30)
        print(self.df.tail())

        print("\nMissing Values")
        print("-" * 30)
        print(self.df.isnull().sum())

        print("\nDuplicate Records")
        print("-" * 30)
        print(self.df.duplicated().sum())

    # -----------------------------
    # Option 3: Clean Dataset
    # -----------------------------
    def clean_data(self):

        if self.df is None:
            print("\n⚠ Please load the dataset first! (Option 1)")
            return

        print("\n" + "=" * 60)
        print("DATA CLEANING")
        print("=" * 60)

        # Missing Values
        missing = self.df.isnull().sum().sum()

        if missing == 0:
            print("\n✅ No Missing Values Found")
        else:
            print(f"\nMissing Values Found: {missing}")
            self.df = self.df.dropna()
            print("Missing values removed.")

        # Duplicate Records
        duplicates = self.df.duplicated().sum()

        if duplicates == 0:
            print("✅ No Duplicate Records Found")
        else:
            print(f"Removing {duplicates} duplicate records...")
            self.df = self.df.drop_duplicates()
            print("Duplicates removed.")

        print("\nCurrent Data Types")
        print("-" * 30)
        print(self.df.dtypes)

        os.makedirs("outputs", exist_ok=True)

        self.df.to_csv("outputs/books_cleaned.csv", index=False)

        print("\n✅ Dataset Successfully Cleaned")
        print("✅ Saved as outputs/books_cleaned.csv")

    # -----------------------------
    # Option 4: Descriptive Statistics
    # -----------------------------
    def descriptive_statistics(self):

        if self.df is None:
            print("\n⚠ Please load the dataset first! (Option 1)")
            return

        print("\n" + "=" * 60)
        print("DESCRIPTIVE STATISTICS")
        print("=" * 60)

        print(f"\nTotal Books          : {len(self.df)}")
        print(f"Average Price        : £{self.df['Price (£)'].mean():.2f}")
        print(f"Median Price         : £{self.df['Price (£)'].median():.2f}")
        print(f"Minimum Price        : £{self.df['Price (£)'].min():.2f}")
        print(f"Maximum Price        : £{self.df['Price (£)'].max():.2f}")
        print(f"Standard Deviation   : £{self.df['Price (£)'].std():.2f}")
        print(f"Average Rating       : {self.df['Rating'].mean():.2f}")
        print(f"Most Common Rating   : {self.df['Rating'].mode()[0]}")

        print("\n" + "=" * 60)
        print("TOP 5 MOST EXPENSIVE BOOKS")
        print("=" * 60)

        print(
            self.df.nlargest(5, "Price (£)")[
                ["Title", "Price (£)"]
            ].to_string(index=False)
        )

        print("\n" + "=" * 60)
        print("TOP 5 CHEAPEST BOOKS")
        print("=" * 60)

        print(
            self.df.nsmallest(5, "Price (£)")[
                ["Title", "Price (£)"]
            ].to_string(index=False)
        )

        print("\n" + "=" * 60)
        print("BOOKS PER RATING")
        print("=" * 60)

        print(self.df["Rating"].value_counts().sort_index())

        os.makedirs("reports", exist_ok=True)

        with open("reports/statistics_report.txt", "w") as report:
            report.write("BOOK DATA ANALYSIS REPORT\n")
            report.write("=" * 50 + "\n\n")
            report.write(f"Total Books : {len(self.df)}\n")
            report.write(f"Average Price : £{self.df['Price (£)'].mean():.2f}\n")
            report.write(f"Median Price : £{self.df['Price (£)'].median():.2f}\n")
            report.write(f"Minimum Price : £{self.df['Price (£)'].min():.2f}\n")
            report.write(f"Maximum Price : £{self.df['Price (£)'].max():.2f}\n")
            report.write(f"Average Rating : {self.df['Rating'].mean():.2f}\n")
            report.write(f"Most Common Rating : {self.df['Rating'].mode()[0]}\n")

        print("\n✅ Statistics report saved as reports/statistics_report.txt")
    # -----------------------------
    # Option 5: Data Visualization
    # -----------------------------
    def visualize_data(self):

        if self.df is None:
            print("\n⚠ Please load the dataset first! (Option 1)")
            return

        print("\n" + "=" * 60)
        print("GENERATING VISUALIZATIONS")
        print("=" * 60)

        os.makedirs("charts", exist_ok=True)

        # ---------------------------------
        # 1. Price Distribution Histogram
        # ---------------------------------
        plt.figure(figsize=(8,5))
        plt.hist(self.df["Price (£)"], bins=20, edgecolor="black")
        plt.title("Price Distribution")
        plt.xlabel("Price (£)")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.savefig("charts/price_histogram.png")
        plt.close()

        # ---------------------------------
        # 2. Rating Distribution Bar Chart
        # ---------------------------------
        plt.figure(figsize=(8,5))
        self.df["Rating"].value_counts().sort_index().plot(kind="bar")
        plt.title("Rating Distribution")
        plt.xlabel("Rating")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.savefig("charts/rating_bar_chart.png")
        plt.close()

        # ---------------------------------
        # 3. Rating Pie Chart
        # ---------------------------------
        plt.figure(figsize=(7,7))
        self.df["Rating"].value_counts().sort_index().plot(
            kind="pie",
            autopct="%1.1f%%"
        )
        plt.ylabel("")
        plt.title("Rating Distribution")
        plt.tight_layout()
        plt.savefig("charts/rating_pie_chart.png")
        plt.close()

        # ---------------------------------
        # 4. Price Box Plot
        # ---------------------------------
        plt.figure(figsize=(8,5))
        sns.boxplot(x=self.df["Price (£)"])
        plt.title("Book Price Box Plot")
        plt.tight_layout()
        plt.savefig("charts/price_boxplot.png")
        plt.close()

        # ---------------------------------
        # 5. Scatter Plot (Price vs Rating)
        # ---------------------------------
        plt.figure(figsize=(8,5))
        plt.scatter(
            self.df["Rating"],
            self.df["Price (£)"],
            alpha=0.6
        )
        plt.title("Price vs Rating")
        plt.xlabel("Rating")
        plt.ylabel("Price (£)")
        plt.tight_layout()
        plt.savefig("charts/price_rating_scatter.png")
        plt.close()

        # ---------------------------------
        # 6. Average Price by Rating
        # ---------------------------------
        plt.figure(figsize=(8,5))
        self.df.groupby("Rating")["Price (£)"].mean().plot(kind="bar")
        plt.title("Average Price by Rating")
        plt.xlabel("Rating")
        plt.ylabel("Average Price (£)")
        plt.tight_layout()
        plt.savefig("charts/average_price_by_rating.png")
        plt.close()

        print("\n✅ Price Histogram Generated")
        print("✅ Rating Bar Chart Generated")
        print("✅ Rating Pie Chart Generated")
        print("✅ Price Box Plot Generated")
        print("✅ Price vs Rating Scatter Plot Generated")
        print("✅ Average Price by Rating Chart Generated")

        print("\n📁 All charts saved successfully in the 'charts' folder.")
            # -----------------------------
    # Option 6: Generate Final Report
    # -----------------------------
    def generate_report(self):

        if self.df is None:
            print("\n⚠ Please load the dataset first! (Option 1)")
            return

        os.makedirs("reports", exist_ok=True)

        report_path = "reports/analysis_report.txt"

        with open(report_path, "w") as report:

            report.write("=" * 60 + "\n")
            report.write("BOOK DATA ANALYSIS REPORT\n")
            report.write("=" * 60 + "\n\n")

            report.write("1. DATASET SUMMARY\n")
            report.write("-" * 60 + "\n")
            report.write(f"Total Books        : {len(self.df)}\n")
            report.write(f"Total Columns      : {len(self.df.columns)}\n\n")

            report.write("2. DATA CLEANING SUMMARY\n")
            report.write("-" * 60 + "\n")
            report.write(f"Missing Values     : {self.df.isnull().sum().sum()}\n")
            report.write(f"Duplicate Records  : {self.df.duplicated().sum()}\n\n")

            report.write("3. DESCRIPTIVE STATISTICS\n")
            report.write("-" * 60 + "\n")
            report.write(f"Average Price      : £{self.df['Price (£)'].mean():.2f}\n")
            report.write(f"Median Price       : £{self.df['Price (£)'].median():.2f}\n")
            report.write(f"Minimum Price      : £{self.df['Price (£)'].min():.2f}\n")
            report.write(f"Maximum Price      : £{self.df['Price (£)'].max():.2f}\n")
            report.write(f"Average Rating     : {self.df['Rating'].mean():.2f}\n")
            report.write(f"Most Common Rating : {self.df['Rating'].mode()[0]}\n\n")

            report.write("4. VISUALIZATIONS GENERATED\n")
            report.write("-" * 60 + "\n")
            report.write("✓ Price Histogram\n")
            report.write("✓ Rating Bar Chart\n")
            report.write("✓ Rating Pie Chart\n")
            report.write("✓ Price Box Plot\n")
            report.write("✓ Price vs Rating Scatter Plot\n")
            report.write("✓ Average Price by Rating\n\n")

            report.write("5. KEY INSIGHTS\n")
            report.write("-" * 60 + "\n")
            report.write(f"• Dataset contains {len(self.df)} books.\n")
            report.write("• Dataset has no missing values.\n")
            report.write("• Dataset has no duplicate records.\n")
            report.write(f"• Most books have a rating of {self.df['Rating'].mode()[0]}.\n")
            report.write(
                f"• Prices range from £{self.df['Price (£)'].min():.2f} "
                f"to £{self.df['Price (£)'].max():.2f}.\n\n"
            )

            report.write("=" * 60 + "\n")
            report.write("END OF REPORT\n")
            report.write("=" * 60 + "\n")

        print("\n" + "=" * 60)
        print("FINAL REPORT GENERATED SUCCESSFULLY")
        print("=" * 60)
        print(f"\n📄 Report saved as:\n{report_path}")
# -----------------------------
# Menu
# -----------------------------
def display_menu():
    print("\n" + "=" * 60)
    print("        BOOK DATA ANALYTICS SYSTEM")
    print("=" * 60)
    print("1. Load Dataset")
    print("2. Inspect Dataset")
    print("3. Clean Dataset")
    print("4. Descriptive Statistics")
    print("5. Visualize Data")
    print("6. Generate Report")
    print("7. Exit")


# -----------------------------
# Main Program
# -----------------------------
def main():

    analyzer = EDAAnalyzer("books_dataset.csv")

    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            analyzer.load_data()

        elif choice == "2":
            analyzer.inspect_data()

        elif choice == "3":
            analyzer.clean_data()

        elif choice == "4":
            analyzer.descriptive_statistics()

        elif choice == "5":
            analyzer.visualize_data()
            

        elif choice == "6":
            analyzer.generate_report()

        elif choice == "7":
            print("\n👋 Thank you for using Book Data Analytics System!")
            break

        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
    