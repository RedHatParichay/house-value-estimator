def estimate_house_value(size_sqft, num_bedrooms):

    # Assume a base price per square foot = 92, a fixed weight 
    # New value is current value + base price/sqft * sqft 
    # More bedrooms = higher value, another fixed weight 

    value = 50000  # base value

    value = value + (size_sqft * 92)

    value = value + (num_bedrooms * 10000)

    return value

# Estimate value of home with 3800 sqft and 5 bedrooms
# Actual value is 450,000
value = estimate_house_value(3800, 5)

print(f"Estimated house value: ${value:,.2f}")

