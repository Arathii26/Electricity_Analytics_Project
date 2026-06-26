
def display_header():

    project_name = "Smart Electricity Consumption Analytics System"

    print("=" * 60)
    print(project_name.upper())
    print("=" * 60)


def collect_consumption_data():

    consumption_data = []

    for day in range(1, 8):

        consumption = float(
            input(f"Enter Day {day} consumption (kWh): ")
        )

        consumption_data.append(consumption)

    return consumption_data


def save_data(week_number, consumption_data):

    file = open("electricity_data.txt", "a")

    file.write(f"\nWEEK{week_number}\n")

    for day in range(len(consumption_data)):

        file.write(
            f"Day {day + 1},{consumption_data[day]}\n"
        )

    file.close()


def display_statistics(consumption_data):

    total_consumption = sum(consumption_data)

    average_consumption = round(
        total_consumption / len(consumption_data),
        2
    )

    highest_consumption = max(consumption_data)

    highest_days = []

    for day in range(len(consumption_data)):

        if consumption_data[day] == highest_consumption:

            highest_days.append(day + 1)

    lowest_consumption = min(consumption_data)

    lowest_days = []

    for day in range(len(consumption_data)):

        if consumption_data[day] == lowest_consumption:

            lowest_days.append(day + 1)

    print("\nConsumption Data Collected:")
    print(consumption_data)

    print(
        "\nTotal Consumption:",
        total_consumption,
        "kWh"
    )

    print(
        "Average Daily Consumption:",
        average_consumption,
        "kWh"
    )

    print(
        "Highest Consumption:",
        highest_consumption,
        "kWh"
    )

    print(
        "Highest Consumption Days:",
        highest_days
    )

    print(
        "Lowest Consumption:",
        lowest_consumption,
        "kWh"
    )

    print(
        "Lowest Consumption Days:",
        lowest_days
    )

    return average_consumption


def trend_analysis(consumption_data):

    print("\nTREND ANALYSIS")

    for day in range(1, len(consumption_data)):

        previous = consumption_data[day - 1]

        current = consumption_data[day]

        if current > previous:

            print(f"Day {day + 1}: Increased")

        elif current < previous:

            print(f"Day {day + 1}: Decreased")

        else:

            print(f"Day {day + 1}: No Change")


def display_category(average_consumption):

    print("\nCONSUMPTION CATEGORY")

    if average_consumption < 10:

        category = "Low"

    elif average_consumption <= 20:

        category = "Moderate"

    else:

        category = "High"

    print("Category:", category)

    return category


def display_insights(category):

    print("\nSMART INSIGHT")

    if category == "Low":

        print(
            "Your electricity consumption is efficient."
        )

    elif category == "Moderate":

        print(
            "Your electricity consumption is within a moderate range."
        )

        print(
            "Continue monitoring your usage and maintain energy-efficient habits."
        )

    else:

        print(
            "Your electricity consumption is high."
        )

        print(
            "Consider reducing unnecessary appliance usage to lower your electricity bill."
        )


def main():

    display_header()

    week_number = input(
        "\nEnter Week Number (Example: 1, 2, 3): "
    )

    consumption_data = collect_consumption_data()

    save_data(
        week_number,
        consumption_data
    )

    average_consumption = display_statistics(
        consumption_data
    )

    trend_analysis(consumption_data)

    category = display_category(
        average_consumption
    )

    display_insights(category)

    print("\nData saved successfully!")


if __name__ == "__main__":

    main()

