"""
Bar chart of total spending per category
"""

from transactions import CATEGORIES, CURRENCY
import matplotlib.pyplot as plt

BAR_COLOUR = "#257de0"
TEXT_COLOUR = "#191919"
AXIS_COLOUR = "#666666"

def total_by_category(transactions):
    """Add up  spending in each category"""
    totals = {}
    for transaction in transactions:
        category = transaction["category"]
        if category not in totals:
            totals[category] = 0
        totals[category] += transaction["amount"]
    return totals

def show_category_chart(data):
    """Chart of total spending per category"""
    
    totals = total_by_category(data["transactions"])
    labels = []
    values = []
    for category in CATEGORIES:
        if category in totals:
            labels.append(category)
            values.append(totals[category])

    figure, axes = plt.subplots(figsize=(8, 4))
    axes.barh(labels, values, color=BAR_COLOUR, height=0.6)
    axes.invert_yaxis()   # first category at the top

    for position, value in enumerate(values):
        axes.text(value, position, f"  {CURRENCY}{value:.2f}",
                  va="center", color=TEXT_COLOUR)

    axes.set_title("Total spending by category", color=TEXT_COLOUR, loc="left")
    axes.set_xlabel(f"Amount ({CURRENCY})", color=AXIS_COLOUR)
    axes.tick_params(colors=AXIS_COLOUR)

    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    axes.margins(x=0.2)   # leave room for the amount labels

    figure.tight_layout()
    plt.show()