import streamlit as st
from utils.search import search_web
from utils.extractor import extract_content
from utils.summarizer import generate_summary

st.set_page_config(page_title="AI Research Agent", layout="wide")
st.title("🔎 AI Research Agent")

topic = st.text_input("Enter your research topic or query:")

if st.button("Search and Summarize"):
    with st.spinner("Searching the web..."):
        search_results = search_web(topic)

    if not search_results:
        st.error("No results found. Try another query.")
        st.stop()

    st.success(f"Found {len(search_results)} results.")

    extracted_contents = []
    for result in search_results:
        content = extract_content(result.get("link"))
        if content:
            extracted_contents.append(content)

    if not extracted_contents:
        st.error("Failed to extract any articles.")
        st.stop()

    # Combine extracted content
    combined_content = ""
    for c in extracted_contents:
        combined_content += f"Title: {c['title']}\nSummary: {c['summary']}\nSource: {c['url']}\n\n"

    with st.spinner("Generating summary with AI..."):
        summary = generate_summary(combined_content, topic)

    st.header("📝 Summary")
    st.write(summary)

    st.header("📚 Sources")
    for c in extracted_contents:
        publish_date = c['publish_date'] if c['publish_date'] else "Unknown"
        st.markdown(f"- [{c['title']}]({c['url']}) - Published: {publish_date}")
