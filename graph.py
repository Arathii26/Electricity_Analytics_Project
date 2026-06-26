import matplotlib.pyplot as plt

file = open("electricity_data.txt", "r")

data = file.read()

file.close()

lines = data.split("\n")

weekly_data = []

current_week = []

for line in lines:

    if line != "":

        if "WEEK" in line:

            if len(current_week) > 0:

                weekly_data.append(current_week)

                current_week = []

        else:

            parts = line.split(",")

            if len(parts) == 2:

                consumption = float(parts[1])

                current_week.append(consumption)

if len(current_week) > 0:

    weekly_data.append(current_week)

weeks = []

average_consumption = []

week_number = 1

for week in weekly_data:

    weeks.append(f"Week {week_number}")

    average = round(
        sum(week) / len(week),
        2
    )

    average_consumption.append(average)

    week_number += 1

plt.plot(
    weeks,
    average_consumption,
    marker="o",
    linewidth=2,
    markersize=8
)

plt.title("Weekly Electricity Consumption")

plt.xlabel("Weeks")

plt.ylabel("Average Consumption (kWh)")

plt.grid(True)
for i in range(len(weeks)):

    plt.text(
         weeks[i],
         average_consumption[i] + 0.2,
         average_consumption[i]
    )

plt.savefig("consumption_graph.png")

plt.show()