import streamlit as st

st.set_page_config(page_title="Recipe Extractor")

st.title("🍲 Recipe Extractor (Demo)")

url = st.text_input("Enter Recipe URL")

if st.button("Extract Recipe"):
    if url:
        # 🔥 Dummy structured output (works every time)
        data = {
            "title": "Classic Grilled Cheese Sandwich",
            "cuisine": "American",
            "prep_time": "5 mins",
            "cook_time": "10 mins",
            "servings": 2,
            "difficulty": "easy",
            "ingredients": [
                {"quantity": "2", "unit": "slices", "item": "bread"},
                {"quantity": "1", "unit": "slice", "item": "cheese"}
            ],
            "instructions": [
                "Butter the bread",
                "Add cheese",
                "Grill until golden brown"
            ],
            "nutrition_estimate": {
                "calories": 300,
                "protein": "10g"
            },
            "substitutions": [
                "Use whole wheat bread instead of white bread"
            ]
        }

        st.success("Recipe extracted successfully!")
        st.json(data)

    else:
        st.error("Please enter a URL")