file = open("electricity_data.txt", "r")

data = file.read()

file.close()

lines = data.split("\n")

all_consumptions = []

for line in lines:

    if line != "":

        parts = line.split(",")

        if len(parts) == 2:

            consumption = float(parts[1])

            all_consumptions.append(consumption)

print("Historical Consumption Data:")
print(all_consumptions)

highest_consumption = max(all_consumptions)

lowest_consumption = min(all_consumptions)

average_consumption = round(
    sum(all_consumptions) / len(all_consumptions),
    2
)

print(
    "\nHighest Historical Consumption:",
    highest_consumption,
    "kWh"
)

print(
    "Lowest Historical Consumption:",
    lowest_consumption,
    "kWh"
)

print(
    "Average Historical Consumption:",
    average_consumption,
    "kWh"
)

highest_positions = []

for index in range(len(all_consumptions)):

    if all_consumptions[index] == highest_consumption:

        highest_positions.append(index + 1)

print(
    "Highest Consumption Positions:",
    highest_positions
)

print("\nHighest Consumption Occurred On:")

for position in highest_positions:

    week = ((position - 1) // 7) + 1

    day = position % 7

    if day == 0:

        day = 7

    print(
        f"Week {week} Day {day}"
    )

lowest_positions = []

for index in range(len(all_consumptions)):

    if all_consumptions[index] == lowest_consumption:

        lowest_positions.append(index + 1)

print(
    "Lowest Consumption Positions:",
    lowest_positions
)

print("\nLowest Consumption Occurred On:")

for position in lowest_positions:

    week = ((position - 1) // 7) + 1

    day = position % 7

    if day == 0:

        day = 7

    print(
        f"Week {week} Day {day}"
    )

print(
    "\nAverage Historical Consumption:",
    average_consumption,
    "kWh"
)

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

print("\nWEEKLY AVERAGE REPORT")

weekly_averages=[]

week_number = 1

for week in weekly_data:

    average = round(
        sum(week) / len(week),
        2
    )
    weekly_averages.append(average)

    print(
        f"Week {week_number}: {average} kWh"
    )

    week_number += 1

print("\nWEEKLY TREND REPORT")

for i in range(1, len(weekly_averages)):

    previous = weekly_averages[i - 1]

    current = weekly_averages[i]

    if current > previous:

        print(
            f"Week {i} -> Week {i + 1}: Increased"
        )

    elif current < previous:

        print(
            f"Week {i} -> Week {i + 1}: Decreased"
        )

    else:

        print(
            f"Week {i} -> Week {i + 1}: No Change"
        )

    print("\nPROJECT SUMMARY")

print(
    "Total Weeks Recorded:",
    len(weekly_data)
)

print(
    "Highest Historical Consumption:",
    highest_consumption,
    "kWh"
)

print(
    "Lowest Historical Consumption:",
    lowest_consumption,
    "kWh"
)

print(
    "Average Historical Consumption:",
    average_consumption,
    "kWh"
)