import os
import codecs
import chromadb
from dotenv import load_dotenv
from openai import OpenAI

# Load OpenAI API key
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Initialize OpenAI and ChromaDB clients
openai_client = OpenAI(api_key=openai_api_key)
client = chromadb.PersistentClient(path="./chroma_store")

# Delete existing collection if exists
try:
    client.delete_collection("books")
    print("🗑️ Existing collection 'books' deleted.")
except Exception as e:
    print("⚠️ Could not delete collection:", e)

# Create new collection
collection = client.get_or_create_collection(name="books")

# Load book summaries from file
def parse_book_summaries(file_path="book_summaries.txt"):
    with codecs.open(file_path, "r", "utf-8") as f:
        content = f.read()
    entries = content.split("## Title: ")[1:]
    books = []
    for entry in entries:
        lines = entry.strip().split("\n", 1)
        if len(lines) == 2:
            title = lines[0].strip()
            summary = lines[1].strip()
            books.append((title, summary))
    return books

# Main logic
def main():
    books = parse_book_summaries()
    print(f"📖 Found {len(books)} books.")
    if not books:
        print("⚠️ No books found or file format incorrect.")
        return

    ids = [f"id_{i}" for i, _ in enumerate(books)]
    documents = [summary for _, summary in books]
    metadatas = [{"title": title} for title, _ in books]

    # Generate embeddings with OpenAI ada-002
    embeddings = []
    for doc in documents:
        response = openai_client.embeddings.create(
            model="text-embedding-ada-002",  # ✅ stable model
            input=doc
        )
        vector = response.data[0].embedding
        embeddings.append(vector)

    # Add to Chroma collection
    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    print(f"✅ Loaded {len(books)} books into 'books' collection.")

if __name__ == "__main__":
    main()
