def c_to_f(c): return (c * 9/5) + 32
def f_to_c(f): return (f - 32) * 5/9
def km_to_mi(km): return km * 0.621371
def mi_to_km(mi): return mi / 0.621371

CONVERSIONS = {
    "1": ("Celsius to Fahrenheit", c_to_f, "°F"),
    "2": ("Fahrenheit to Celsius", f_to_c, "°C"),
    "3": ("Kilometers to Miles", km_to_mi, "mi"),
    "4": ("Miles to Kilometers", mi_to_km, "km"),
}

if __name__ == "__main__":
    for key, (label, _, _) in CONVERSIONS.items():
        print(f"{key}. {label}")
    choice = input("Choose conversion (1-4): ").strip()
    if choice in CONVERSIONS:
        val = float(input("Enter value: "))
        _, func, unit = CONVERSIONS[choice]
        print(f"Result: {func(val):.2f} {unit}")
    else:
        print("Invalid choice.")
