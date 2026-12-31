# Ask the user for a survey station`s elevation and Gps fix status
station_name = input("Enter station name: ")
elevation = float(input("Enter ground elevation in metres: "))
pdop = float(input("Enter GPS PDOP vaue (e.g., 1.4): "))

# Check GPS signal precision using conditional logic
if pdop <= 2.0:
    quality_status = "High Precision (Accepted)"
elif pdop <= 5.0:
    quality_status = "Moderate Precision (Review Required)"
else:
    quality_status = "Poor Precision (Reject & Re-observe)"

# Check elevation zone
if elevation < 0:
    zone = "Below Sea Level"
elif elevation < 1500:
    zone = "Lowland / Midland Zone"
else:
    zone = "Highland Zone"

# Display the automated quality report
print("\n---GPS Observation Check---")
print(f"Station: {station_name}")
print(f"Elevation: {elevation:.2f} m ({zone})")
print(f"PDOP {pdop:.1f} -> {quality_status}")
