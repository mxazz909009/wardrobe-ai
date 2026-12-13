```python
import streamlit as st
import random
from PIL import Image
from datetime import date

st.set_page_config(
    page_title="Wardrobe AI",
    page_icon="👕",
    layout="wide"
)

st.title("👕 Wardrobe AI")
st.subheader("Your personal outfit generator")

# Store uploaded clothes
if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = []

if "favorites" not in st.session_state:
    st.session_state.favorites = []

# Sidebar
st.sidebar.title("My Wardrobe")

page = st.sidebar.radio(
    "Choose a page",
    ["My Clothes", "Add Clothes", "Generate Outfit", "Favorites"]
)

# ADD CLOTHES
if page == "Add Clothes":

    st.header("Add clothes to your wardrobe")

    category = st.selectbox(
        "What type of clothing is this?",
        ["Shirt", "Pants", "Shorts", "Shoes",
         "Jacket", "Hoodie", "Accessories"]
    )

    uploaded_file = st.file_uploader(
        "Upload a picture of your clothing",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(image, width=250)

        name = st.text_input(
            "Give this clothing item a name"
        )

        if st.button("Add to Wardrobe"):

            st.session_state.wardrobe.append({
                "name": name if name else category,
                "category": category,
                "image": image.copy()
            })

            st.success("Clothing added successfully!")

# MY CLOTHES
elif page == "My Clothes":

    st.header("My Clothing Collection")

    if st.session_state.wardrobe:

        for index, item in enumerate(
            st.session_state.wardrobe
        ):

            col1, col2 = st.columns([1, 3])

            with col1:
                st.image(item["image"], width=120)

            with col2:
                st.write("**" + item["name"] + "**")
                st.write(item["category"])

                if st.button("Delete", key=f"delete{index}"):
                    st.session_state.wardrobe.pop(index)
                    st.rerun()

    else:
        st.info("Your wardrobe is empty. Add some clothes!")

# GENERATE OUTFIT
elif page == "Generate Outfit":

    st.header("Find an outfit for today!")

    temperature = st.slider(
        "What's the temperature today?",
        -10, 110, 70
    )

    occasion = st.selectbox(
        "What's the occasion?",
        ["Casual", "School", "Sporty",
         "Formal", "Going Out"]
    )

    if st.button("✨ Generate My Outfit"):

        clothes = st.session_state.wardrobe

        shirts = [
            x for x in clothes
            if x["category"] == "Shirt"
        ]

        bottoms = [
            x for x in clothes
            if x["category"] in ["Pants", "Shorts"]
        ]

        shoes = [
            x for x in clothes
            if x["category"] == "Shoes"
        ]

        jackets = [
            x for x in clothes
            if x["category"] in ["Jacket", "Hoodie"]
        ]

        if not shirts or not bottoms or not shoes:

            st.warning(
                "Add at least one shirt, bottom, "
                "and pair of shoes first!"
            )

        else:

            outfit = [
                random.choice(shirts),
                random.choice(bottoms),
                random.choice(shoes)
            ]

            if temperature < 60 and jackets:
                outfit.append(random.choice(jackets))

            st.success("Here's your outfit!")

            for item in outfit:

                col1, col2 = st.columns([1, 3])

                with col1:
                    st.image(item["image"], width=130)

                with col2:
                    st.subheader(item["name"])
                    st.write(item["category"])

            st.write("Occasion:", occasion)
            st.write("Temperature:", temperature, "°F")

            if st.button("Save This Outfit"):
                st.session_state.favorites.append(outfit)
                st.success("Outfit saved!")

# FAVORITES
elif page == "Favorites":

    st.header("⭐ My Favorite Outfits")

    if st.session_state.favorites:

        for number, outfit in enumerate(
            st.session_state.favorites, 1
        ):

            st.subheader(f"Outfit {number}")

            columns = st.columns(len(outfit))

            for col, item in zip(columns, outfit):

                with col:
                    st.image(item["image"], width=130)
                    st.write(item["name"])

    else:
        st.info("You haven't saved any outfits yet!")
```
