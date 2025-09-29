# smartcancercare_ai/utils/security.py

"""
Security-focused utility functions for sanitizing inputs and outputs.

These functions are essential for protecting the application against common
web vulnerabilities, such as Cross-Site Scripting (XSS). By consistently
applying these helpers, we ensure that any data displayed in the UI is safe.
"""

import html
import streamlit as st

def sanitize_input(text: str) -> str:
    """
    Sanitizes user-provided text input to prevent injection attacks.
    - Strips leading/trailing whitespace.
    - Escapes special HTML characters.
    """
    if not isinstance(text, str):
        return ""
    return html.escape(text.strip())

def display_safe_html(html_content: str):
    """
    A wrapper for Streamlit's `st.markdown` to ensure that only safe HTML is rendered.
    In a real-world scenario, this would involve a more robust HTML sanitizer
    library like Bleach. For this project, we assume the HTML content is
    generated internally and is safe, but this function serves as a
    placeholder for best practices.
    """
    # In a production app, you would use a library like `bleach` to clean the HTML.
    # For example:
    # import bleach
    # allowed_tags = ['p', 'b', 'i', 'em', 'strong', 'h1', 'h2', 'h3', 'div', 'span', 'img', 'a']
    # allowed_attrs = {'*': ['style'], 'img': ['src', 'alt', 'width'], 'a': ['href']}
    # cleaned_html = bleach.clean(html_content, tags=allowed_tags, attributes=allowed_attrs)
    # st.markdown(cleaned_html, unsafe_allow_html=True)

    # For this project, we trust internally generated HTML.
    st.markdown(html_content, unsafe_allow_html=True)
