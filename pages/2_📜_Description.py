from streamlit import (
    set_page_config, sidebar, container
)
from app.elements import (
    main_header, descriptive_content, extra_space
)
from app.functions import sidebar_section

# page configuration
set_page_config(
    page_title="Character Counter By NextRealm",
    page_icon="assets/image/icon.png",
    layout="centered",
)
# sidebar
with sidebar:
    sidebar_section()

# main content heading
with container(key="Heading"):
    main_header()

# main text
with container(key="Whole Description"):
    descriptive_content()
