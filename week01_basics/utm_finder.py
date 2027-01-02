# Asking user for Information
location = input("Enter your Location: ")
longitude = float(input("Enter the longitude: "))


# Conditionals
if longitude < 33.9 or longitude > 41.9:
    zone = "Outside Kenyan Boundaries!"
elif 33.9 <= longitude <= 36.0:
    zone = "UTM Zone 36N/S"
else:
    zone = "UTM Zone 37N/S"
    
# Output
print(f"Location: {location} ({longitude} °E) -> {zone}")














