# Store station details for a survey benchmark in Nyeri
station_id = "BM-NYR-01"
point_number = 1
easting = 268610.456
northing = 9959012.804
ground_elev = 1824.60
instrument_height = 1.54
is_fixed = True

# Perfom arithmetic using stored variables
optical_center_elev = ground_elev + instrument_height

#Display a clean report using f-strings
print(f"Point #{point_number} | station ID: {station_id}")
print(f"Coordinates (E, N): {easting:.2f} m, {northing:.2f} m")
print(f"Ground Elevation: {ground_elev} m")
print(f"Optical Center Elevation: {optical_center_elev} m")
print(f"Survey Control Fixed: {is_fixed}")






