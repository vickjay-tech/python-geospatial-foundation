site_name = input(f"Enter the Site Name (e.g.,Njengu Dam Embakment): ").strip().title()
delta_h = float(input(f"Enter the Elevation Change: "))
horizontal_dist = float(input(f"Enter the Horizontal Distance in metres "))

if horizontal_dist <= 0:
    print(f"Invalid Distance(Distance cannot be zero!)")
else:
    slope_percent = (delta_h / horizontal_dist) * 100

    if slope_percent < 0:
        terrain = "DownSlope (Negative Gradient)"
    elif 0 < slope_percent <= 5:
        terrain = "Flat / Gentle (Ideal for construction)" 
    elif slope_percent > 5 and slope_percent <= 15:
        terrain = "Moderate Slope (Requires minor grading)"
    elif 15 < slope_percent <= 30:
        terrain = "Steep Slope (High erosion risk)"
    else:
        terrain = "Extreme Escarpment (Unsuitable for standard building)"
    
    banner = "--- SLOPE ANALYSIS: " + site_name + " ---"
    print(banner)
    print(f"Gradient Slope Percentage: {slope_percent:.1f} %")
    print(f"Terrain: {terrain}")













