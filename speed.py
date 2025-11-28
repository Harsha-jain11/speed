def calculate_speed(distance, time):
    if time <= 0:
        raise ValueError("Time must be greater than zero.")
    return distance / time


def main():
    distance = float(input("Enter distance traveled (km): "))
    time = float(input("Enter time taken (hrs): "))
    try:
        speed = calculate_speed(distance, time)
        print(f"Speed: {speed:.2f} km/h")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
