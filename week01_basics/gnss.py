#User input
point_id = input("Enter Point_ID (e.g.,BM01): ").strip().upper()
fix_status = input("Whats the fix status? (e.g., Fixed, Float, Single): ").strip().title()
pdop = float(input("Enter the PDOP (e.g., 1.4): "))
satellites = int(input("How many satellites? (e.g.,14): "))

# Quality control Decision
if fix_status != "Fixed" or satellites < 8 or pdop > 4.0:
    status = "REJECTED: Re-observe point immediately."
elif fix_status == "Fixed" and pdop <= 2.0 and satellites >= 12:
    status = "High Precision: Approved for Control Network"
else:
    status = "Acceptable: Approved for topographic detail"


print(f"Point_ID: {point_id}")    
print(f"Fix Status: {fix_status}")
print(f"PDOP: {pdop:.1f}")
print(f"Number of satellites: {satellites}")
print(f"Status: {status}")








