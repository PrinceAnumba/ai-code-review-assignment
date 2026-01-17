def average_valid_measurements(values):
    if not values:
        return 0.0

    valid_measurements = []
    
    for v in values:
        if v is not None:
            try:               
                valid_measurements.append(float(v)) # Handle potential mixed types/strings safely
                
            except (ValueError, TypeError):              
                continue # Skip values that cannot be converted to a float

    if not valid_measurements:
        return 0.0

    return sum(valid_measurements) / len(valid_measurements)