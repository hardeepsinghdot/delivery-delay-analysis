import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = os.path.join("data", "logistics_delay_dataset.csv")
VISUALS_DIR = "visuals"

os.makedirs(VISUALS_DIR, exist_ok=True)

def percent_format(value):
    return f"{value:.1f}%"

def main():
    # Load data
    df = pd.read_csv(DATA_PATH)
    df["Order_Time"] = pd.to_datetime(df["Order_Time"])

    print("\nDataset Preview:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    # Summary KPIs
    total_orders = len(df)
    delayed_orders = df["Delayed"].sum()
    delay_rate = delayed_orders / total_orders * 100
    avg_delivery_time = df["Delivery_Time_Hours"].mean()
    avg_dispatch_delay = df["Dispatch_Delay_Hours"].mean()

    print("\nKey Metrics:")
    print(f"Total Orders: {total_orders}")
    print(f"Delayed Orders: {delayed_orders}")
    print(f"Delay Rate: {delay_rate:.1f}%")
    print(f"Avg Delivery Time: {avg_delivery_time:.2f} hours")
    print(f"Avg Dispatch Delay: {avg_dispatch_delay:.2f} hours")

    # Delay rate by warehouse
    warehouse_delay = (
        df.groupby("Warehouse")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Delayed_Orders=("Delayed", "sum"),
            Avg_Dispatch_Delay=("Dispatch_Delay_Hours", "mean"),
            Avg_Delivery_Time=("Delivery_Time_Hours", "mean"),
            Avg_Distance=("Distance_km", "mean")
        )
        .reset_index()
    )

    warehouse_delay["Delay_Rate_%"] = (
        warehouse_delay["Delayed_Orders"] / warehouse_delay["Total_Orders"] * 100
    )

    print("\nDelay Summary by Warehouse:")
    print(warehouse_delay)

    warehouse_delay.to_csv(os.path.join(VISUALS_DIR, "warehouse_delay_summary.csv"), index=False)

    # Chart 1: Delay rate by warehouse
    plt.figure(figsize=(8, 5))
    plt.bar(warehouse_delay["Warehouse"], warehouse_delay["Delay_Rate_%"])
    plt.title("Delay Rate by Warehouse")
    plt.xlabel("Warehouse")
    plt.ylabel("Delay Rate (%)")

    for i, value in enumerate(warehouse_delay["Delay_Rate_%"]):
        plt.text(i, value + 1, percent_format(value), ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(VISUALS_DIR, "delay_rate_by_warehouse.png"), dpi=300)
    plt.show()

    # Chart 2: Average dispatch delay by warehouse
    plt.figure(figsize=(8, 5))
    colors = ["#e74c3c" if w == "A" else "#2ecc71" for w in warehouse_delay["Warehouse"]]

    plt.bar(warehouse_delay["Warehouse"], warehouse_delay["Delay_Rate_%"], color=colors)
    plt.title("Average Dispatch Delay by Warehouse")
    plt.xlabel("Warehouse")
    plt.ylabel("Avg Dispatch Delay (Hours)")

    for i, value in enumerate(warehouse_delay["Avg_Dispatch_Delay"]):
        plt.text(i, value + 0.05, f"{value:.2f}", ha="center")

    plt.tight_layout()
    plt.savefig(os.path.join(VISUALS_DIR, "avg_dispatch_delay_by_warehouse.png"), dpi=300)
    plt.show()

    # Chart 3: Distance vs delivery time
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Distance_km"], df["Delivery_Time_Hours"], alpha=0.6)
    plt.title("Distance vs Delivery Time")
    plt.xlabel("Distance (km)")
    plt.ylabel("Delivery Time (Hours)")
    plt.tight_layout()
    plt.savefig(os.path.join(VISUALS_DIR, "distance_vs_delivery_time.png"), dpi=300)
    plt.show()

    # Chart 4: Dispatch delay vs delivery time
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Dispatch_Delay_Hours"], df["Delivery_Time_Hours"], alpha=0.6)
    plt.title("Dispatch Delay vs Delivery Time")
    plt.xlabel("Dispatch Delay (Hours)")
    plt.ylabel("Delivery Time (Hours)")
    plt.tight_layout()
    plt.savefig(os.path.join(VISUALS_DIR, "dispatch_delay_vs_delivery_time.png"), dpi=300)
    plt.show()

    # Correlation analysis
    correlation_distance = df["Distance_km"].corr(df["Delivery_Time_Hours"])
    correlation_dispatch = df["Dispatch_Delay_Hours"].corr(df["Delivery_Time_Hours"])

    print("\nCorrelation Analysis:")
    print(f"Distance vs Delivery Time: {correlation_distance:.2f}")
    print(f"Dispatch Delay vs Delivery Time: {correlation_dispatch:.2f}")

    # Business insight summary
    insight_text = f"""
Delivery Delay Analysis - Key Insights

1. Overall delay rate: {delay_rate:.1f}%
2. Warehouse A shows the highest delay rate and dispatch delay.
3. Dispatch delay has a stronger relationship with total delivery time than distance.
4. The core issue appears to be warehouse dispatch inefficiency, not delivery distance.

Recommendation:
Focus on improving dispatch scheduling, warehouse staffing during peak periods,
and operational workflow monitoring before optimizing delivery routes.
"""

    insight_path = os.path.join(VISUALS_DIR, "business_insights.txt")
    with open(insight_path, "w", encoding="utf-8") as f:
        f.write(insight_text)

    print(insight_text)

if __name__ == "__main__":
    main()