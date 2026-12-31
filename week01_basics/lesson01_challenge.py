# Computing Horizontal Distance, Elevation Difference and Percentage Gradient between two points
bcn_a_easting = 268500.00
bcn_a_northing = 9958900.00
bcn_a_elev = 1810.25
bcn_b_easting = 268560.00
bcn_b_northing = 9958980.00
bcn_b_elev = 1816.25

# Computing the differences
delta_e = bcn_b_easting - bcn_a_easting
delta_n = bcn_b_northing - bcn_a_northing
delta_h = bcn_b_elev - bcn_a_elev
horizontal_dist = (delta_e ** 2 + delta_n ** 2) ** 0.5
gradient_percentage = (delta_h / horizontal_dist) * 100


print(f"Horizontal Distance: {horizontal_dist:.2f} m")
print(f"Gradient Percentage: {gradient_percentage:.2f} %")
















