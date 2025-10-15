#!/usr/bin/env python3
"""
Test script to debug Data Dave's retrieval for specific questions
"""

from data_dave import DataDave
import json

def test_questions():
    """Test specific questions and debug retrieval"""
    
    # Initialize Data Dave
    print("🤖 Initializing Data Dave...")
    data_dave = DataDave()
    
    # Load knowledge base
    print("📚 Loading knowledge base...")
    data_dave.load_knowledge_base()
    
    # Set up conversation chain
    print("🔗 Setting up conversation chain...")
    data_dave.setup_conversation_chain(k=8, enable_debug=False)
    
    # Test questions
    test_questions = [
        "If I want to build on Looker, how can I work on upskilling myself to become a LookML developer?",
        "How can I implement automated reporting with LLMs?"
    ]
    
    for question in test_questions:
        print(f"\n{'='*80}")
        print(f"🔍 Testing Question: {question}")
        print('='*80)
        
        # Debug retrieval
        print("\n📋 Retrieved Documents:")
        debug_result = data_dave.debug_retrieval(question, k=8)
        
        for doc in debug_result["retrieved_docs"]:
            print(f"\nRank {doc['rank']}:")
            print(f"  Source: {doc['metadata'].get('source', 'Unknown')}")
            print(f"  Doc Type: {doc['metadata'].get('doc_type', 'Unknown')}")
            print(f"  Length: {doc['length']} characters")
            print(f"  Content Preview: {doc['content_preview']}")
        
        # Get actual answer
        print(f"\n💬 Data Dave's Answer:")
        answer = data_dave.chat(question)
        print(answer)
        
        print(f"\n{'='*80}")

if __name__ == "__main__":
    test_questions()
