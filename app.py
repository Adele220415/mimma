
# Import Streamlit for building the web application.
# Import html to safely display text retrieved from the dataset.
import streamlit as st
import html

# Import the recommendation function from the recommendation engine.
from recommendation_engine import recommend


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

# Configure the browser tab title, page icon and application layout.
st.set_page_config(
    page_title="movi | Discover Movies",
    page_icon="🎬",
    layout="wide"
)


# --------------------------------
# CUSTOM STYLING
# --------------------------------

# Apply custom CSS to create movi's Midnight Romance theme.
# The styling controls the background, fonts, colours, buttons,
# navigation, search fields and recommendation cards.

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background-color: #080910;
    color: #E8DCE7;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 4rem;
    max-width: 1250px;
}

#MainMenu, footer {
    visibility: hidden;
}

/* Navigation styling */

.nav-logo {
    font-family: 'Playfair Display', serif;
    font-size: 34px;
    font-weight: 700;
    color: #D98BA8;
    letter-spacing: -1px;
}

.nav-subtitle {
    color: #9B899C;
    font-size: 12px;
    margin-top: -8px;
}

/* Hero section styling */

.hero {
    background: linear-gradient(
        115deg,
        #191323 0%,
        #301629 55%,
        #762D50 100%
    );
    border: 1px solid #49253D;
    border-radius: 22px;
    padding: 55px 45px;
    margin-top: 35px;
    margin-bottom: 35px;
}

.hero-label {
    color: #D98BA8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 48px;
    color: #E8DCE7;
    margin: 15px 0;
}

.hero p {
    color: #D2BCCC;
    font-size: 16px;
    max-width: 550px;
    line-height: 1.7;
}

/* Section heading and subtitle styling */

.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    color: #E8DCE7;
    margin-top: 35px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #9B899C;
    font-size: 14px;
    margin-bottom: 22px;
}

/* Search input and dropdown styling */

.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    background-color: #191323;
    color: #E8DCE7;
    border-color: #49253D;
    border-radius: 10px;
}

.stTextInput label, .stSelectbox label {
    color: #D98BA8 !important;
}

/* Discover button styling */

.stButton button {
    background-color: #762D50;
    color: white;
    border: 1px solid #9B496C;
    border-radius: 10px;
    font-weight: 600;
    min-height: 45px;
    transition: 0.2s;
}

.stButton button:hover {
    background-color: #914064;
    color: white;
    border-color: #D98BA8;
}

/* Recommendation card styling */

.movie-card {
    background-color: #191323;
    border: 1px solid #38253A;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 15px;
    min-height: 190px;
}

.movie-card h3 {
    color: #E8DCE7;
    font-family: 'Playfair Display', serif;
    font-size: 21px;
    margin-bottom: 8px;
}

.movie-meta {
    color: #D98BA8;
    font-size: 12px;
    margin-bottom: 12px;
}

.movie-description {
    color: #BBAEBD;
    font-size: 13px;
    line-height: 1.6;
}

.score {
    display: inline-block;
    background-color: #382035;
    color: #D98BA8;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 12px;
    margin-top: 12px;
}

hr {
    border-color: #302236;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# NAVIGATION
# --------------------------------

# Divide the navigation bar into four columns.
nav1, nav2, nav3, nav4 = st.columns([2, 1, 1, 1])

# Display the movi logo and tagline.
with nav1:
    st.markdown("""
    <div class="nav-logo">movi.</div>
    <div class="nav-subtitle">YOUR NEXT FAVOURITE STORY</div>
    """, unsafe_allow_html=True)

# Display the navigation labels.
with nav2:
    st.markdown("<p style='color:#D98BA8; padding-top:12px;'>Home</p>",
                unsafe_allow_html=True)

with nav3:
    st.markdown("<p style='color:#BBAEBD; padding-top:12px;'>Movies</p>",
                unsafe_allow_html=True)

with nav4:
    st.markdown("<p style='color:#BBAEBD; padding-top:12px;'>TV Shows</p>",
                unsafe_allow_html=True)

# Add a divider below the navigation bar.
st.divider()


# --------------------------------
# HERO SECTION
# --------------------------------

# Display the main welcome section of the application.
# HTML is used to control the layout and appearance of the section.

st.markdown("""
<div class="hero">
    <div class="hero-label">WELCOME TO MOVI</div>
    <h1>Every great story<br>starts somewhere.</h1>
    <p>
        Discover stories worth watching.
        Find movies and TV shows that match your taste
        with recommendations made just for your next watch.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# SEARCH SECTION
# --------------------------------

# Display instructions to help users search for content.
st.markdown(
    '<div class="section-heading">Find your next favourite</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Search for a movie or TV show to discover similar titles.</div>',
    unsafe_allow_html=True
)

# Create three columns for the title input, content type and search button.
search_col, type_col, button_col = st.columns([3, 1.5, 1])

# Allow users to enter the title they want recommendations for.
with search_col:
    title = st.text_input(
        "Search title",
        placeholder="e.g. Sankofa, The Starling..."
    )

# Allow users to select the type of content they are searching for.
with type_col:
    content_type = st.selectbox(
        "Content type",
        ["All", "Movie", "TV Show"]
    )

# Display the Discover button that starts the recommendation process.
with button_col:
    st.markdown("<div style='height:28px'></div>",
                unsafe_allow_html=True)
    search_clicked = st.button(
        "Discover",
        use_container_width=True
    )


# --------------------------------
# RECOMMENDATIONS
# --------------------------------

# Check whether the user has clicked the Discover button.
if search_clicked:

    # Ensure the user has entered a title before continuing.
    if not title.strip():
        st.warning("Please enter a movie or TV show title.")

    else:
        # Convert the selected content type into the format
        # expected by the recommendation function.
        # None allows the engine to search without an initial type filter.
        selected_type = (
            None if content_type == "All"
            else content_type
        )

        # Call the recommendation engine with the user's search details.
        results = recommend(
            title,
            content_type=selected_type
        )

        # Add a divider and heading before displaying the results.
        st.markdown("---")

        st.markdown(
            '<div class="section-heading">Your recommendations</div>',
            unsafe_allow_html=True
        )

        # Check whether the recommendation engine returned an error message.
        if isinstance(results, str):
            st.warning(results)

        # If recommendations are available, display each result.
        elif not results.empty:

            # Display the title entered by the user.
            # html.escape() helps prevent unsafe HTML from being displayed.
            st.markdown(
                f'<div class="section-subtitle">Because you searched for {html.escape(title)}</div>',
                unsafe_allow_html=True
            )

            # Loop through the recommendation results one row at a time.
            for _, movie in results.iterrows():

                # Safely retrieve and prepare the movie information.
                safe_title = html.escape(str(movie["title"]))
                safe_type = html.escape(str(movie["type"]))
                safe_genres = html.escape(str(movie["listed_in"]))
                safe_description = html.escape(str(movie["description"]))

                # Retrieve the release year and similarity score.
                year = int(movie["release_year"])
                score = float(movie["similarity_score"])

                # Display each recommendation inside a styled card.
                st.markdown(f"""
                <div class="movie-card">
                    <h3>{safe_title}</h3>
                    <div class="movie-meta">
                        {safe_type} &nbsp; • &nbsp; {year}
                    </div>
                    <div class="movie-description">
                        {safe_genres}<br><br>
                        {safe_description}
                    </div>
                    <div class="score">
                        Similarity: {score:.3f}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # Display a message if no recommendations are available.
        else:
            st.info("No recommendations found.")


# --------------------------------
# FOOTER
# --------------------------------

# Display the application logo, tagline and closing message.
st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:20px; color:#806E83;">
    <span style="color:#D98BA8; font-family:'Playfair Display'; font-size:22px;">
        movi.
    </span>
    <br>
    Discover something worth watching.
    <br><br>
    <span style="font-size:11px;">
        YOUR NEXT FAVOURITE STORY
    </span>
</div>
""", unsafe_allow_html=True)
