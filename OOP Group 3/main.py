import os
from Classes.search_engine import SearchEngine
from Utils.file_document_loader import FileDocumentLoader

def display_menu():
    print("\n" + "="*50)
    print("DOCUMENT SEARCH ENGINE")
    print("="*50)
    print("1. Load documents from folder")
    print("2. Search in loaded documents")
    print("3. Show loaded file information")
    print("4. Exit")
    print("-"*50)
    return input("Enter your choice (1-4): ")

def load_folder(engine):
    folder_path = input("Enter folder path (or press Enter for 'documents/'): ").strip()
    if not folder_path:
        folder_path = "documents"
    
    if not os.path.exists(folder_path):
        print(f"Folder '{folder_path}' does not exist!")
        return engine
    
    doc_id = len(engine.documents) + 1
    loaded_count = 0
    
    print(f"\nLoading documents from: {folder_path}")
    print("-"*40)
    
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        try:
            document = FileDocumentLoader.load(file_path, doc_id)
            engine.add_document(document)
            print(f"Loaded: {filename}")
            doc_id += 1
            loaded_count += 1
        except ValueError as e:
            print(f"Skipped {filename}: {e}")
        except Exception as e:
            print(f"Error loading {filename}: {e}")
    
    if loaded_count > 0:
        engine.finalize_indexing()
        print(f"\nSuccessfully loaded {loaded_count} documents")
    else:
        print("\nNo documents were loaded")
    return engine

def search_documents(engine):
    if not engine.documents:
        print("No documents loaded! Please load documents first (Option 1).")
        return
    
    query = input("Enter search query: ").strip()
    
    if not query:
        print("Please enter a search query.")
        return
    
    print(f"\nSearching for: '{query}'")
    print("-"*50)
    
    results = engine.search(query)
    
    if results:
        print(f"Found {len(results)} result(s):\n")
        for i, (doc, score) in enumerate(results, 1):
            print(f"Result #{i}")
            print(f"File: {doc.source}")
            print(f"Score: {score:.4f}")
            print(f"Preview: {doc.text[:100]}...")
            print(f"Document ID: {doc.id}")
            print("-"*50)
    else:
        print("No matches found.")
    
    # Show option to view full document
    if results:
        view_full = input("\nView full document? Enter result number (or 'n' to skip): ").strip().lower()
        if view_full.isdigit():
            idx = int(view_full) - 1
            if 0 <= idx < len(results):
                doc, _ = results[idx]
                print(f"\nFull content of '{doc.source}':")
                print("="*70)
                print(doc.text)
                print("="*70)

def show_loaded_info(engine):
    if not engine.documents:
        print("No documents loaded.")
        return
    
    print(f"\nLoaded Documents: {len(engine.documents)}")
    print("-"*50)
    
    for doc_id, doc in engine.documents.items():
        print(f"ID: {doc_id}")
        print(f"  File: {doc.source}")
        print(f"  Size: {len(doc.text)} characters")
        print(f"  Words: {len(doc.text.split())}")
        print(f"  Has vector: {'Yes' if doc.vector else 'No'}")
        if doc.vector:
            print(f"  Vector size: {len(doc.vector.values)} dimensions")
        print()

def main():
    engine = SearchEngine()
    
    while True:
        choice = display_menu()
        if choice == '1':
            engine = load_folder(engine)
        elif choice == '2':
            search_documents(engine)
        elif choice == '3':
            show_loaded_info(engine)
        elif choice == '4':
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()