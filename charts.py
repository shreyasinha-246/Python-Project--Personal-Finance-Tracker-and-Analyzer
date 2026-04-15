# charts.py
# This file creates visual bar charts
# It uses Matplotlib to draw the chart

import matplotlib.pyplot as plt
# matplotlib is a library for creating charts and graphs
# pyplot is the specific module for drawing plots

import analytics
# import our analytics file to get the calculated data

def show_bar_chart():
    # This function draws a bar chart of category wise spending

    categories, amounts = analytics.get_category_spending()
    # get the two lists from analytics.py
    # categories = ["Food", "Rent", "Transport"]
    # amounts    = [500, 5000, 350]

    if not categories:
        print("No expense data to show!")
        return
    # if lists are empty stop the function
    # nothing to draw if there are no expenses

    plt.figure(figsize=(8, 5))
    # create a new chart window
    # figsize=(8,5) = 8 inches wide, 5 inches tall

    plt.bar(categories, amounts, color="skyblue")
    # draw the bar chart
    # categories = labels on X axis (bottom)
    # amounts = height of each bar
    # color = color of the bars

    plt.title("Spending by Category")
    # title at the top of the chart

    plt.xlabel("Category")
    # label for X axis (horizontal)

    plt.ylabel("Amount (Rs.)")
    # label for Y axis (vertical)

    plt.tight_layout()
    # automatically adjusts spacing so nothing gets cut off

    plt.show()
    # display the chart on screen
    # opens a new window with the chart