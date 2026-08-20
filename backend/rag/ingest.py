import os
import fitz  # PyMuPDF
import json
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.config import settings
from backend.rag.retriever import RAGRetriever

def load_md_file(path: str) -> str:
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def load_pdf_file(path: str) -> str:
    text = ""
    with fitz.open(path) as doc:
        for page in doc:
            text += page.get_text()
    return text

def reset_collection(retriever: RAGRetriever):
    """Supprime et recrée la collection."""
    try:
        retriever.client.delete_collection("tnd_eur_kb")
        print("Collection 'tnd_eur_kb' supprimée.")
    except:
        pass
    return retriever.client.get_or_create_collection("tnd_eur_kb")

def run_ingestion():
    kb_path = settings.KB_DIR
    retriever = RAGRetriever()
    collection = reset_collection(retriever)
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=600, 
        chunk_overlap=80
    )
    
    doc_count = 0
    chunk_total = 0
    
    for filename in os.listdir(kb_path):
        filepath = os.path.join(kb_path, filename)
        content = ""
        doc_type = ""
        
        if filename.endswith(".md"):
            content = load_md_file(filepath)
            doc_type = "md"
        elif filename.endswith(".pdf"):
            content = load_pdf_file(filepath)
            doc_type = "pdf"
        else:
            continue
            
        # Splitter en chunks
        chunks = text_splitter.split_text(content)
        
        ids = []
        embeddings = []
        metadatas = []
        documents = []
        
        for i, chunk_text in enumerate(chunks):
            chunk_id = f"{filename}_{i}"
            embedding = retriever.embed_sync(chunk_text)
            
            ids.append(chunk_id)
            embeddings.append(embedding)
            documents.append(chunk_text)
            metadatas.append({
                "source": filename,
                "chunk_id": i,
                "doc_type": doc_type
            })
            
        # Fix #5 : Vérification des IDs existants pour éviter les doublons
        existing = collection.get(ids=ids)
        existing_ids = set(existing['ids']) if existing['ids'] else set()
        
        new_ids, new_embeddings, new_docs, new_metas = [], [], [], []
        for i, chunk_id in enumerate(ids):
            if chunk_id not in existing_ids:
                new_ids.append(ids[i])
                new_embeddings.append(embeddings[i])
                new_docs.append(documents[i])
                new_metas.append(metadatas[i])
        
        if new_ids:
            # Insertion par lots dans ChromaDB
            collection.add(
                ids=new_ids,
                embeddings=new_embeddings,
                metadatas=new_metas,
                documents=new_docs
            )
        else:
            print(f"  → Aucun nouveau chunk pour {filename} (déjà indexé)")
        
        doc_count += 1
        chunk_total += len(chunks)
        print(f"Traité: {filename} ({len(chunks)} chunks)")

    print(f"\nRésumé de l'ingestion :")
    print(f"- Documents traités : {doc_count}")
    print(f"- Chunks insérés : {chunk_total}")

if __name__ == "__main__":
    run_ingestion()
