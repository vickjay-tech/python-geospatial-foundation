# Land Slope and Road Design Classifier
segment_ID = input("Enter segemnt_ID (e.g., SEG01): ")
horizontal_distance = float(input("Enter the Horizontal Distance: "))
delta_h = float(input("Enter Delta_h: "))

# Calculating the Gradient Percentage
gradient_percentage = (abs(delta_h) / horizontal_distance) * 100

# Conditional Statements for terrain
if gradient_percentage < 2.0:
    terrain = "Flat Terrain — Add longitudinal side drains to prevent water pooling"
elif 2.0 <= gradient_percentage <= 8.0:
    terrain = "Gentle to Rolling — Standard road gradient"
elif 8.0 <= gradient_percentage <= 15.0:
    terrain = "Steep Grade — Requires erosion protection and speed warning signs"
else:
    terrain = "Extreme Grade — Redesign alignment or introduce switchbacks"

# Condition for delta_h
if delta_h > 0:
    direction = "Uphill"
elif delta_h < 0:
    direction = "Downhill"
else:
    direction = "Level"

# Printing the outputs
print(f"Segment ID: {segment_ID}")
print(f"Direction: {direction}")
print(f"Gradient Percentage: {gradient_percentage:.2f} %")
print(f"Engineering Recommendations: {terrain}")
