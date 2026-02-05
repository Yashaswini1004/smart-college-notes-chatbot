# Note:
# Endee server must be running on localhost:8080 before executing this script.
# This script demonstrates semantic search using Endee as a vector database.

from endee import Endee

# Initialize Endee client
client = Endee()

# Create an index
index = client.create_index(name="college-notes")

# Load notes
with open("notes.txt", "r", encoding="utf-8") as f:
    notes = f.read().split("\n\n")

# Add notes to index
for note in notes:
    index.add({"text": note})

print("Notes indexed successfully!")

# Chat loop
while True:
    query = input("\nAsk a question (or type 'exit'): ")
    if query.lower() == "exit":
        break

    results = index.search(query, top_k=1)
    print("\nAnswer:")
    print(results[0]["text"])