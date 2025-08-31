
import os
import streamlit as st
import random
import re
from dotenv import load_dotenv
import chromadb
from get_summary_tool import get_summary_by_title
from openai import OpenAI

# Download and load NLTK English words
import nltk
from nltk.corpus import words
nltk.download("words")
english_words = set(words.words())

# 1. Load API key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 2. Initialize OpenAI and Chroma clients
openai_client = OpenAI(api_key=OPENAI_API_KEY)
client = chromadb.PersistentClient(path="./chroma_store")
collection = client.get_collection(name="books")  # No embedding_function needed

# 3. Streamlit UI
st.set_page_config(page_title="📚 Smart Librarian", page_icon="📖")
st.title("📚 Smart Librarian – AI Book Recommendations")

# 4. User input
prompt = st.text_input("Describe what kind of book you're looking for (e.g. 'magic', 'war', 'love', 'adventure'): ")

if st.button("Recommend"):
    if not prompt.strip():
        st.warning("⚠️ Please enter a topic or interest.")
        st.stop()

    # ✅ Smart filter using real English words
    user_words = [w.lower() for w in prompt.strip().split() if w.isalpha()]
    real_words = [w for w in user_words if w in english_words]

    if len(real_words) < 2:
        st.error("❌ Please use at least two meaningful English words.")
        st.stop()

    # 5. Generate query embedding using ada-002
    try:
        embedding_response = openai_client.embeddings.create(
            model="text-embedding-ada-002",
            input=prompt
        )
        query_vector = embedding_response.data[0].embedding
    except Exception as e:
        st.error(f"❌ Failed to generate embedding: {e}")
        st.stop()

    # 6. Query ChromaDB
    try:
        search = collection.query(
            query_embeddings=[query_vector],
            n_results=5,
            include=["metadatas", "documents", "distances"]
        )
    except Exception as e:
        st.error(f"❌ Query error: {e}")
        st.stop()

    if not search["documents"] or not search["metadatas"]:
        st.error("❌ No results returned.")
        st.stop()

    distances = search["distances"][0]
    titles = [meta["title"] for meta in search["metadatas"][0]]

    # 7. Show similarity scores
    with st.expander("🔍 Similarity scores"):
        for i, dist in enumerate(distances):
            st.write(f"{titles[i]} – Distance: {dist:.3f}")

    # 8. Filter by distance threshold
    distance_threshold = 0.6
    valid_indices = [i for i, dist in enumerate(distances) if dist < distance_threshold]

    if not valid_indices:
        st.error("❌ No relevant book found. Try a different topic.")
        st.stop()

    # 9. Pick random valid result
    chosen_index = random.choice(valid_indices)
    summary = search["documents"][0][chosen_index]
    title = search["metadatas"][0][chosen_index]["title"]

    # 10. GPT-based recommendation
    try:
        chat_response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": (
                    "You are a helpful AI book librarian. Based on the user interest and the following book, "
                    "respond with a friendly, short recommendation. Only suggest the given book title."
                )},
                {"role": "user", "content": (
                    f"User interest: {prompt}\nSuggested book: {title}\nBook summary snippet:\n{summary}"
                )}
            ]
        )
        response_text = chat_response.choices[0].message.content
    except Exception as e:
        st.error(f"❌ GPT error: {e}")
        st.stop()

    # 11. Display recommendation
    st.subheader("📖 AI Recommendation:")
    st.markdown(response_text)
    st.caption(f"🔗 Similarity score: {distances[chosen_index]:.3f}")

    # 12. Show full summary
    full_summary = get_summary_by_title(title)
    st.subheader(f"📘 Full Summary for “{title}”")
    st.write(full_summary)
