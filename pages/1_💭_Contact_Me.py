# Another Page
"""
- Contact Me Page
"""

from streamlit import (
    set_page_config, container, sidebar,
    subheader, secrets, divider
)
from app.elements import (
    contact_header, extra_space, contact_form
)
from app.functions import (
    sidebar_section, local_css, unique_faq_section, load_lottie_file
)
from streamlit_lottie import st_lottie

# Remove st, func, ele prefixes from the rest of the code and use the imported functions directly

# page configuration
set_page_config(
    page_title="Contact Me", 
    page_icon="assets/image/icon.png", 
    layout="centered",
)

# main contact title
with container(key="ContactTitle"):
    contact_header()

with sidebar:
    sidebar_section()

# contact me form
with container(key="ContactContainer"):
    # loading css file
    local_css("styles/style.css")

    # contact me header
    subheader("📬 Contact Me")
    extra_space(1)

    # contact form
    contact_form(
        email=secrets["email"] 
        )
    extra_space(1)

with container(key="Animation"):
    # animation section
    st_lottie( 
        load_lottie_file("assets/animations/5th_lottie_anime.json"),
        quality="high",
        reverse=True,
        key="ask_me",
        height=250,
        loop=True,
        speed=2,
        width=None,
    )
    divider()

# Last bit of things
with container(key="AskMeContainer"):

    subheader("🤔 Frequently Ask Questions !!!")
    extra_space(1)

    # FAQ Section
    unique_faq_section()

