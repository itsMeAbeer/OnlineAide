from app.knowledge.database import KnowledgeDatabase

db = KnowledgeDatabase()

collection = db.collection

print("Total documents:", collection.count())

results = collection.get()

print("\nIDs:")
print(results["ids"])

print("\nDocuments:")
for doc in results["documents"]:
    print("-" * 40)
    print(doc[:200])

print("\nMetadata:")
for meta in results["metadatas"]:
    print(meta)