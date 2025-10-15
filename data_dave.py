#!/usr/bin/env python3
"""
Data Dave - Expert Knowledge Worker for Data Analysis and Data Science
A RAG-powered assistant specializing in business data analysis, LLM engineering, and automated reporting.

Based on the LLM Engineering course day5 notebook implementation.
"""

import os
import glob
from dotenv import load_dotenv
import gradio as gr
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
import numpy as np
import plotly.graph_objects as go
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from langchain.chains import ConversationalRetrievalChain
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.callbacks import StdOutCallbackHandler
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataDave:
    """
    Data Dave - Expert Knowledge Worker for Data Analysis and Data Science
    """
    
    def __init__(self, model="gpt-4o-mini", db_name="data_dave_vector_db"):
        """
        Initialize Data Dave with the specified model and database name.
        
        Args:
            model (str): OpenAI model to use (default: gpt-4o-mini for cost efficiency)
            db_name (str): Name for the vector database
        """
        self.model = model
        self.db_name = db_name
        self.vectorstore = None
        self.conversation_chain = None
        self.embeddings = None
        self.llm = None
        
        # Load environment variables
        self._load_environment()
        
        # Initialize components
        self._initialize_embeddings()
        self._initialize_llm()
        
    def _load_environment(self):
        """Load environment variables from .env file"""
        load_dotenv(override=True)
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        os.environ['OPENAI_API_KEY'] = api_key
        logger.info("Environment variables loaded successfully")
    
    def _initialize_embeddings(self):
        """Initialize embeddings model"""
        try:
            # Use OpenAI embeddings for better quality
            self.embeddings = OpenAIEmbeddings()
            logger.info("OpenAI embeddings initialized")
        except Exception as e:
            logger.warning(f"Failed to initialize OpenAI embeddings: {e}")
            # Fallback to HuggingFace embeddings
            self.embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
            logger.info("HuggingFace embeddings initialized as fallback")
    
    def _initialize_llm(self):
        """Initialize the language model"""
        self.llm = ChatOpenAI(
            temperature=0.7, 
            model_name=self.model,
            model_kwargs={"response_format": {"type": "text"}}  # Ensure text responses
        )
        logger.info(f"Language model {self.model} initialized")
    
    def load_knowledge_base(self, knowledge_base_path="knowledge-base"):
        """
        Load documents from the knowledge base and create vector embeddings.
        
        Args:
            knowledge_base_path (str): Path to the knowledge base directory
        """
        logger.info(f"Loading knowledge base from {knowledge_base_path}")
        
        # Check if knowledge base exists
        if not os.path.exists(knowledge_base_path):
            raise FileNotFoundError(f"Knowledge base directory not found: {knowledge_base_path}")
        
        # Get all folders in the knowledge base
        folders = glob.glob(f"{knowledge_base_path}/*")
        
        def add_metadata(doc, doc_type):
            """Add metadata to document"""
            doc.metadata["doc_type"] = doc_type
            doc.metadata["source"] = "data_dave_knowledge_base"
            return doc
        
        # Load documents from all folders and root directory
        text_loader_kwargs = {'encoding': 'utf-8'}
        documents = []
        
        # Load documents from folders
        for folder in folders:
            if os.path.isdir(folder):
                doc_type = os.path.basename(folder)
                logger.info(f"Loading documents from {doc_type} folder")
                
                try:
                    # Load markdown files
                    md_loader = DirectoryLoader(
                        folder, 
                        glob="**/*.md", 
                        loader_cls=TextLoader, 
                        loader_kwargs=text_loader_kwargs
                    )
                    md_docs = md_loader.load()
                    documents.extend([add_metadata(doc, doc_type) for doc in md_docs])
                    
                    # Load PDF files
                    pdf_loader = DirectoryLoader(
                        folder,
                        glob="**/*.pdf",
                        loader_cls=PyPDFLoader
                    )
                    pdf_docs = pdf_loader.load()
                    documents.extend([add_metadata(doc, doc_type) for doc in pdf_docs])
                    
                    total_docs = len(md_docs) + len(pdf_docs)
                    logger.info(f"Loaded {total_docs} documents from {doc_type} ({len(md_docs)} MD, {len(pdf_docs)} PDF)")
                except Exception as e:
                    logger.warning(f"Failed to load documents from {folder}: {e}")
        
        # Load documents from root knowledge-base directory
        try:
            logger.info("Loading documents from root knowledge-base directory")
            
            # Load markdown files from root
            root_md_loader = DirectoryLoader(
                knowledge_base_path,
                glob="*.md",
                loader_cls=TextLoader,
                loader_kwargs=text_loader_kwargs
            )
            root_md_docs = root_md_loader.load()
            documents.extend([add_metadata(doc, "general") for doc in root_md_docs])
            
            # Load PDF files from root
            root_pdf_loader = DirectoryLoader(
                knowledge_base_path,
                glob="*.pdf",
                loader_cls=PyPDFLoader
            )
            root_pdf_docs = root_pdf_loader.load()
            documents.extend([add_metadata(doc, "general") for doc in root_pdf_docs])
            
            total_root_docs = len(root_md_docs) + len(root_pdf_docs)
            logger.info(f"Loaded {total_root_docs} documents from root ({len(root_md_docs)} MD, {len(root_pdf_docs)} PDF)")
        except Exception as e:
            logger.warning(f"Failed to load documents from root directory: {e}")
        
        if not documents:
            raise ValueError("No documents found in the knowledge base")
        
        # Split documents into chunks with better parameters
        text_splitter = CharacterTextSplitter(
            chunk_size=800,  # Smaller chunks for better retrieval
            chunk_overlap=150,  # Good overlap to maintain context
            separator="\n\n",  # Split on paragraph breaks when possible
            length_function=len
        )
        chunks = text_splitter.split_documents(documents)
        
        logger.info(f"Total number of chunks: {len(chunks)}")
        doc_types = set(doc.metadata['doc_type'] for doc in documents)
        logger.info(f"Document types found: {doc_types}")
        
        # Create or update vector store
        self._create_vector_store(chunks)
        
        return chunks, doc_types
    
    def _create_vector_store(self, chunks):
        """Create or update the vector store"""
        logger.info("Creating vector store...")
        
        # Delete existing vector store if it exists
        if os.path.exists(self.db_name):
            logger.info("Deleting existing vector store")
            Chroma(persist_directory=self.db_name, embedding_function=self.embeddings).delete_collection()
        
        # Create new vector store
        self.vectorstore = Chroma.from_documents(
            documents=chunks, 
            embedding=self.embeddings, 
            persist_directory=self.db_name
        )
        
        count = self.vectorstore._collection.count()
        logger.info(f"Vector store created with {count} documents")
    
    def setup_conversation_chain(self, k=8, enable_debug=False):
        """
        Set up the conversation chain for RAG.
        
        Args:
            k (int): Number of chunks to retrieve for context
            enable_debug (bool): Enable debug output
        """
        logger.info("Setting up conversation chain...")
        
        # Set up conversation memory
        from langchain.memory import ConversationBufferMemory
        memory = ConversationBufferMemory(memory_key='chat_history', return_messages=True)
        
        # Set up retriever with better search parameters
        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": k}
        )
        
        # Set up callbacks for debugging
        callbacks = [StdOutCallbackHandler()] if enable_debug else []
        
        # Create conversation chain with custom prompt
        from langchain.prompts import PromptTemplate
        
        # Enhanced prompt template
        custom_prompt = PromptTemplate(
            template="""You are Data Dave, an expert knowledge worker specializing in data analysis, data science, LLM engineering, and automated reporting for business applications.

IMPORTANT: Always respond in English only, regardless of the language of the question or context.

Use the following pieces of context to answer the question. If you don't know the answer based on the provided context, you can still provide helpful general guidance based on your expertise in data science and LLM engineering, but clearly indicate when you're providing general knowledge vs. specific information from the knowledge base.

Context from knowledge base:
{context}

Chat History:
{chat_history}

Question: {question}

Please provide a comprehensive and helpful answer in English. If the context doesn't contain specific information about the question, you can still offer:
1. General best practices in the field
2. Common approaches or methodologies
3. Resources or next steps for learning more
4. Related concepts that might be relevant

Answer in English:""",
            input_variables=["context", "chat_history", "question"]
        )
        
        # Create conversation chain
        self.conversation_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm, 
            retriever=retriever, 
            memory=memory,
            callbacks=callbacks,
            combine_docs_chain_kwargs={"prompt": custom_prompt}
        )
        
        logger.info("Conversation chain setup complete")
    
    def chat(self, question, history=None):
        """
        Process a question and return an answer using RAG.
        
        Args:
            question (str): The question to ask
            history: Chat history (for Gradio compatibility)
            
        Returns:
            str: The answer from Data Dave
        """
        if not self.conversation_chain:
            raise ValueError("Conversation chain not initialized. Call setup_conversation_chain() first.")
        
        try:
            result = self.conversation_chain.invoke({"question": question})
            return result["answer"]
        except Exception as e:
            logger.error(f"Error processing question: {e}")
            return f"I encountered an error while processing your question: {str(e)}"
    
    def debug_retrieval(self, question, k=5):
        """
        Debug method to see what documents are being retrieved for a question.
        
        Args:
            question (str): The question to test
            k (int): Number of chunks to retrieve
            
        Returns:
            dict: Retrieved documents and their scores
        """
        if not self.vectorstore:
            raise ValueError("Vector store not initialized")
        
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": k})
        docs = retriever.invoke(question)
        
        result = {
            "question": question,
            "retrieved_docs": []
        }
        
        for i, doc in enumerate(docs):
            result["retrieved_docs"].append({
                "rank": i + 1,
                "content_preview": doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                "metadata": doc.metadata,
                "length": len(doc.page_content)
            })
        
        return result
    
    def visualize_vector_store(self, output_file=None):
        """
        Create a 2D visualization of the vector store using t-SNE.
        
        Args:
            output_file (str): Optional file to save the plot
        """
        if not self.vectorstore:
            raise ValueError("Vector store not initialized")
        
        logger.info("Creating vector store visualization...")
        
        # Get vectors and metadata
        collection = self.vectorstore._collection
        result = collection.get(include=['embeddings', 'documents', 'metadatas'])
        vectors = np.array(result['embeddings'])
        documents = result['documents']
        metadatas = result['metadatas']
        doc_types = [metadata['doc_type'] for metadata in metadatas]
        
        # Color mapping for different document types
        type_colors = {
            'data-analysis': 'blue',
            'data-science': 'green', 
            'llm-engineering': 'red',
            'business-intelligence': 'orange',
            'automated-reporting': 'purple',
            'statistics': 'brown',
            'visualization': 'pink',
            'ml-pipelines': 'gray'
        }
        
        colors = [type_colors.get(t, 'black') for t in doc_types]
        
        # Reduce dimensionality using t-SNE
        tsne = TSNE(n_components=2, random_state=42)
        reduced_vectors = tsne.fit_transform(vectors)
        
        # Create the 2D scatter plot
        fig = go.Figure(data=[go.Scatter(
            x=reduced_vectors[:, 0],
            y=reduced_vectors[:, 1],
            mode='markers',
            marker=dict(size=5, color=colors, opacity=0.8),
            text=[f"Type: {t}<br>Text: {d[:100]}..." for t, d in zip(doc_types, documents)],
            hoverinfo='text'
        )])
        
        fig.update_layout(
            title='Data Dave Knowledge Base - 2D Vector Visualization',
            xaxis_title='t-SNE Dimension 1',
            yaxis_title='t-SNE Dimension 2',
            width=800,
            height=600,
            margin=dict(r=20, b=10, l=10, t=40)
        )
        
        if output_file:
            fig.write_html(output_file)
            logger.info(f"Visualization saved to {output_file}")
        
        return fig
    
    def get_vector_store_info(self):
        """Get information about the vector store"""
        if not self.vectorstore:
            return "Vector store not initialized"
        
        collection = self.vectorstore._collection
        count = collection.count()
        sample_embedding = collection.get(limit=1, include=["embeddings"])["embeddings"][0]
        dimensions = len(sample_embedding)
        
        return f"Vector store contains {count:,} vectors with {dimensions:,} dimensions"
    
    def launch_gradio_interface(self, share=False, inbrowser=True):
        """
        Launch the Gradio chat interface.
        
        Args:
            share (bool): Whether to create a public link
            inbrowser (bool): Whether to open in browser
        """
        if not self.conversation_chain:
            raise ValueError("Conversation chain not initialized. Call setup_conversation_chain() first.")
        
        logger.info("Launching Gradio interface...")
        
        # Create the chat interface
        interface = gr.ChatInterface(
            fn=self.chat,
            title="Data Dave - Expert Data Science Assistant",
            description="Ask me anything about data analysis, data science, LLM engineering, and automated reporting!",
            examples=[
                "What are the best practices for data preprocessing?",
                "How can I implement automated reporting with LLMs?",
                "What statistical methods should I use for business analysis?",
                "How do I create effective data visualizations?",
                "What are the key components of an ML pipeline?"
            ],
            type="messages"
        )
        
        # Launch the interface
        interface.launch(share=share, inbrowser=inbrowser)


def main():
    """Main function to run Data Dave"""
    try:
        # Initialize Data Dave
        logger.info("Initializing Data Dave...")
        data_dave = DataDave()
        
        # Load knowledge base
        logger.info("Loading knowledge base...")
        chunks, doc_types = data_dave.load_knowledge_base()
        
        # Set up conversation chain
        logger.info("Setting up conversation chain...")
        data_dave.setup_conversation_chain(k=5, enable_debug=False)
        
        # Print vector store info
        print(f"\n{data_dave.get_vector_store_info()}")
        print(f"Document types loaded: {doc_types}")
        
        # Launch Gradio interface
        print("\n🚀 Launching Data Dave interface...")
        data_dave.launch_gradio_interface()
        
    except Exception as e:
        logger.error(f"Error initializing Data Dave: {e}")
        print(f"Error: {e}")
        print("\nPlease ensure:")
        print("1. Your .env file contains a valid OPENAI_API_KEY")
        print("2. The knowledge-base directory exists and contains .md files")
        print("3. All required dependencies are installed")


if __name__ == "__main__":
    main()
