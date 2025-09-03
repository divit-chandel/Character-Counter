# introduction  // Author: Divit Chandel
"""
Name: Character Counter By NextRealm
Version: 1.0
"""

# Libraries
from streamlit import (
    set_page_config, container, sidebar, 
    spinner, text_area, button, audio,
    download_button, info, error, columns, session_state, toast
)
from app.elements import (
    feedback_section, footer_section, main_header,
    extra_space, metric_cards, metric_card_for_list
)
from app.functions import (
    sidebar_section, calculate_characters, calculate_words,
    calculate_lines, calculate_paragraphs, calculate_sentences,
    calculate_reading, calculate_unique_words, calculate_keywords
)
from gtts import gTTS
from io import BytesIO
from time import sleep

# page configuration
set_page_config(
    page_title="Character Counter By NextRealm",
    page_icon="assets/image/icon.png",
    layout="centered",
)

# TODO: Make the app FAST using @st.cache and st.session state
# TODO: Make the app more SEO Friendly
# TODO: Remove unnecessary animation files

# Initialize session state for text input if not exists
if 'text_input' not in session_state:
    session_state.text_input = ""

if 'audio_bytes' not in session_state:
    session_state.audio_bytes = None

# main content heading
with container(key="Heading"):
    main_header()

# sidebar
with sidebar:
    sidebar_section()

# main text input
with container(key="TextInput"):
    text = text_area(
        "Paste your text here",
        value=session_state.text_input,
        placeholder="Type or paste your text here...",
        height=200,
        key="text_input"
    )
    run_button = button("Calculate Metrics !!!", type="primary")
    extra_space(1)  # Add some space for better layout

# doing the shii
with container(key="Metrics"):
    if run_button:
        with spinner("Please Wait, Promise It'll be quick"):
            try:
                # func.text_to_speech(text=text)  # Call the function to convert text to speech
                try:
                    # Create an in-memory bytes buffer
                    audio_bytes = BytesIO()
                                    
                    # Create gTTS object and save to buffer
                    tts = gTTS(text=text, lang='en')
                    tts.write_to_fp(audio_bytes)
                    
                    # Seek to the beginning of the buffer
                    audio_bytes.seek(0)           
                    
                    # Play the audio using Streamlit
                    audio(audio_bytes, format='audio/mp3') 
                    
                except Exception as e:
                    print(None)

                # Calculate metrics
                characters = calculate_characters(text)
                words = calculate_words(text)
                lines = calculate_lines(text)
                paragraphs = calculate_paragraphs(text)                
                sentences = calculate_sentences(text)
                read_time = calculate_reading(text)
                unique_words = calculate_unique_words(text)
                keywords = calculate_keywords(text)
                    
                # creating colums for metric #1
                l_col_2, m_col_2, m2_col_2, r_col_2 = columns([1, 1, 1, 1])
                    
                # present metrics in columns
                with l_col_2:
                    metric_cards("Characters", characters)
                    extra_space(1)

                with m_col_2:
                    metric_cards("Words", words)
                    extra_space(1)

                with m2_col_2:
                    metric_cards("Lines", lines)
                    extra_space(1)

                with r_col_2:
                    metric_cards("Paragraphs", paragraphs)
                    extra_space(1)
                    
                l_col_3, m_col_3, r_col_3 = columns([1, 1, 2])

                with l_col_3:
                    metric_cards("Sentences", sentences)
                    extra_space(1)

                with m_col_3:
                    metric_cards("Read T.(s)", read_time)
                    extra_space(1)

                    # Add a button to download the audio
                    audio_bytes.seek(0)  # Reset buffer position
                    download_button(
                        label="Download Audio...",
                        data=audio_bytes,
                        file_name="text_to_speech.mp3",
                        mime="audio/mp3",
                        type="primary",
                    )
                    extra_space(1)
                
                with r_col_3:
                    # create a bullet list of keywords
                    if keywords:
                        keyword_list = sorted(keywords.items(), key=lambda x: x[1], reverse=True)[:10]
                        # Create a single metric card with all keywords
                        keyword_items = "\n".join([f"<li><b>{keyword}</b>: {density:.2f}%</li>" for keyword, density in keyword_list])
                        metric_card_for_list("Unique Words", unique_words, keyword_items)
                    else:
                        info("No keywords found in text.", icon="ℹ️")
            except Exception as e:
                error(f"Error Happened, Don't forget to report it on contact: {str(e)}")
            toast("You're text is done!", icon="😀")
    else:
        info("Please fill the textbox & press the button to activate", icon="⚠️")
