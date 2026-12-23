
import streamlit as st

st.title("✈️ AI Travel Assistant")
st.caption("Plan your trips and explore destinations")

with st.form("travel_form"):

    name = st.text_input("Enter your name")

    destination = st.text_input("Enter your destination")

    days = st.number_input(
        "Enter number of travel days",
        min_value=1,
        max_value=30,
        value=1
    )

    budget = st.selectbox(
        "Select your budget",
        ["Low Budget", "Medium Budget", "High Budget"]
    )

    interests = st.multiselect(
        "Select your interests",
        [
            "Beaches",
            "Adventure",
            "Nature",
            "Temples",
            "Food",
            "Shopping",
            "Nightlife",
            "Waterfalls",
            "Parks",
            "Photography",
            "Hill Stations"
        ]
    )

    submit = st.form_submit_button("Plan My Trip")

if submit:

    if name.strip() and destination.strip() and interests:

        st.success("Your travel details are submitted!")

        st.write("Name:", name)
        st.write("Destination:", destination)
        st.write("Travel Days:", days)
        st.write("Budget:", budget)
        st.write("Interests:", ", ".join(interests))

    else:
        st.warning("Please enter your name, destination and select at least one interest.")
