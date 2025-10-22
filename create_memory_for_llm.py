from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Load PDF documents from a directory
Data_Path = "data/"

def load_pdfs_from_directory(directory_path):
    loader = DirectoryLoader(directory_path, glob="**/*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    return documents

documents = load_pdfs_from_directory(Data_Path)
print(len(documents))

# Step 2: Create Chunks

# Step 3: Create Vector Embeddings

# Step 4: Store embeddings in a vector database
