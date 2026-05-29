import matplotlib.pyplot as plt

def create_visualization(df):

    print("Creating charts and reports...")

    # Create bar chart
    df['salary'].plot(kind='bar')

    plt.title("Employee Salary Report")

    plt.xlabel("Employee Index")

    plt.ylabel("Salary")

    # Save graph
    plt.savefig('reports/summary.png')

    # Create HTML report
    html = df.to_html()

    with open('reports/report.html', 'w') as f:
        f.write(html)

    print("Reports generated successfully.")