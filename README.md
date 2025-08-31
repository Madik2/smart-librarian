Smart Librarian – AI Book Recommender (with RAG)

An AI-powered app that recommends books based on user interests using **GPT + Retrieval-Augmented Generation (RAG)** with **ChromaDB** and **OpenAI Embeddings**.

---

## 🚀 Features

- Semantic book search using OpenAI embeddings (`text-embedding-ada-002`)
- Vector search via **ChromaDB**
- Friendly recommendations powered by **GPT-4o**
- Real-time book summaries using local `get_summary_tool`
- Input filtering: avoids gibberish and unrelated prompts
- Similarity scoring for transparency

---

## 📂 Folder Structure

smart_librarian/
│
├── app.py # Main Streamlit app
├── load_books_to_chroma.py # Script to parse and index books
├── get_summary_tool.py # Local function to get full summaries
├── book_summaries.txt # Source of book summaries
├── chroma_store/ # Local vector database
├── .env # OpenAI API key
├── requirements.txt
└── README.md

--- 
## 🔧 Setup Instructions

1. **Clone the repo**  
2. **Create a virtual environment**  
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
3. **Install dependencies**
pip install -r requirements.txt
4. **Set your OpenAI key**
Create a .env file:
OPENAI_API_KEY=your_key_here
5. **Load books into vector DB**
python load_books_to_chroma.py
6. **Run the app**
streamlit run app.py

--- 

## Environment Variables
Create a `.env` file in the root directory with your OpenAI key

---

## How it works

The app takes your prompt (e.g. "I want a story about war and survival")
It embeds your query using OpenAI and searches in ChromaDB
The top semantic matches are shown with their similarity score
If a book is relevant enough (distance < 0.6), GPT-4o generates a conversational recommendation
Then, a local tool provides a full summary of that book

---

##  Prompts example
Prompt	Result
magic and friendship	    ✅ Returns Harry Potter or Hobbit
love sacrifice	            ✅ Returns Book Thief / Narnia
asdf qwer blblblbl	        ❌ Rejected (nonsense input)
dragons	                    ❌ Rejected (too short)
war rebellion	            ✅ Returns 1984, Hunger Games

---

 ## Similarity Scores

You will see scores like:

The Hobbit – Distance: 0.418
1984 – Distance: 0.611


➡️ Lower = better semantic match.
Only books with score < 0.6 are accepted by default.

---

## Dependencies

openai
chromadb
streamlit
python-dotenv
nltk (for input filtering)
tqdm (for load script)

---

## Notes

All book data is local – no internet needed after loading
Uses OpenAI only for embedding + recommendation generation
NLTK is used to detect fake words in prompts