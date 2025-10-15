#!/usr/bin/env python3
"""
Simple runner script for Data Dave
"""

import sys
import os
from data_dave import DataDave

def main():
    """Main function to run Data Dave"""
    try:
        print("🤖 Initializing Data Dave...")
        print("=" * 50)
        
        # Initialize Data Dave
        data_dave = DataDave()
        
        # Load knowledge base
        print("📚 Loading knowledge base...")
        chunks, doc_types = data_dave.load_knowledge_base()
        
        # Set up conversation chain
        print("🔗 Setting up conversation chain...")
        data_dave.setup_conversation_chain(k=5, enable_debug=False)
        
        # Print information
        print(f"\n✅ {data_dave.get_vector_store_info()}")
        print(f"📁 Document types loaded: {', '.join(doc_types)}")
        print(f"📄 Total chunks processed: {len(chunks)}")
        
        # Launch interface
        print("\n🚀 Launching Data Dave interface...")
        print("💡 Tip: Use the example questions to get started!")
        print("=" * 50)
        
        data_dave.launch_gradio_interface()
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Please ensure:")
        print("1. The knowledge-base directory exists")
        print("2. The knowledge-base contains .md files")
        print("3. Your .env file is properly configured")
        
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("\n🔧 Please check your .env file and ensure:")
        print("1. OPENAI_API_KEY is set correctly")
        print("2. All configuration values are valid")
        
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        print("\n🔧 Please check:")
        print("1. All dependencies are installed (pip install -r requirements.txt)")
        print("2. Your OpenAI API key is valid")
        print("3. You have sufficient API credits")
        
    finally:
        print("\n👋 Thanks for using Data Dave!")

if __name__ == "__main__":
    main()
