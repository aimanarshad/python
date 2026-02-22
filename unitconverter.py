import streamlit as st

st.title("Unit Converter")

def main():
    categories = ["Length", "Time", "Mass"]
    category = st.selectbox("Select Converter", categories, key="category")

    units = {
        "Length": ["Meter", "Kilometer", "Inches"],
        "Time": ["Seconds", "Hours", "Minutes"],
        "Mass": ["Kilogram", "Gram", "Milligram"]
    }

    col1, col2 = st.columns([1, 1])

    with col1:
        value = st.number_input("Value", value=0.0)  # Changed to float and added label
        from_unit = st.selectbox("From Unit", units[category], key="from_unit") #Added Label

    with col2:
        to_unit = st.selectbox("To Unit", units[category], key="to_unit") #Added Label
        result = convert_units(value, from_unit, to_unit, category)
        st.write(f"Result: {result}")

def convert_units(value, from_unit, to_unit, category):
    # Conversion logic (replace with actual conversion formulas)
    if category == "Length":
        if from_unit == "Meter" and to_unit == "Kilometer":
            return value / 1000
        elif from_unit == "Meter" and to_unit == "Inches":
            return value * 39.3701
        elif from_unit == "Kilometer" and to_unit == "Meter":
            return value * 1000
        elif from_unit == "Kilometer" and to_unit == "Inches":
            return value * 39370.1
        elif from_unit == "Inches" and to_unit == "Meter":
            return value / 39.3701
        elif from_unit == "Inches" and to_unit == "Kilometer":
            return value / 39370.1
        elif from_unit == to_unit:
            return value
        else:
            return "Conversion not implemented"

    elif category == "Time":
        if from_unit == "Seconds" and to_unit == "Minutes":
            return value / 60
        elif from_unit == "Seconds" and to_unit == "Hours":
            return value / 3600
        elif from_unit == "Minutes" and to_unit == "Seconds":
            return value * 60
        elif from_unit == "Minutes" and to_unit == "Hours":
            return value / 60
        elif from_unit == "Hours" and to_unit == "Seconds":
            return value * 3600
        elif from_unit == "Hours" and to_unit == "Minutes":
            return value * 60
        elif from_unit == to_unit:
            return value
        else:
            return "Conversion not implemented"

    elif category == "Mass":
        if from_unit == "Kilogram" and to_unit == "Gram":
            return value * 1000
        elif from_unit == "Kilogram" and to_unit == "Milligram":
            return value * 1000000
        elif from_unit == "Gram" and to_unit == "Kilogram":
            return value / 1000
        elif from_unit == "Gram" and to_unit == "Milligram":
            return value * 1000
        elif from_unit == "Milligram" and to_unit == "Kilogram":
            return value / 1000000
        elif from_unit == "Milligram" and to_unit == "Gram":
            return value / 1000
        elif from_unit == to_unit:
            return value
        else:
            return "Conversion not implemented"

    else:
        return "Category not implemented"

if __name__ == "__main__":
    main()