import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class DataVisualizer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    # -----------------------------
    # Load Dataset
    # -----------------------------
    def load_dataset(self):

        try:
            self.df = pd.read_csv(self.file_path)

            print("=" * 60)
            print("BOOK DATA VISUALIZATION")
            print("=" * 60)
            print("✅ Dataset Loaded Successfully")
            print(f"Rows    : {self.df.shape[0]}")
            print(f"Columns : {self.df.shape[1]}")

            os.makedirs("charts", exist_ok=True)

        except Exception as e:
            print("Error:", e)

    # -----------------------------
    # Histogram
    # -----------------------------
    def price_histogram(self):

        print("\n📊 Generating Price Histogram...")

        plt.figure(figsize=(8,5))
        plt.hist(
            self.df["Price (£)"],
            bins=20,
            edgecolor="black"
        )

        plt.title("Price Distribution")
        plt.xlabel("Price (£)")
        plt.ylabel("Number of Books")

        plt.tight_layout()
        plt.savefig("charts/price_histogram.png")
        plt.close()

        print("✅ Saved")

    # -----------------------------
    # Rating Bar Chart
    # -----------------------------
    def rating_bar_chart(self):

        print("\n📈 Generating Rating Bar Chart...")

        plt.figure(figsize=(8,5))

        self.df["Rating"].value_counts().sort_index().plot(
            kind="bar"
        )

        plt.title("Rating Distribution")
        plt.xlabel("Rating")
        plt.ylabel("Count")

        plt.tight_layout()
        plt.savefig("charts/rating_bar_chart.png")
        plt.close()

        print("✅ Saved")

    # -----------------------------
    # Rating Pie Chart
    # -----------------------------
    def rating_pie_chart(self):

        print("\n🥧 Generating Rating Pie Chart...")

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

        print("✅ Saved")
        # -----------------------------
    # Price Box Plot
    # -----------------------------
    def price_boxplot(self):

        print("\n📦 Generating Price Box Plot...")

        plt.figure(figsize=(8,5))
        sns.boxplot(x=self.df["Price (£)"])

        plt.title("Price Box Plot")

        plt.tight_layout()
        plt.savefig("charts/price_boxplot.png")
        plt.close()

        print("✅ Saved")

    # -----------------------------
    # Scatter Plot
    # -----------------------------
    def scatter_plot(self):

        print("\n📉 Generating Scatter Plot...")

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

        print("✅ Saved")

    # -----------------------------
    # Average Price by Rating
    # -----------------------------
    def average_price_chart(self):

        print("\n📊 Generating Average Price by Rating...")

        plt.figure(figsize=(8,5))

        self.df.groupby("Rating")["Price (£)"].mean().plot(
            kind="bar"
        )

        plt.title("Average Price by Rating")
        plt.xlabel("Rating")
        plt.ylabel("Average Price (£)")

        plt.tight_layout()
        plt.savefig("charts/average_price_by_rating.png")
        plt.close()

        print("✅ Saved")

    # -----------------------------
    # Generate All Charts
    # -----------------------------
    def generate_all(self):

        self.load_dataset()

        self.price_histogram()
        self.rating_bar_chart()
        self.rating_pie_chart()
        self.price_boxplot()
        self.scatter_plot()
        self.average_price_chart()

        print("\n" + "=" * 60)
        print("🎉 ALL VISUALIZATIONS GENERATED SUCCESSFULLY")
        print("=" * 60)
        print("\nCharts have been saved in the 'charts' folder.")


# -----------------------------
# Main Function
# -----------------------------
def main():

    visualizer = DataVisualizer("books_dataset.csv")
    visualizer.generate_all()


if __name__ == "__main__":
    main()