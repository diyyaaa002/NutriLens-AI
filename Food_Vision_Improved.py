
from openai import OpenAI
import base64
import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
import json
from datetime import datetime
from zoneinfo import ZoneInfo

load_dotenv()

st.set_page_config(
    page_title="NutriLens AI",
    page_icon="🌿",
    layout="wide"
)

# ================= OPENAI CLIENT =============================

if "user_api_key" not in st.session_state:
    st.session_state.user_api_key = ""

def get_openai_client():

    api_key = (
        st.session_state.get("user_api_key")
        or os.getenv("OPENAI_API_KEY")
    )

    if not api_key:
        return None

    return OpenAI(api_key=api_key)

def clear_saved_api_key():

    st.session_state.user_api_key = ""
    st.session_state.api_key_input = ""

# ================= PROFESSIONAL CUSTOM CSS =================

st.markdown("""
<style>

/* Import Font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Main Application */
.stApp {
    background: #f5f7fc;
    font-family: 'Inter', sans-serif;
    color: #20243a;
}

/* Main Content Area */
section[data-testid="stMain"] {
    background: #f5f7fc;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eef0ff 0%, #f8f9ff 100%);
    border-right: 1px solid #e3e6f2;
}

section[data-testid="stSidebar"] > div {
    padding: 2rem 1.2rem;
}

/* Sidebar Text */
section[data-testid="stSidebar"] h1 {
    color: #5146a5;
    font-size: 1.65rem;
    font-weight: 800;
    letter-spacing: -0.8px;
}

section[data-testid="stSidebar"] h3 {
    color: #34375a;
    font-weight: 700;
}

/* Navigation Radio Buttons */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 9px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: transparent;
    border-radius: 10px;
    padding: 10px 13px;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: #e3e5fa;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-weight: 500;
    color: #424565;
}

/* Main Headings */
h1 {
    color: #272b45 !important;
    font-weight: 800 !important;
    letter-spacing: -1.2px;
}

h2 {
    color: #303452 !important;
    font-weight: 700 !important;
}

h3 {
    color: #44496b !important;
    font-weight: 650 !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #ffffff, #f9faff);
    border: 1px solid #e6e9f5;
    padding: 22px 20px;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(51, 56, 110, 0.05);
    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 9px 22px rgba(75, 70, 150, 0.10);
}

div[data-testid="stMetricLabel"] p {
    color: #777b98 !important;
    font-size: 0.88rem;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #5146a5 !important;
    font-weight: 800;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #6558d3, #8275e8);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: 650;
    font-size: 0.95rem;
    transition: all 0.25s ease;
    box-shadow: 0 4px 12px rgba(101, 88, 211, 0.18);
}

.stButton > button:hover {
    background: linear-gradient(135deg, #5145bd, #7164d8);
    transform: translateY(-2px);
    box-shadow: 0 7px 18px rgba(101, 88, 211, 0.25);
}

.stButton > button:active {
    transform: scale(0.98);
}

/* Text Inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #ffffff;
    border: 1px solid #dfe2ef;
    border-radius: 10px;
    padding: 12px;
    color: #303452;
}

.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border-color: #786be0;
    box-shadow: 0 0 0 2px rgba(120, 107, 224, 0.12);
}

/* Select Boxes */
.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 10px;
    border-color: #dfe2ef;
    background: #ffffff;
}

/* File Uploader */
div[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1.5px dashed #aaa3e6;
    border-radius: 14px;
    padding: 15px;
    transition: all 0.2s ease;
}

div[data-testid="stFileUploader"]:hover {
    border-color: #6558d3;
    background: #faf9ff;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #e5e7f2;
    border-radius: 12px;
    overflow: hidden;
}

div[data-testid="stExpander"] summary {
    font-weight: 600;
    color: #45496b;
}

/* Dataframes and Tables */
div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    border: 1px solid #e5e7f2;
    border-radius: 12px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #e1e4f0;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
}

/* Images */
.stImage img {
    border-radius: 14px;
    box-shadow: 0 5px 18px rgba(40, 45, 90, 0.09);
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Captions */
.stCaption {
    color: #8589a3;
}

/* Smooth Transitions */
* {
    transition: border-color 0.2s ease;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #f5f7fc;
}

::-webkit-scrollbar-thumb {
    background: #c8c5e9;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #8275d5;
}

/* Responsive Layout */
@media (max-width: 768px) {
    .block-container {
        padding: 1.2rem;
    }

    h1 {
        font-size: 1.8rem !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ============================================================

# ================= SESSION STATE ============================

if "meal_history" not in st.session_state:
    st.session_state.meal_history = []

if "last_scan" not in st.session_state:
    st.session_state.last_scan = None

if "last_scan_name" not in st.session_state:
    st.session_state.last_scan_name = None

if "last_scan_items" not in st.session_state:
    st.session_state.last_scan_items = []

if "food_response" not in st.session_state:
    st.session_state.food_response = None

if "profile" not in st.session_state:
    st.session_state.profile = {}

if "total_calories" not in st.session_state:
    st.session_state.total_calories = 0

if "recipe_response" not in st.session_state:
    st.session_state.recipe_response = None

if "meal_plan_response" not in st.session_state:
    st.session_state.meal_plan_response = None

# ======================== SIDEBAR ============================

with st.sidebar:

    st.title("🌿 NutriLens AI")

    st.caption("SMART NUTRITION. HEALTHIER LIVING.")

    st.divider()

    st.subheader("Explore")

    page = st.radio(
        "Navigate to",
        [
            "🏠 Overview",
            "📸 Food Analyzer",
            "📊 Nutrition Insights",
            "👨‍🍳 AI Recipe Creator",
            "🗓️ Smart Meal Planner",
            "📖 Food Journal",
            "👤 Health Profile",
            "🔑 API Settings"
        ]
    )

    st.divider()

    st.caption("NutriLens AI • Version 1.0")

    st.caption("Your personal AI nutrition companion")

# ================= PAGE BACKGROUND IMAGES ====================

background_images = {

    "🏠 Overview":
        "https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=2000&q=80",

    "📸 Food Analyzer":
        "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=2000&q=80",

    "📊 Nutrition Insights":
        "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=2000&q=80",

    "👨‍🍳 AI Recipe Creator":
        "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?auto=format&fit=crop&w=2000&q=80",

    "🗓️ Smart Meal Planner":
        "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=2000&q=80",

    "📖 Food Journal":
        "https://images.unsplash.com/photo-1498837167922-ddd27525d352?auto=format&fit=crop&w=2000&q=80",

    "👤 Health Profile":
        "https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=2000&q=80",

    "🔑 API Settings":
        "https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=2000&q=80"
}

background_url = background_images.get(
    page,
    background_images["🏠 Overview"]
)

st.markdown(f"""
<style>

section[data-testid="stMain"] {{
    background-image:
        linear-gradient(
            rgba(245, 247, 252, 0.94),
            rgba(245, 247, 252, 0.94)
        ),
        url("{background_url}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: rgba(255, 255, 255, 0.94);
    border-radius: 14px;
}}

</style>
""", unsafe_allow_html=True)

# ======================== OVERVIEW ============================

if page == "🏠 Overview":

    st.title("🏠 Your Nutrition Overview")

    st.write(
        "Welcome to NutriLens AI! Your personal nutrition companion. "
        "Track your food choices, explore nutritional insights and "
        "manage your health journey in one place."
    )

    today = datetime.now(ZoneInfo("Asia/Kolkata"))

    st.caption("📅 " + today.strftime("%A, %d %B %Y"))

    st.divider()

    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "Total Food Scans",
            len(st.session_state.meal_history)
        )

    with col2:

        st.metric(
            "Profile Status",
            "Completed" if st.session_state.profile else "Incomplete"
        )

    st.divider()

    # Health Snapshot

    st.subheader("👤 Your Health Snapshot")

    if st.session_state.profile:

        profile = st.session_state.profile

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("👤 Name", profile.get("name") or "Not added")

        with col2:
            age = profile.get("age")
            st.metric(
                "🎂 Age",
                f"{age} years" if age else "Not added"
            )

        with col3:
            weight = profile.get("weight")
            st.metric(
                "⚖️ Weight",
                weight if weight else "Not added"
            )

        with col4:
            height = profile.get("height")
            st.metric(
                "📏 Height",
                height if height else "Not added"
            )

        st.write(
            "**Gender:**",
            profile.get("gender") or "Not added"
        )

    else:

        st.info(
            "Your health profile is not available yet. "
            "Please visit Health Profile to add your information."
        )

    st.divider()

    # Recent Meals

    st.subheader("🍽️ Recently Analyzed Meals")

    if st.session_state.meal_history:

        for i, meal in enumerate(
            reversed(st.session_state.meal_history[-5:]), 1
        ):

            if isinstance(meal, dict):

                with st.expander(
                    f"🍴 {meal.get('food_name', f'Food Scan {i}')}"
                ):

                    st.dataframe(
                        pd.DataFrame(meal["items"]),
                        use_container_width=True,
                        hide_index=True
                    )

            else:

                with st.expander(f"🍴 Food Scan {i}"):
                    st.write(meal)

    else:

        st.info(
            "No food scans available yet. Start by analyzing a meal!"
        )

# ======================== FOOD ANALYZER =======================

elif page == "📸 Food Analyzer":

    st.title("📸 Food Recognition & Analysis")

    st.write(
        "Upload an image of your meal and let NutriLens AI identify "
        "the food items, estimate portion sizes and generate an "
        "organized food analysis report."
    )

    st.divider()

    file1 = st.file_uploader(
        "Upload Your Food Image",
        type=["png", "jpeg", "jpg", "webp"]
    )

    if file1 is not None:

        st.image(
            file1,
            caption="Your Uploaded Meal",
            width=500
        )

        image_bytes = file1.getvalue()

        image_base64 = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        # Prompt for structured JSON output

        prompt = """
You are a highly experienced Food Nutritionist and Dietician.

Analyze the uploaded food image carefully.

Return ONLY a valid JSON object with this exact structure:

{
    "food_name": "Chapati, Dal, Paneer Sabzi, Mixed Vegetable Curry, Rice, Raita and Salad",

    "detected_foods": [
        "Chapati",
        "Dal",
        "Paneer Sabzi",
        "Mixed Vegetable Curry",
        "Rice",
        "Raita",
        "Salad"
    ],

    "items": [
        {
            "sr_no": 1,
            "food_item": "Chapati",
            "portion_size": "Medium",
            "portion_quantity_g": 70,
            "approx_nutritional_value": "Carbs: 40g, Protein: 6g, Fat: 4g, Calories: 200"
        }
    ]
}

IMPORTANT INSTRUCTIONS:

1. Detect ALL clearly visible food items in the image.

2. food_name must contain the names of all detected food items.
   Do not use a generic name like Food Analysis Report.

3. detected_foods must be a list of individual food names.

4. items must contain one separate JSON object for EACH food item.

5. Every object must contain:
   - sr_no: sequential number
   - food_item: name of the food
   - portion_size: Small, Medium or Large
   - portion_quantity_g: estimated quantity in grams as a NUMBER
   - approx_nutritional_value: estimated nutritional information

6. Estimate carbohydrates, protein, fat and calories for
   EACH individual food item.

7. Use realistic approximate nutritional estimates.

8. Do not put all food items in one long string.

9. Do not return a Markdown table or a pipe-separated string.
   Return structured JSON only.

10. Return valid JSON without Markdown code fences.
"""

        if st.button("🔍 Analyze My Meal"):

            client = get_openai_client()

            if client is None:

                st.error(
                    "Please add your OpenAI API key in API Settings "
                    "before analyzing your food."
                )

            else:

                try:

                    with st.spinner(
                        "🔍 Analyzing your food image and identifying food items..."
                    ):

                        response = client.responses.create(
                            model="gpt-4.1-mini",
                            input=[
                                {
                                    "role": "user",
                                    "content": [
                                        {
                                            "type": "input_text",
                                            "text": prompt
                                        },
                                        {
                                            "type": "input_image",
                                            "image_url": f"data:{file1.type};base64,{image_base64}"
                                        }
                                    ]
                                }
                            ],
                            text={
                                "format": {
                                    "type": "json_object"
                                }
                            }
                        )

                        # Parse AI JSON Response

                        food_data = json.loads(
                            response.output_text
                        )

                        food_name = food_data.get(
                            "food_name", ""
                        )

                        detected_foods = food_data.get(
                            "detected_foods", []
                        )

                        if not food_name and detected_foods:
                            food_name = ", ".join(detected_foods)

                        if not food_name:
                            food_name = "Food items detected"

                        # Extract Individual Food Rows

                        raw_items = food_data.get("items", [])

                        table_rows = []

                        for item in raw_items:

                            if not isinstance(item, dict):
                                continue

                            table_rows.append({
                                "Sr. No": item.get(
                                    "sr_no",
                                    len(table_rows) + 1
                                ),

                                "Food Item": item.get(
                                    "food_item",
                                    "Not identified"
                                ),

                                "Portion Size": item.get(
                                    "portion_size",
                                    "Not estimated"
                                ),

                                "Portion Quantity (g)": item.get(
                                    "portion_quantity_g",
                                    0
                                ),

                                "Approx. Nutritional Value": item.get(
                                    "approx_nutritional_value",
                                    "Not available"
                                )
                            })

                        if not table_rows:

                            raise ValueError(
                                "The AI did not return any food items. "
                                "Please try another image."
                            )

                        # Convert Food Data into DataFrame

                        food_df = pd.DataFrame(table_rows)

                        # Prepare structured text for Nutrition Insights

                        food_text = (
                            "Food Analysis Report\n"
                            "Detected Food: " + food_name + "\n\n"
                            + food_df.to_string(index=False)
                        )

                        # Store in Session State

                        st.session_state.food_response = food_text

                        st.session_state.last_scan = food_text

                        st.session_state.last_scan_name = food_name

                        st.session_state.last_scan_items = table_rows

                        # Store structured meal history

                        meal_record = {
                            "food_name": food_name,
                            "items": table_rows,
                            "report": food_text
                        }

                        st.session_state.meal_history.append(
                            meal_record
                        )

                    st.success(
                        "✅ Food analysis completed successfully!"
                    )

                except json.JSONDecodeError:

                    st.error(
                        "The AI returned an invalid format. "
                        "Please try analyzing the image again."
                    )

                except Exception as e:

                    st.error(f"Food analysis failed: {e}")

        # Display Proper Food Table

        if st.session_state.last_scan_items:

            st.divider()

            st.subheader("📋 Food Analysis Report")

            st.write(
                f"**Detected Food:** {st.session_state.last_scan_name}"
            )

            with st.container(border=True):

                food_df = pd.DataFrame(
                    st.session_state.last_scan_items
                )

                st.dataframe(
                    food_df,
                    use_container_width=True,
                    hide_index=True
                )

# ======================== NUTRITION INSIGHTS ==================

elif page == "📊 Nutrition Insights":

    st.title("📊 Nutrition Insights")

    st.write(
        "Understand the nutritional composition of your meals. "
        "Explore estimated carbohydrates, fats, protein, fibre and "
        "calories, along with suggestions to make informed food choices."
    )

    st.divider()

    if st.session_state.food_response:

        food_data = st.session_state.food_response

        prompt1 = f"""
        You are an experienced nutritionist.

        Based on this food analysis:

        {food_data}

        Generate a nutritional breakdown containing:
        - Carbohydrates
        - Fats
        - Protein
        - Fibre
        - Total Calories

        Also generate a table containing:

        Food Item | Nutritional Breakdown | Suggestions

        Clearly mention that the nutritional values are estimates.
        """

        client = get_openai_client()

        if client is None:

            st.warning(
                "Please add your OpenAI API key in API Settings."
            )

        else:

            try:

                with st.spinner(
                    "📊 Generating your nutritional analysis... Please wait."
                ):

                    response_Nutrition_Analysis = client.responses.create(
                        model="gpt-4.1-mini",
                        input=prompt1
                    )

                st.subheader("📊 Nutritional Breakdown")

                with st.container(border=True):

                    st.write(
                        response_Nutrition_Analysis.output_text
                    )

            except Exception as e:

                st.error(
                    f"Unable to generate nutritional analysis: {e}"
                )

    else:

        st.warning(
            "Please analyze a food image first using Food Analyzer!"
        )

# ======================== AI RECIPE CREATOR ===================

elif page == "👨‍🍳 AI Recipe Creator":

    st.title("👨‍🍳 AI Recipe Creator")

    st.write(
        "Discover new recipes using ingredients you already have. "
        "Choose your preferred cuisine, preparation time and dietary "
        "preferences to receive an AI-generated recipe with step-by-step "
        "instructions and cooking tips."
    )

    st.divider()

    Ingredients = st.text_input(
        "🥕 Enter the ingredients you have:"
    )

    Cuisine = st.text_input(
        "🌍 Select your preferred cuisine:"
    )

    Prep_time = st.text_input(
        "⏱️ Enter your preparation time:"
    )

    Diet_Pref = st.text_input(
        "🥗 Enter your dietary preferences:"
    )

    prompt2 = f"""
You are a nutritional diet chef.

You are given the Ingredients {Ingredients}.
Use the Cuisine {Cuisine}.
Strictly follow the Diet Preference {Diet_Pref}.
Provide a recipe which can be cooked under the time constraint of {Prep_time}.
Mention the recipe step by step along with the time each step should take.
Mention the utensils required in advance and important tips.
Give it in a proper professional recipe structure.
"""

    if st.button("✨ Create My Recipe"):

        client = get_openai_client()

        if client is None:

            st.warning(
                "Please add your OpenAI API key in API Settings."
            )

        else:

            try:

                with st.spinner(
                    "👨‍🍳 Creating your personalized recipe... Please wait."
                ):

                    response_recipe_plannar = client.responses.create(
                        model="gpt-4.1-mini",
                        input=prompt2
                    )

                    st.session_state.recipe_response = (
                        response_recipe_plannar.output_text
                    )

            except Exception as e:

                st.error(f"Unable to create your recipe: {e}")

    if st.session_state.recipe_response:

        st.divider()

        st.subheader("🍽️ Your AI-Generated Recipe")

        with st.container(border=True):

            st.write(st.session_state.recipe_response)

        st.download_button(
            label="⬇️ Download Recipe",
            data=st.session_state.recipe_response,
            file_name="NutriLens_AI_Recipe.txt",
            mime="text/plain"
        )

# ======================== SMART MEAL PLANNER ==================

elif page == "🗓️ Smart Meal Planner":

    st.title("🗓️ Smart Meal Planner")

    st.write(
        "Plan your meals in a structured and convenient way. "
        "Select your planning duration, dietary preferences and health "
        "goals to receive an AI-generated meal schedule with meals, "
        "food benefits and an ingredient-based shopping list."
    )

    st.divider()

    plan_type = st.selectbox(
        "Select Meal Plan Duration",
        ["Daily", "3-Day", "Weekly"]
    )

    d_pref = st.text_input(
        "🥗 Enter your dietary preference:"
    )

    reason = st.selectbox(
        "🎯 Select your health goal",
        [
            "Weight Loss",
            "Weight Gain",
            "Maintain Overall Health"
        ]
    )

    prompt3 = f"""
You are an experienced dietician.

You have to plan meals for a client for {plan_type}.
Their diet preference is {d_pref}.

Generate a day-wise meal plan.
Keep the format professional.
Divide each day into:
Breakfast, Lunch, Dinner, High Tea and Snacks.

Keep the target of {reason} in mind.

After each day, mention the benefits of the food.
Generate an ingredient-based shopping list at the end.
Use emojis to make it attractive.
"""

    if st.button("📋 Generate Meal Plan"):

        client = get_openai_client()

        if client is None:

            st.warning(
                "Please add your OpenAI API key in API Settings."
            )

        else:

            try:

                with st.spinner(
                    "🥗 Generating your personalized meal plan... Please wait."
                ):

                    response_meal_plannar = client.responses.create(
                        model="gpt-4.1-mini",
                        input=prompt3
                    )

                    st.session_state.meal_plan_response = (
                        response_meal_plannar.output_text
                    )

            except Exception as e:

                st.error(f"Unable to generate your meal plan: {e}")

    if st.session_state.meal_plan_response:

        st.divider()

        st.subheader("🗓️ Your Personalized Meal Plan")

        with st.container(border=True):

            st.write(st.session_state.meal_plan_response)

        st.download_button(
            label="⬇️ Download Meal Plan",
            data=st.session_state.meal_plan_response,
            file_name="NutriLens_AI_Meal_Plan.txt",
            mime="text/plain"
        )

# ======================== FOOD JOURNAL ========================

elif page == "📖 Food Journal":

    st.title("📖 Your Food Journal")

    st.write(
        "Your food journal keeps track of the meals you have analyzed "
        "using NutriLens AI. Review your previous food analysis reports "
        "whenever you need them."
    )

    st.divider()

    if st.session_state.meal_history:

        for i, meal in enumerate(
            reversed(st.session_state.meal_history), 1
        ):

            if isinstance(meal, dict):

                with st.expander(
                    f"🍽️ {meal.get('food_name', f'Food Scan {i}')}"
                ):

                    st.dataframe(
                        pd.DataFrame(meal["items"]),
                        use_container_width=True,
                        hide_index=True
                    )

            else:

                with st.expander(f"🍽️ Food Scan {i}"):

                    st.write(meal)

    else:

        st.info(
            "Your food journal is currently empty. "
            "Analyze your first meal to get started!"
        )

# ======================== HEALTH PROFILE ======================

elif page == "👤 Health Profile":

    st.title("👤 Your Health Profile")

    st.write(
        "Create your personal health profile to maintain your basic "
        "information in NutriLens AI. These details can help personalize "
        "your nutrition recommendations and meal plans."
    )

    st.divider()

    profile = st.session_state.profile

    Name = st.text_input(
        "👤 Full Name:",
        value=profile.get("name", "")
    )

    Age = st.text_input(
        "🎂 Age:",
        value=profile.get("age", "")
    )

    Gender = st.text_input(
        "⚧ Gender:",
        value=profile.get("gender", "")
    )

    Weight = st.text_input(
        "⚖️ Current Weight(kg):",
        value=profile.get("weight", "")
    )

    Height = st.text_input(
        "📏 Height(cm):",
        value=profile.get("height", "")
    )

    if st.button("💾 Save My Profile"):

        st.session_state.profile = {
            "name": Name,
            "age": Age,
            "gender": Gender,
            "weight": Weight,
            "height": Height
        }

        st.success(
            "✅ Your information has been stored successfully!"
        )

# ======================== API SETTINGS =======================

elif page == "🔑 API Settings":

    st.title("🔑 OpenAI API Settings")

    st.write(
        "Connect your OpenAI API key to use the AI-powered features "
        "of NutriLens AI. Your key will be used for food analysis, "
        "nutrition insights, recipe creation and meal planning."
    )

    st.divider()

    st.subheader("🔐 Enter Your API Key")

    st.write(
        "Enter your OpenAI API key below. It will be checked before "
        "being saved and used for future AI requests in this session."
    )

    entered_api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="Enter your OpenAI API key",
        key="api_key_input"
    )

    st.caption(
        "Your key is masked while typing. Never share your API key "
        "with anyone or publish it in your GitHub repository."
    )

    if st.button("💾 Save and Verify API Key"):

        candidate_key = entered_api_key.strip()

        if not candidate_key:

            st.warning("Please enter an API key first.")

        else:

            try:

                with st.spinner("🔄 Verifying your API key..."):

                    test_client = OpenAI(
                        api_key=candidate_key
                    )

                    test_client.models.list()

                st.session_state.user_api_key = candidate_key

                st.success(
                    "✅ API key verified and saved successfully! "
                    "You can now use all AI features."
                )

            except Exception:

                st.error(
                    "❌ API key verification failed. Please check "
                    "your key, account access and internet connection."
                )

    st.divider()

    st.subheader("📡 API Connection Status")

    if st.session_state.user_api_key:

        st.success(
            "✅ Custom API key is saved and will be used "
            "for AI requests."
        )

    elif os.getenv("OPENAI_API_KEY"):

        st.info(
            "✅ No custom key saved. The application is using "
            "the API key configured in your .env file."
        )

    else:

        st.warning(
            "⚠️ No API key configured. Please enter your "
            "OpenAI API key to use AI features."
        )

    st.divider()

    st.subheader("⚙️ API Key Management")

    st.write(
        "You can remove your custom API key at any time. "
        "After removing it, the application will fall back "
        "to the .env API key if one is configured."
    )

    st.button(
        "🗑️ Remove Saved API Key",
        on_click=clear_saved_api_key
    )

    st.divider()

    st.caption(
        "NutriLens AI uses OpenAI models for its AI-powered features. "
        "API usage may incur charges on your OpenAI account."
    )