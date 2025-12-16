import matplotlib.pyplot as plt

def generate_chart(total_income, total_expense):
    labels = ["Income", "Expense"]
    values = [total_income, total_expense]

    plt.bar(labels, values)
    plt.title("Income vs Expense")
    plt.savefig("static/chart.png")
    plt.close()
