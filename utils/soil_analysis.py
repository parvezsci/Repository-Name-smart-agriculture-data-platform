def analyze_soil(n, p, k, ph):

    nitrogen = "Low"

    if n > 100:
        nitrogen = "High"
    elif n > 50:
        nitrogen = "Medium"

    if ph < 6:
        soil_type = "Acidic"
    elif ph <= 7.5:
        soil_type = "Neutral"
    else:
        soil_type = "Alkaline"

    return {
        "nitrogen_level": nitrogen,
        "soil_ph_type": soil_type
    }