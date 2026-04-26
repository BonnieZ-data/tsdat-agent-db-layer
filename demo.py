from query_api import get_variables, get_observations, get_summary


def main():
    print("Tsdat Agent Database Layer Demo")
    print("=" * 40)

    print("\nAvailable variables:")
    variables = get_variables()
    for variable in variables:
        print(f"- {variable[0]}")

    variable_name = "mean_wave_height"

    print(f"\nFirst observations for {variable_name}:")
    observations = get_observations(variable_name, limit=5)
    for time, value in observations:
        print(f"{time}: {value}")

    minimum, maximum, average = get_summary(variable_name)

    print(f"\nSummary for {variable_name}:")
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
    print(f"Average: {average}")


if __name__ == "__main__":
    main()