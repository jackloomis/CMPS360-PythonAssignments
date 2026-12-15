def calcAvg(values):
    return sum(values.values()) / len(values)

def convertToCelsius(value):
    return (value - 32) / 1.8

def convertToFahrenheit(value):
    return (value * 1.8) + 32

def getTempScale():
    while True:
        convertTo = input("Enter the desired output temperature scale (F/C): ")

        if convertTo.lower() in ("f", "c"):
            return convertTo.lower()
        else:
            print("Error: output temperature scale must be F or C")

def getTemp(day):
    while True:
        try:
            temp = float(input(f"Enter {day}'s temperature: "))
            return temp
        except ValueError:
            print("Error: temperature must be in number format")

def printResults(values, convertTo):
    print("Converted Temperatures:")

    for day, temp in values.items():
        print(f"{day}: {temp:.2f}{chr(176)} {convertTo.upper()}")

    print(f"Average Temperature: {calcAvg(values):.2f}{chr(176)} {convertTo.upper()}")

    

def main():
    print("Weekly Temperature Scale Conversion and Average Temperature")
    convertTo = getTempScale()

    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    weekTemps = {}

    for day in days:
        weekTemps[day] = getTemp(day)

    if convertTo == "f":
        weekTemps = {day: convertToCelsius(temp) for day, temp in weekTemps.items()}
        printResults(weekTemps, convertTo)
    elif convertTo == "c":
        weekTemps = {day: convertToFahrenheit(temp) for day, temp in weekTemps.items()}
        printResults(weekTemps, convertTo)

if __name__ == "__main__":
    main()