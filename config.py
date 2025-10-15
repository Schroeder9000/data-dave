"""
Configuration settings for Data Dave
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for Data Dave"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4o-mini')
    OPENAI_TEMPERATURE = float(os.getenv('OPENAI_TEMPERATURE', '0.7'))
    
    # Vector Database Configuration
    VECTOR_DB_NAME = os.getenv('VECTOR_DB_NAME', 'data_dave_vector_db')
    CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', '1000'))
    CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', '200'))
    
    # Retrieval Configuration
    RETRIEVAL_K = int(os.getenv('RETRIEVAL_K', '5'))
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Knowledge Base Configuration
    KNOWLEDGE_BASE_PATH = os.getenv('KNOWLEDGE_BASE_PATH', 'knowledge-base')
    
    # Gradio Configuration
    GRADIO_SHARE = os.getenv('GRADIO_SHARE', 'False').lower() == 'true'
    GRADIO_INBROWSER = os.getenv('GRADIO_INBROWSER', 'True').lower() == 'true'
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required")
        
        if cls.OPENAI_TEMPERATURE < 0 or cls.OPENAI_TEMPERATURE > 2:
            raise ValueError("OPENAI_TEMPERATURE must be between 0 and 2")
        
        if cls.CHUNK_SIZE <= 0:
            raise ValueError("CHUNK_SIZE must be positive")
        
        if cls.CHUNK_OVERLAP < 0:
            raise ValueError("CHUNK_OVERLAP must be non-negative")
        
        if cls.RETRIEVAL_K <= 0:
            raise ValueError("RETRIEVAL_K must be positive")
    
    @classmethod
    def get_embedding_model(cls):
        """Get embedding model configuration"""
        return {
            'model_name': 'text-embedding-ada-002',  # OpenAI embedding model
            'fallback_model': 'sentence-transformers/all-MiniLM-L6-v2'  # HuggingFace fallback
        }
    
    @classmethod
    def get_document_types(cls):
        """Get supported document types"""
        return [
            'data-analysis',
            'data-science', 
            'llm-engineering',
            'business-intelligence',
            'automated-reporting',
            'statistics',
            'visualization',
            'ml-pipelines'
        ]
