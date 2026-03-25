print("Temperature or Measuring Conversions? Please choose one and type it in.")
t_or_m = str(input())
if t_or_m == "Temperature":
    print("Type in your number.")
    first_number = float(input())
    print("Which scale is this number currently on? Write F for Farenheit, C for Celcuis, K for Kelvin, R of Rankine.")
    number_type = str(input())
    print("Write what scale you would like to convert to: F, C, K, R.")
    scale_wanted = str(input())
    if number_type == "F" and scale_wanted == "C":
        result = (first_number - 32) * 5/9 
        print(f"The conversion is equal to: {result} C.")
    if number_type == "C" and scale_wanted == "F":
        result = (first_number * 9/5 ) + 32
        print(f"The conversion is equal to: {result} F.")
    if number_type == "C" and scale_wanted == "K":
        result = first_number + 273.15
        print(f"The conversion is equal to: {result} K.")
    if number_type == "F" and scale_wanted == "K":
        result = ((first_number - 32) * 5/9) + 273.15
        print(f"The conversion is equal to: {result} K.")
    if number_type == "K" and scale_wanted == "C":
        result = first_number - 273.15
        print(f"The conversion is equal to: {result} C.")
    if number_type == "K" and scale_wanted == "F":
        celius_for_kelvin = first_number - 273.15
        result = (celius_for_kelvin * 1.8) + 32
        print(f"The conversion is equal to: {result} F.")
    if number_type == "F" and scale_wanted == "F":
        print(f"The conversion is equal to {first_number} F, you idiot.")
    if number_type == "C" and scale_wanted == "C":
        print(f"The conversion is equal to {first_number} C, you idiot.")
    if number_type == "K" and scale_wanted == "K":
        print(f"The conversion is equal to {first_number} K, you idiot.")
    if number_type == "R" and scale_wanted == "F":
        result = first_number - 459.67
        print(f"The conversion is equal to: {result} F.")
    if number_type == "R" and scale_wanted == "C":
        result = (first_number - 491.67) * 5/9
        print(f"The conversion is equal to: {result} C.")
    if number_type == "R" and scale_wanted == "R":
        print(f"The conversion is equal to {first_number} R, you idiot.")
    if number_type == "F" and scale_wanted == "R":
        result = first_number + 459.67
        print(f"The conversion is equal to: {result} R.")
    if number_type == "C" and scale_wanted == "R":
        result = first_number * 9/5 + 491.67
        print(f"The conversion is equal to: {result} R.")
if t_or_m == "Measuring":
    print("Type in your number")
    first_number = float(input())
    print("What is your scale? IN for inches, FT for feet, Y for yards, M for meters, C for centimeters, or KM for kilometers.")
    first_scale = str(input())
    print("What scale are you converting to? (IN, FT, Y, M, C, or KM)")
    scale_wanted = str(input())
    if first_scale == "IN" and scale_wanted == "FT":
        result = first_number / 12
        print(f"The conversion is equal to {result} FT.")
    if first_scale == "IN" and scale_wanted == "Y":
        result = first_number /36
        print(f"The conversion is equal to {result} Y.")
    if first_scale == "IN" and scale_wanted == "M":
        result = first_number / 39.37
        print(f"The conversion is equal to {result} M.")
    if first_scale == "IN" and scale_wanted == "C":
        result = first_number * 2.54
        print(f"The conversion is equal to {result} C.")
    if first_scale == "IN" and scale_wanted == "KM":
        result = first_number / 39370.08
        print(f"The conversion is equal to {result} KM.")
    if first_scale == "IN" and scale_wanted == "IN":
        result = first_number
        print(f"The conversion is equal to {result} IN, you idiot.")
    if first_scale == "FT" and scale_wanted == "IN":
        result = first_number * 12
        print(f"The conversion is equal to {result} IN.")
    if first_scale == "FT" and scale_wanted == "FT":
        result = first_number 
        print(f"The conversion is equal to {result} FT, you idiot.")
    if first_scale == "FT" and scale_wanted == "Y":
        result = first_number * 3
        print(f"The conversion is equal to {result} Y.")
    if first_scale == "FT" and scale_wanted == "M":
        result = first_number / 3.281
        print(f"The conversion is equal to {result} M.")
    if first_scale == "FT" and scale_wanted == "C":
        result = first_number * 30.48
        print(f"The conversion is equal to {result} C.")
    if first_scale == "FT" and scale_wanted == "KM":
        result = first_number / 3281
        print(f"The conversion is equal to {result} KM.")
    if first_scale == "Y" and scale_wanted == "IN":
        result = first_number * 36
        print(f"The conversion is equal to {result} IN.")
    if first_scale == "Y" and scale_wanted == "FT":
        result = first_number * 3
        print(f"The conversion is equal to {result} FT.")
    if first_scale == "Y" and scale_wanted == "Y":
        result = first_number 
        print(f"The conversion is equal to {result} Y, you idiot.")
    if first_scale == "Y" and scale_wanted == "M":
        result = first_number / 0.9144
        print(f"The conversion is equal to {result} M.")
    if first_scale == "Y" and scale_wanted == "C":
        result = first_number * 91.44
        print(f"The conversion is equal to {result} C.")
    if first_scale == "Y" and scale_wanted == "KM":
        result = first_number / 1094
        print(f"The conversion is equal to {result} KM.")
    if first_scale == "M" and scale_wanted == "IN":
        result = first_number / 39.37
        print(f"The conversion is equal to {result} IN.")
    if first_scale == "M" and scale_wanted == "FT":
        result = first_number * 3.281
        print(f"The conversion is equal to {result} FT.")
    if first_scale == "M" and scale_wanted == "Y":
        result = first_number * 1.094
        print(f"The conversion is equal to {result} Y.")
    if first_scale == "M" and scale_wanted == "M":
        result = first_number
        print(f"The conversion is equal to {result} M, you idiot.")
    if first_scale == "M" and scale_wanted == "C":
        result = first_number * 100
        print(f"The conversion is equal to {result} C.")
    if first_scale == "M" and scale_wanted == "KM":
        result = first_number / 1000
        print(f"The conversion is equal to {result} KM.")
    if first_scale == "C" and scale_wanted == "IN":
        result = first_number / 2.54
        print(f"The conversion is equal to {result} IN.")
    if first_scale == "C" and scale_wanted == "FT":
        result = first_number / 30.48
        print(f"The conversion is equal to {result} FT.")
    if first_scale == "C" and scale_wanted == "Y":
        result = first_number / 91.44
        print(f"The conversion is equal to {result} Y.")
    if first_scale == "C" and scale_wanted == "M":
        result = first_number / 100
        print(f"The conversion is equal to {result} M.")
    if first_scale == "C" and scale_wanted == "C":
        result = first_number
        print(f"The conversion is equal to {result} C, you idiot.")
    if first_scale == "C" and scale_wanted == "KM":
        result = first_number / 100000
        print(f"The conversion is equal to {result} KM.")
    if first_scale == "KM" and scale_wanted == "IN":
        result = first_number * 39370
        print(f"The conversion is equal to {result} IN.")
    if first_scale == "KM" and scale_wanted == "FT": 
        result = first_number * 3281
        print(f"The conversion is equal to {result} FT.")
    if first_scale == "KM" and scale_wanted == "Y": 
        result = first_number * 1093.61
        print(f"The conversion is equal to {result} Y.")
    if first_scale == "KM" and scale_wanted == "M":
        result = first_number * 1000
        print(f"The conversion is equal to {result} M.")
    if first_scale == "KM" and scale_wanted == "C":  
        result = first_number * 100000
        print(f"The conversion is equal to {result} C.")       
    if first_scale == "KM" and scale_wanted == "KM":    
        result = first_number 
        print(f"The conversion is equal to {result} KM, you idiot.")    