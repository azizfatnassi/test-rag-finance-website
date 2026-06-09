from backend.rag.retriever import retriever

query = "Quelle stratégie pour un importateur quand le taux TND/EUR monte ?"
results = retriever.search(query, top_k=3)

print(f"Query: {query}\n")
for i, res in enumerate(results):
    print(f"Result {i+1}:")
    print(f"Source: {res['metadata']['source']}")
    print(f"Text snippet: {res['text'][:200]}...")
    print("-" * 30)
