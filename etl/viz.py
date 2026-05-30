import matplotlib.pyplot as plt
import os

def create_visualization(df):

    print("Generating visualization...")

    os.makedirs("reports/charts", exist_ok=True)

    plt.figure(figsize=(8, 5))

    plt.bar(df["name"], df["salary"])

    plt.title("Salary by Employee")
    plt.xlabel("Employee")
    plt.ylabel("Salary")

    plt.tight_layout()

    plt.savefig("reports/charts/summary.png")

    plt.close()

    print("Chart saved successfully.")