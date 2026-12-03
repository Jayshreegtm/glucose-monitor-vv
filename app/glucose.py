def format_mgdl(glucose):
    whole  = int(glucose)
    return f"{whole} mg/dL"



#def glucose_with_unit(glucose,unit):

 #if unit =="mg/dL":
    #whole  = int(glucose)
    #return f"{whole} mg/dL"

 #elif unit == "mmol/L":
    #whole = round(glucose/18.0182, 1)  # used 1 in round() to keep one decimal place.
    #return f"{whole} mmol/L"
 
 #else:
   # raise ValueError("Unsupported Unit")

#Req 2 and 3

MGDL_PER_MMOL = 18.0182  # conversion factor (REQ-003). Capital letter variable means its value cannot be chnaged

def display_reading(glucose,unit):
    if unit == "mg/dL":
        whole_num_value = int(glucose)  #int will convert type to whole number. E.g. int(105.6) --> 105
        return f"{whole_num_value} {unit}"

    elif unit == "mmol/L":
        whole_num_value = round(glucose/MGDL_PER_MMOL, 1)  # 5.46 -> 5.5, 5.33 -> 5.3
        return f"{whole_num_value} {unit}"

    else:
        raise ValueError(f"Unsupported unit: {unit}")
