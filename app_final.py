
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import textwrap

from rent_model import train_rent_model, predict_rent


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="London LeaseLogic | Property Intelligence",
    page_icon="🏡",
    layout="wide"
)


# ==================================================
# HTML HELPER
# ==================================================


def show_html(content):
    cleaned_content = "\n".join(
        line.lstrip() for line in content.splitlines()
    )

    st.markdown(
        cleaned_content,
        unsafe_allow_html=True
    )


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():
    return pd.read_excel("Clean_London_rent_data.csv")


df = load_data()

df["rent"] = pd.to_numeric(df["rent"], errors="coerce")
df["deposit"] = pd.to_numeric(df["deposit"], errors="coerce")

valid_rents = df[df["rent"] > 0].copy()
valid_deposits = df[df["deposit"] > 0].copy()

avg_rent = valid_rents["rent"].mean()
avg_deposit = valid_deposits["deposit"].mean()


# ==================================================
# TRAIN AI MODEL
# ==================================================

@st.cache_resource
def get_rent_model():
    return train_rent_model()


rent_model, model_results = get_rent_model()


# ==================================================
# WEBSITE DESIGN
# ==================================================


show_html("""
<style>

/* ===== GENERAL WEBSITE ===== */

.stApp {
    background: #F5F7FB !important;
    color: #263B50 !important;
}

.main .block-container {
    max-width: 1500px;
    padding: 2rem 3rem 4rem 3rem;
}

h1, h2, h3, h4 {
    color: #163653 !important;
}

.stMarkdown p,
.stMarkdown li {
    color: #263B50;
}

hr {
    border-color: #DCE5EE !important;
}

/* ===== SIDEBAR ===== */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102B46, #163D5D) !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #FFFFFF !important;
    font-weight: 750 !important;
    letter-spacing: 2px;
    font-size: 13px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 12px !important;
    padding: 12px 14px !important;
    margin-bottom: 8px !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #FFFFFF !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #244866 !important;
    border-color: #69B9EA !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #2879B9 !important;
    border: 1px solid #69B9EA !important;
}

[data-testid="stSidebar"] hr {
    border-color: #52718C !important;
}

/* ===== HOME PAGE HERO ===== */

.hero {
    background: linear-gradient(115deg, #102B46, #164D79 60%, #2476A7);
    border-radius: 22px;
    padding: 48px 45px;
    margin-bottom: 28px;
}

/* ALL HERO TEXT WHITE */

.hero .hero-title,
.hero .hero-description {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.hero .hero-label {
    color: #A9D8F5 !important;
    -webkit-text-fill-color: #A9D8F5 !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2.5px;
    margin-bottom: 20px;
}

.hero-title {
    font-size: 43px;
    font-weight: 750;
    line-height: 1.2;
    max-width: 650px;
    margin-bottom: 16px;
}

.hero-description {
    font-size: 16px;
    line-height: 1.8;
    max-width: 650px;
}

/* ===== SHARED BLUE PAGE BANNER ===== */

.page-banner {
    background: linear-gradient(115deg, #102B46 0%, #164D79 60%, #2476A7 100%) !important;
    border-radius: 20px;
    padding: 34px 38px;
    margin: 0 0 26px 0;
    width: 100%;
    box-sizing: border-box;
}

.page-banner,
.page-banner * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.page-banner h1,
.page-banner h2,
.page-banner h3 {
    font-size: 29px !important;
    font-weight: 750 !important;
    line-height: 1.25 !important;
    margin: 0 0 10px 0 !important;
}

.page-banner p {
    font-size: 16px !important;
    line-height: 1.65 !important;
    margin: 0 !important;
    opacity: 0.96;
}

/* ===== HERO SIDE PANEL ===== */

.hero-side {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 16px;
    padding: 24px;
    margin-top: 10px;
}

.hero-side-label {
    color: #B8D9EF !important;
    font-size: 12px;
    letter-spacing: 1px;
}

.hero-side-value {
    color: #FFFFFF !important;
    font-size: 34px;
    font-weight: 750;
    margin: 12px 0;
}

.hero-side-note {
    color: #FFFFFF !important;
    font-size: 13px;
}

/* ===== SECTION HEADINGS ===== */

.section-heading {
    font-size: 23px;
    font-weight: 750;
    color: #163653 !important;
    margin-bottom: 5px;
}

.section-note {
    color: #52677D !important;
    font-size: 14px;
    margin-bottom: 22px;
}

/* ===== STATISTICS CARDS ===== */

.metric-card {
    background: #FFFFFF;
    border: 1px solid #E4EAF1;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(25,55,85,0.035);
}

.metric-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.metric-icon {
    background: #EAF3FC;
    border-radius: 10px;
    padding: 9px;
    font-size: 21px;
}

.metric-value {
    color: #163653 !important;
    font-size: 29px;
    font-weight: 750;
    margin-top: 12px;
}

/* ===== PANELS ===== */

.panel {
    background: #FFFFFF;
    border: 1px solid #E4EAF1;
    border-radius: 17px;
    padding: 24px;
    box-shadow: 0 5px 18px rgba(25,55,85,0.035);
}

/* ===== FEATURE CARDS ===== */

.feature-card {
    background: #FFFFFF;
    border: 1px solid #E4EAF1;
    border-radius: 15px;
    padding: 23px;
    min-height: 170px;
    box-shadow: 0 5px 18px rgba(25,55,85,0.035);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 13px;
}

.feature-title {
    color: #163653 !important;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 8px;
}

.feature-description {
    color: #40546A !important;
    font-size: 13px;
    line-height: 1.6;
}

/* ===== RENT ESTIMATOR INFORMATION ===== */

.estimator-info {
    background: #EAF3FC;
    border: 1px solid #D8E8F6;
    border-radius: 16px;
    padding: 24px;
    min-height: 250px;
}

.estimator-info h3 {
    color: #163653 !important;
    font-size: 19px;
}

.estimator-info p {
    color: #40546A !important;
    font-size: 14px;
    line-height: 1.7;
}

/* ===== PREDICTION RESULT ===== */

.prediction-card {
    background: linear-gradient(115deg, #102B46, #2476A7);
    padding: 30px;
    border-radius: 18px;
    min-height: 175px;
}

.prediction-card,
.prediction-card * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.model-card {
    background: #FFFFFF;
    border: 1px solid #E4EAF1;
    padding: 30px;
    border-radius: 18px;
    min-height: 175px;
}

/* ===== INPUTS ===== */

.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stMultiSelect label,
.stSlider label {
    color: #263B50 !important;
    font-weight: 600 !important;
}

/* ===== BUTTONS ===== */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(110deg, #164D79, #2879B9) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    padding: 12px 22px !important;
    font-weight: 700 !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #102B46 !important;
    color: #FFFFFF !important;
}

/* ===== CHARTS ===== */

[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 12px;
}

/* ===== RESPONSIVE DESIGN ===== */

@media (max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    .hero-title {
        font-size: 30px;
    }
}
/* Fix metric text visibility */
[data-testid="stMetricLabel"] {
    color: #263b50 !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #173b5e !important;
    font-weight: 700 !important;
}

[data-testid="stMetricDelta"] {
    color: #263b50 !important;
}

</style>
""")


# ==================================================
# REUSABLE BLUE PAGE BANNER
# ==================================================

def show_page_banner(title, description):
    show_html(f"""
    <div class="page-banner">
        <h2>{title}</h2>
        <p>{description}</p>
    </div>
    """)


# ==================================================
# SIDEBAR
# ==================================================


show_html("""
<div style="padding:15px 5px 25px;">
    <div style="font-size:34px;">🏡</div>
    <div style="font-size:22px;font-weight:750;color:#163653;">
        LONDON LEASELOGIC 
    </div>
    <div style="font-size:11px;letter-spacing:2px;color:#65768A;">
        PROPERTY INTELLIGENCE
    </div>
</div>
""")


page = st.sidebar.radio(
    "DISCOVER",
    [
        "Home",
        "Rent Estimator",
        "Rental Market",
        "Deposit Analysis",
        "About"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    "<div style='font-size:11px;color:#A9C5DE;'>"
    "LONDON PROPERTY DATA<br>RENTAL MARKET INSIGHTS"
    "</div>",
    unsafe_allow_html=True
)


# ==================================================
# HOME PAGE
# ==================================================

if page == "Home":

    show_page_banner(
        "🏡 Understand the market. Find your rental value.",
        "Explore London property prices, compare rental trends and discover estimated rental values through data-driven insights."
    )

    # MARKET STATISTICS

    st.markdown(
        '<div class="section-heading">Market at a glance</div>'
        '<div class="section-note">Key figures from the London LeaseLogic dataset.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    metrics = [
        (c1, "🏘️", "Properties analysed", f"{len(df):,}"),
        (c2, "💷", "Average rental price", f"£{avg_rent:,.0f}"),
        (c3, "🔑", "Average deposit", f"£{avg_deposit:,.0f}")
    ]

    for col, icon, label, value in metrics:

        with col:

            show_html(f"""
            <div class="metric-card">
                <div class="metric-top">
                    <span style="color:#8291A2;font-size:13px;">
                        {label}
                    </span>
                    <span class="metric-icon">{icon}</span>
                </div>
                <div class="metric-value">{value}</div>
            </div>
            """)

    st.markdown("<br>", unsafe_allow_html=True)

    # RENTAL CHART AND INSIGHTS

    chart_col, insight_col = st.columns([1.7, 1])

    with chart_col:

        show_html("""
        <div class="panel">
            <div class="section-heading">Rental prices by area</div>
            <div class="section-note">
                Average rental price across the leading postcode districts in the dataset.
            </div>
        """)

        postcode_data = valid_rents.dropna(
            subset=["subdistrict_code"]
        )

        postcode_data = postcode_data[
            postcode_data["subdistrict_code"]
            .astype(str).str.upper() != "NONE"
        ]

        chart_data = (
            postcode_data.groupby("subdistrict_code")["rent"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
            .reset_index()
        )

        fig = px.bar(
            chart_data,
            x="rent",
            y="subdistrict_code",
            orientation="h",
            labels={
                "rent": "Average rent (£)",
                "subdistrict_code": "Postcode"
            }
        )

        fig.update_traces(
            marker_color="#2879B9",
            marker_line_width=0,
            texttemplate="£%{x:,.0f}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=390,
            margin=dict(l=10, r=60, t=10, b=30),
            showlegend=False,
            xaxis=dict(showgrid=True, gridcolor="#EDF1F6"),
            yaxis=dict(title="", showgrid=False),
            font=dict(color="#52677D")
        )

        st.plotly_chart(fig, use_container_width=True)

        show_html("</div>")

    with insight_col:

        show_html("""
        <div class="panel">
            <div class="section-heading">Explore the platform</div>
            <div class="section-note">Your rental market toolkit.</div>

            <div style="padding:13px 0;border-bottom:1px solid #E8EDF3;">
                <div style="font-size:23px;">🏠</div>
                <div style="font-weight:700;color:#163653;">
                    Rental Price Estimator
                </div>
                <div style="font-size:13px;color:#8291A2;">
                    Predict rental values using machine learning.
                </div>
            </div>

            <div style="padding:13px 0;border-bottom:1px solid #E8EDF3;">
                <div style="font-size:23px;">📊</div>
                <div style="font-weight:700;color:#163653;">
                    Market Analysis
                </div>
                <div style="font-size:13px;color:#8291A2;">
                    Compare rental prices across London.
                </div>
            </div>

            <div style="padding:13px 0;">
                <div style="font-size:23px;">💰</div>
                <div style="font-weight:700;color:#163653;">
                    Deposit Analysis
                </div>
                <div style="font-size:13px;color:#8291A2;">
                    Explore average deposits by postcode.
                </div>
            </div>
        </div>
        """)

    st.markdown("<br>", unsafe_allow_html=True)

    # FEATURES

    st.markdown(
        '<div class="section-heading">Built around rental data</div>'
        '<div class="section-note">A smarter way to explore the London property market.</div>',
        unsafe_allow_html=True
    )

    a, b, c = st.columns(3)

    features = [
        (a, "📈", "Data-driven insights",
         "Explore property information and rental market patterns."),
        (b, "🤖", "Machine learning",
         "Use property characteristics to estimate rental prices."),
        (c, "📍", "London area comparisons",
         "Compare rental values and deposits across postcode districts.")
    ]

    for col, icon, title, description in features:

        with col:

            show_html(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-description">{description}</div>
            </div>
            """)


# ==================================================
# RENT ESTIMATOR PAGE
# ==================================================


elif page == "Rent Estimator":

    show_html("""
    <div class="page-banner">
        <h2>Discover your property's rental value</h2>
        <p>
            Enter your property details and let our machine-learning
            model estimate its rental price using London housing data.
        </p>
    </div>
    """)

    left_col, right_col = st.columns([2.2, 1])

    with left_col:

        st.subheader("Property Information")

        st.caption(
            "Complete the details below to generate your rental estimate."
        )

        def get_options(column):

            values = (
                df[column]
                .dropna()
                .astype(str)
                .str.strip()
            )

            values = [
                value for value in values.unique()
                if value.lower() not in ["nan", "none", ""]
            ]

            return sorted(values)

        property_options = get_options("PROPERTY TYPE")
        furnish_options = get_options("Furnish Type")
        postcode_options = get_options("subdistrict_code")

        bedrooms_data = pd.to_numeric(
            df["BEDROOMS"], errors="coerce"
        ).dropna()

        bathrooms_data = pd.to_numeric(
            df["BATHROOMS"], errors="coerce"
        ).dropna()

        distance_data = pd.to_numeric(
            df["avg_distance_to_nearest_station"],
            errors="coerce"
        ).dropna()

        if (
            property_options
            and furnish_options
            and postcode_options
            and not bedrooms_data.empty
            and not bathrooms_data.empty
            and not distance_data.empty
        ):

            with st.form("rent_prediction_form"):

                col1, col2 = st.columns(2)

                with col1:

                    bedrooms = st.selectbox(
                        "🛏️ Number of bedrooms",
                        sorted(bedrooms_data.unique().tolist())
                    )

                    bathrooms = st.selectbox(
                        "🛁 Number of bathrooms",
                        sorted(bathrooms_data.unique().tolist())
                    )

                    property_type = st.selectbox(
                        "🏠 Property type",
                        property_options
                    )

                with col2:

                    furnish_type = st.selectbox(
                        "🛋️ Furnishing type",
                        furnish_options
                    )

                    postcode = st.selectbox(
                        "📍 London postcode district",
                        postcode_options
                    )

                    distance_min = float(distance_data.min())
                    distance_max = float(distance_data.max())

                    if distance_min == distance_max:
                        distance_max = distance_min + 0.1

                    distance = st.number_input(
                        "🚉 Distance to nearest station",
                        min_value=distance_min,
                        max_value=distance_max,
                        value=float(distance_data.median()),
                        step=0.1
                    )

                st.markdown("<br>", unsafe_allow_html=True)

                submitted = st.form_submit_button(
                    "✨ Generate Rental Estimate",
                    use_container_width=True
                )

        else:

            st.warning(
                "Some required property information is missing "
                "from the dataset."
            )
            submitted = False

    with right_col:

        show_html("""
        <div class="estimator-info">
            <h3>💡 How it works</h3>
            <p>
                Our rental estimator uses property information
                and historical London rental data to generate
                an estimated rental value.
            </p>
            <hr>
            <h3>🤖 Machine learning</h3>
            <p>
                The system selects the best-performing model
                from the training results to make its prediction.
            </p>
            <hr>
            <h3>📊 Data-driven results</h3>
            <p>
                Estimates are based on property characteristics
                and location information from the dataset.
            </p>
        </div>
        """)

    if submitted:

        try:

            prediction = predict_rent(
                rent_model,
                bedrooms,
                bathrooms,
                distance,
                property_type,
                furnish_type,
                postcode
            )

            st.markdown("---")

            st.subheader("Your Rental Estimate")

            st.caption(
                "Your estimated rental value based on the selected property details."
            )

            result_col, model_col = st.columns([1.5, 1])

            with result_col:

                show_html(f"""
                <div class="prediction-card">
                    <div style="font-size:13px;color:#C5DFF1;letter-spacing:1.5px;">
                        ESTIMATED RENTAL PRICE
                    </div>
                    <div style="font-size:40px;font-weight:750;margin-top:18px;color:white;">
                        £{prediction:,.2f}
                    </div>
                    <div style="font-size:13px;color:#D6E7F5;margin-top:12px;">
                        Generated using your property details
                    </div>
                </div>
                """)

            with model_col:

                show_html(f"""
                <div class="model-card">
                    <div style="font-size:13px;color:#8291A2;">
                        MODEL SELECTED
                    </div>
                    <div style="font-size:23px;font-weight:750;color:#163653;margin-top:15px;">
                        {model_results['Best Model']}
                    </div>
                    <div style="font-size:13px;color:#8291A2;margin-top:12px;">
                        Mean Absolute Error: £{model_results['Best MAE']:,.2f}
                    </div>
                </div>
                """)

            st.caption(
                "This is an estimated value, not a guaranteed rental price. "
                "The Mean Absolute Error indicates the model's average "
                "prediction error on the test data."
            )

        except Exception as error:

            st.error(
                f"Unable to generate prediction: {error}"
            )

# ==================================================
# RENTAL MARKET PAGE
# ==================================================


elif page == "Rental Market":

    show_page_banner(
        "📊 London Rental Market",
        "Explore rental prices, compare London areas and understand the rental market."
    )

    st.markdown("---")

    # Prepare rental data
    market_data = df.copy()

    market_data["rent"] = pd.to_numeric(
        market_data["rent"], errors="coerce"
    )

    market_data["subdistrict_code"] = (
        market_data["subdistrict_code"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    market_data = market_data[
        (market_data["rent"] > 0)
        & (~market_data["subdistrict_code"].isin(
            ["NAN", "NONE", ""]
        ))
    ].copy()

    # Market statistics
    average_rent = market_data["rent"].mean()
    highest_rent = market_data["rent"].max()
    lowest_rent = market_data["rent"].min()
    total_properties = len(market_data)

    st.subheader("London Market Overview")

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Average Rental Price",
        f"£{average_rent:,.0f}"
    )

    m2.metric(
        "Highest Rental Price",
        f"£{highest_rent:,.0f}"
    )

    m3.metric(
        "Properties Analysed",
        f"{total_properties:,}"
    )

    st.markdown("---")

    # Average rent by postcode
    st.subheader("Average Rent by London Area")

    area_rent = (
        market_data.groupby("subdistrict_code")["rent"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    area_rent.columns = [
        "Postcode District",
        "Average Rent"
    ]

    area_rent["Average Rent"] = (
        area_rent["Average Rent"].round(2)
    )

    selected_areas = st.multiselect(
        "Choose postcode districts to compare",
        options=area_rent["Postcode District"].tolist(),
        default=area_rent.head(5)[
            "Postcode District"
        ].tolist()
    )

    if selected_areas:

        comparison_data = area_rent[
            area_rent["Postcode District"].isin(
                selected_areas
            )
        ].sort_values("Average Rent")

        fig = px.bar(
            comparison_data,
            x="Average Rent",
            y="Postcode District",
            orientation="h",
            text="Average Rent",
            title="Average Rental Price by Postcode",
            labels={
                "Average Rent": "Average Rent (£)",
                "Postcode District": "London Postcode"
            },
            color="Average Rent",
            color_continuous_scale="Blues"
        )

        fig.update_traces(
            texttemplate="£%{text:,.0f}",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            height=450,
            coloraxis_showscale=False,
            margin=dict(l=20, r=70, t=60, b=30)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("Select at least one postcode district to compare.")

    st.markdown("---")

    # Rental price distribution
    st.subheader("Rental Price Distribution")

    distribution_fig = px.histogram(
        market_data,
        x="rent",
        nbins=35,
        title="Distribution of Rental Prices",
        labels={"rent": "Rental Price (£)"},
        color_discrete_sequence=["#2879B9"]
    )

    distribution_fig.update_layout(
        template="plotly_white",
        height=400,
        showlegend=False
    )

    st.plotly_chart(
        distribution_fig,
        use_container_width=True
    )

    # Detailed area table
    st.subheader("London Area Comparison")

    st.dataframe(
        area_rent,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# DEPOSIT ANALYSIS PAGE
# ==================================================

elif page == "Deposit Analysis":

    show_page_banner(
        "💰 London Deposit Analysis",
        "Explore deposit costs and compare average property deposits across London."
    )
    st.markdown("---")

    # Prepare deposit data
    deposit_data = df.copy()

    deposit_data["deposit"] = pd.to_numeric(
        deposit_data["deposit"], errors="coerce"
    )

    deposit_data["subdistrict_code"] = (
        deposit_data["subdistrict_code"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    deposit_data = deposit_data[
        (deposit_data["deposit"] > 0)
        & (~deposit_data["subdistrict_code"].isin(
            ["NAN", "NONE", ""]
        ))
    ].copy()

    if deposit_data.empty:
        st.warning("No valid deposit data is available.")

    else:

        # Deposit statistics
        average_deposit = deposit_data["deposit"].mean()
        highest_deposit = deposit_data["deposit"].max()
        total_properties = len(deposit_data)

        st.subheader("Deposit Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Deposit",
            f"£{average_deposit:,.0f}"
        )

        col2.metric(
            "Highest Deposit",
            f"£{highest_deposit:,.0f}"
        )

        col3.metric(
            "Properties Analysed",
            f"{total_properties:,}"
        )

        st.markdown("---")

        # Average deposit by area
        st.subheader("Average Deposit by London Area")

        deposit_by_area = (
            deposit_data.groupby("subdistrict_code")["deposit"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

        deposit_by_area.columns = [
            "Postcode District",
            "Average Deposit"
        ]

        deposit_by_area["Average Deposit"] = (
            deposit_by_area["Average Deposit"].round(2)
        )

        selected_areas = st.multiselect(
            "Select postcode districts to compare",
            options=deposit_by_area["Postcode District"].tolist(),
            default=deposit_by_area.head(5)[
                "Postcode District"
            ].tolist()
        )

        if selected_areas:

            comparison = deposit_by_area[
                deposit_by_area["Postcode District"].isin(
                    selected_areas
                )
            ].sort_values("Average Deposit")

            fig = px.bar(
                comparison,
                x="Average Deposit",
                y="Postcode District",
                orientation="h",
                text="Average Deposit",
                title="Average Deposit Across London",
                labels={
                    "Average Deposit": "Average Deposit (£)",
                    "Postcode District": "Postcode District"
                },
                color="Average Deposit",
                color_continuous_scale="Blues"
            )

            fig.update_traces(
                texttemplate="£%{text:,.0f}",
                textposition="outside"
            )

            fig.update_layout(
                template="plotly_white",
                height=450,
                coloraxis_showscale=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("Select at least one postcode district.")

        st.markdown("---")

        # Deposit distribution
        st.subheader("Deposit Distribution")

        distribution_fig = px.histogram(
            deposit_data,
            x="deposit",
            nbins=35,
            title="Distribution of Property Deposits",
            labels={"deposit": "Deposit (£)"},
            color_discrete_sequence=["#2879B9"]
        )

        distribution_fig.update_layout(
            template="plotly_white",
            height=400,
            showlegend=False
        )

        st.plotly_chart(
            distribution_fig,
            use_container_width=True
        )

        # Detailed table
        st.subheader("London Deposit Comparison")

        st.dataframe(
            deposit_by_area,
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# ABOUT PAGE
# ==================================================


elif page == "About":

    show_page_banner(
        "🏡 About London LeaseLogic",
        "A data-driven platform designed to help users explore rental prices, understand deposit costs and make more informed housing decisions across London."
    )

    st.markdown("## Our Purpose")

    st.write("""
    Finding suitable accommodation in London can be challenging,
    especially when rental prices and deposits vary significantly
    between areas.

    Our project aims to make rental information easier to understand
    by using housing data, visualisations and machine learning
    techniques to explore and estimate rental prices.
    """)

    st.markdown("---")

    st.markdown("## What Does Our Platform Offer?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏠 Rental Price Estimation")
        st.write("""
        Explore estimated rental prices using property
        characteristics and relevant housing information.
        """)

        st.markdown("### 📊 Rental Market Insights")
        st.write("""
        Compare rental prices across London postcode
        districts and explore market trends through charts.
        """)

    with col2:
        st.markdown("### 💰 Deposit Analysis")
        st.write("""
        Understand average deposit costs and compare
        deposit prices across different London areas.
        """)

        st.markdown("### 📈 Data Visualisation")
        st.write("""
        Interactive charts and statistics help users
        understand the London rental market more clearly.
        """)

    st.markdown("---")

    st.markdown("## How It Works")

    st.write("""
    Our platform uses cleaned housing data to explore rental
    market patterns. Data analysis and visualisations help
    identify differences between London areas, while machine
    learning can be used to generate rental price estimates.
    """)

    st.markdown("---")

    st.markdown("## Our Aim")

    st.write("""
    Our aim is to make housing information more accessible,
    support better understanding of rental affordability and
    help users make more informed decisions when exploring
    accommodation in London.
    """)

    st.info(
        "Please note: Rental estimates are indicative only "
        "and should not be treated as guaranteed rental prices."
    )
