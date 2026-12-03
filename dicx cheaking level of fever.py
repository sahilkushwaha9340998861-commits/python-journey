categories = {
    "Normal": 0,
    "Mild Fever": 0,
    "High Fever": 0
}

total_temperature = 0
num_patients = int(input("Enter the number of patients: "))

for i in range(1, num_patients + 1):
    temp = float(input(f"Enter temperature for patient {i} (°C): "))
    total_temperature += temp

    if temp < 37:
        classification = "Normal"
        categories["Normal"] += 1
    elif 37 <= temp <= 38:
        classification = "Mild Fever"
        categories["Mild Fever"] += 1
    else:
        classification = "High Fever"
        categories["High Fever"] += 1

    print(f"Patient {i}: {classification}")

print("\n--- SUMMARY ---")
for category, count in categories.items():
    print(f"{category}: {count}")

if num_patients > 0:
    print(f"Average Temperature: {total_temperature / num_patients:.2f}°C")
