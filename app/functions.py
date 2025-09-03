
# libraries
# import streamlit as st # page config, container, sidebar, logo, columns, feedback, success, subheader, secrets, divider, session state
# import streamlit_lottie as st_lottie # done
# import json # load, dumps
# import app.elements as ele # contact header, extra space, contact form, feedback section, footer section, description data, answer card


from streamlit import container, sidebar, logo, columns, feedback, success, subheader, secrets, divider, cache_data, markdown, cache_resource, write, button
import json
from app.elements import contact_header, extra_space, contact_form, feedback_section, footer_section, description_data, answer_card

# sidebar
def sidebar_section():
    # App logo
    with container(key="LogoSection"):
        logo("assets/image/logo.png", size='large') 

    # Feedback
    with container(key="FeedbackHeading"):
        feedback_section()
    
        l_col_1, m_col_1, r_col_1 = columns([1, 2, 1])
        with m_col_1:
            feedback_ = feedback("stars", key="feedback")
        if feedback_:
            success("Thank you for your feedback!", icon="✅")

    # footer section
    with container(key="FooterSection"):
        footer_section()


# Calculate Charactersq
@cache_data
def calculate_characters(text):
    if text:
        return len(text)
    return 0

# Calculate Words
@cache_data
def calculate_words(text):
    if text:
        return len(text.split())
    return 0

# Calculate Lines
@cache_data
def calculate_lines(text):
    if text:
        return len(text.splitlines())
    return 0

# Calculate Paragraphs
@cache_data
def calculate_paragraphs(text):
    if text:
        return len(text.split('\n\n'))
    return 0

# Calculate sentences
@cache_data
def calculate_sentences(text):
    if text:
        # A simple heuristic to count sentences based on punctuation
        return text.count('.') + text.count('!') + text.count('?')
    return 0

# Calculate number of Reading time (seconds)
@cache_data
def calculate_reading(text):
    if not text:
        return 0
    # Average reading speed is about 200-250 words per minute
    # Using 200 wpm = 3.33 words per second
    words = calculate_words(text)
    reading_time = round(words / 3.33)
    return max(1, reading_time)  # Return at least 1 second

# Calculate number of unique words
@cache_data
def calculate_unique_words(text):
    if not text:
        return 0
    # Convert to lowercase and split into words
    words = text.lower().split()
    # Remove punctuation and get unique words
    unique_words = set(word.strip('.,!?()[]{}":;') for word in words)
    # Remove empty strings that might result from punctuation-only items
    unique_words.discard('')
    return len(unique_words)

# calculate dict of top 10 Keywords and their density in percentages
@cache_data
def calculate_keywords(text):
    if not text:
        return {}
    
    # Convert to lowercase and split into words
    words = text.lower().split()
    # Remove punctuation
    words = [word.strip('.,!?()[]{}":;') for word in words]
    # Remove empty strings
    words = [word for word in words if word]
    
    # Common English stop words to exclude
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 
                  'in', 'on', 'at', 'to', 'for', 'is', 
                  'are', 'was', 'were'}
    
    # Count word frequencies excluding stop words
    word_freq = {}
    total_words = 0
    for word in words:
        if word not in stop_words and len(word) > 1:
            word_freq[word] = word_freq.get(word, 0) + 1
            total_words += 1
    
    # Calculate percentages and get top 10
    if total_words > 0:
        keyword_density = {word: (count / total_words * 100) 
                         for word, count in word_freq.items()}
        # Sort by percentage and get top 10
        top_keywords = dict(sorted(keyword_density.items(), 
                                 key=lambda x: x[1], 
                                 reverse=True)[:10])
        return top_keywords
    return {}

# loading css file
@cache_data
def local_css(file_name):
    with open(file_name) as f:
        markdown(
            f"<style>{f.read()}</style>", 
            unsafe_allow_html=True
    )

# animation function
@cache_data
@cache_resource
def load_lottie_file(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)

# FAQ Section
def unique_faq_section():
    # create button for each question
    l_col_1, r_col_1 = columns(2)
    with r_col_1:
        markdown('<div style="text-align: center;"><h6>Click to Get <span style="color: #A78BFA;"><b>Answer<b></span> to FAQs</h6></div>', unsafe_allow_html=True)
    for question, answer in description_data.items():
        with l_col_1:
            if button(question):
                with r_col_1:
                    # writing answer in the container
                    answer_card(answer_text=answer)
                    box = write("")
    extra_space(1)
    divider()
    
