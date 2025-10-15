# Data Dave - Expert Knowledge Worker for Data Analysis and Data Science

![Data Dave Logo](https://img.shields.io/badge/Data%20Dave-Expert%20Knowledge%20Worker-blue?style=for-the-badge&logo=python)

Data Dave is an advanced RAG (Retrieval Augmented Generation) powered assistant specializing in data analysis, data science, LLM engineering, and automated reporting for business applications. Built with LangChain, OpenAI, and ChromaDB, Data Dave provides expert-level guidance on data science methodologies, statistical analysis, and automated reporting systems.

## 🚀 Features

- **Expert Knowledge Base**: Comprehensive knowledge covering data analysis, data science, LLM engineering, and automated reporting
- **RAG Implementation**: Advanced retrieval augmented generation for accurate, context-aware responses
- **Interactive Chat Interface**: User-friendly Gradio interface for seamless interaction
- **Vector Database**: Efficient document storage and retrieval using ChromaDB
- **Customizable Configuration**: Flexible configuration options for different use cases
- **Visualization Tools**: Built-in vector store visualization and analysis tools
- **Cost-Effective**: Uses GPT-4o-mini for optimal cost-performance balance
- **Enhanced Responses**: Provides comprehensive expert guidance even when specific information isn't in the knowledge base
- **Language Consistency**: Ensures all responses are in English
- **PDF Support**: Loads and processes PDF documents from your knowledge base

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Knowledge Base](#knowledge-base)
- [Usage](#usage)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [License](#license)

## 🛠 Installation

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Git (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/data-dave.git
cd data-dave
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Environment Setup

```bash
# Copy the example environment file
cp env_example.txt .env

# Edit .env file with your OpenAI API key
# OPENAI_API_KEY=your_actual_api_key_here
```

## 🚀 Quick Start

### Basic Usage

```python
from data_dave import DataDave

# Initialize Data Dave
data_dave = DataDave()

# Load knowledge base
data_dave.load_knowledge_base()

# Set up conversation chain
data_dave.setup_conversation_chain()

# Launch interactive interface
data_dave.launch_gradio_interface()
```

### Command Line Usage

```bash
python data_dave.py
```

This will:
1. Initialize Data Dave with default settings
2. Load the knowledge base from the `knowledge-base/` directory
3. Create vector embeddings
4. Launch the Gradio chat interface

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0.7
VECTOR_DB_NAME=data_dave_vector_db
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
RETRIEVAL_K=5
LOG_LEVEL=INFO
```

### Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | Required | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model to use |
| `OPENAI_TEMPERATURE` | `0.7` | Model temperature (0-2) |
| `VECTOR_DB_NAME` | `data_dave_vector_db` | Vector database name |
| `CHUNK_SIZE` | `1000` | Document chunk size |
| `CHUNK_OVERLAP` | `200` | Chunk overlap size |
| `RETRIEVAL_K` | `5` | Number of chunks to retrieve |
| `LOG_LEVEL` | `INFO` | Logging level |

## 📚 Knowledge Base

Data Dave's knowledge base is organized into specialized categories:

### Directory Structure

```
knowledge-base/
├── data-analysis/          # Data analysis methodologies and techniques
├── data-science/           # Data science best practices and algorithms
├── llm-engineering/        # LLM engineering and RAG implementation
├── business-intelligence/  # BI tools and dashboard design
├── automated-reporting/    # Automated report generation systems
├── statistics/             # Statistical methods and tests
├── visualization/          # Data visualization techniques
└── ml-pipelines/          # Machine learning pipeline design
```

### Adding Your Own Knowledge

1. Create markdown files in the appropriate category folders
2. Use clear, descriptive filenames
3. Include comprehensive content with examples
4. Restart Data Dave to load new documents

### Supported Document Types

- **Markdown (.md)**: Primary format for knowledge base
- **Text (.txt)**: Plain text documents
- **PDF**: PDF documents (requires additional setup)
- **Word (.docx)**: Word documents (requires additional setup)

## 💻 Usage

### Interactive Chat Interface

The Gradio interface provides an intuitive chat experience:

1. **Launch**: Run `python data_dave.py` or use the `launch_gradio_interface()` method
2. **Ask Questions**: Type your questions in natural language
3. **Get Expert Answers**: Receive detailed, context-aware responses
4. **Explore Examples**: Use the provided example questions

### Example Questions

- "What are the best practices for data preprocessing?"
- "How can I implement automated reporting with LLMs?"
- "What statistical methods should I use for business analysis?"
- "How do I create effective data visualizations?"
- "What are the key components of an ML pipeline?"

### Programmatic Usage

```python
from data_dave import DataDave

# Initialize and configure
data_dave = DataDave(model="gpt-4o-mini")
data_dave.load_knowledge_base("path/to/knowledge-base")
data_dave.setup_conversation_chain(k=5)

# Ask questions programmatically
answer = data_dave.chat("What is the best approach for feature engineering?")
print(answer)

# Visualize the vector store
fig = data_dave.visualize_vector_store("vector_visualization.html")
```

## 📖 API Reference

### DataDave Class

#### `__init__(model="gpt-4o-mini", db_name="data_dave_vector_db")`
Initialize Data Dave with specified model and database name.

#### `load_knowledge_base(knowledge_base_path="knowledge-base")`
Load documents from the knowledge base and create vector embeddings.

#### `setup_conversation_chain(k=5, enable_debug=False)`
Set up the conversation chain for RAG with specified number of retrieval chunks.

#### `chat(question, history=None)`
Process a question and return an answer using RAG.

#### `visualize_vector_store(output_file=None)`
Create a 2D visualization of the vector store using t-SNE.

#### `get_vector_store_info()`
Get information about the vector store (count, dimensions).

#### `launch_gradio_interface(share=False, inbrowser=True)`
Launch the Gradio chat interface.

## 🔧 Advanced Usage

### Custom Embeddings

```python
from langchain.embeddings import HuggingFaceEmbeddings

# Use HuggingFace embeddings instead of OpenAI
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
data_dave = DataDave()
data_dave.embeddings = embeddings
```

### Custom Retrieval Parameters

```python
# Use more chunks for better context
data_dave.setup_conversation_chain(k=10)

# Enable debug mode to see retrieval process
data_dave.setup_conversation_chain(enable_debug=True)
```

### Batch Processing

```python
# Process multiple questions
questions = [
    "What is EDA?",
    "How do I handle missing data?",
    "What are the best visualization tools?"
]

for question in questions:
    answer = data_dave.chat(question)
    print(f"Q: {question}")
    print(f"A: {answer}\n")
```

## 🧪 Testing

### Run Tests

```bash
# Install test dependencies
pip install pytest

# Run tests
pytest tests/
```

### Test Coverage

```bash
# Install coverage
pip install coverage

# Run with coverage
coverage run -m pytest
coverage report
```

## 🚀 Deployment

### Local Deployment

```bash
# Run with custom port
python data_dave.py --port 7860

# Run with sharing enabled
python data_dave.py --share
```

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 7860

CMD ["python", "data_dave.py"]
```

### Cloud Deployment

- **Heroku**: Use the included `Procfile`
- **AWS**: Deploy using AWS Lambda or EC2
- **Google Cloud**: Use Cloud Run or App Engine
- **Azure**: Deploy using Azure Functions or Container Instances

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit your changes**: `git commit -m 'Add amazing feature'`
4. **Push to the branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass before submitting

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run linting
black data_dave.py
flake8 data_dave.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain**: For the comprehensive LLM framework
- **OpenAI**: For the powerful language models and embeddings
- **ChromaDB**: For the efficient vector database
- **Gradio**: For the intuitive web interface
- **LLM Engineering Course**: For the foundational RAG implementation

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/data-dave/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/data-dave/discussions)
- **Email**: david.schroeder@example.com

## 🔮 Roadmap

- [ ] Support for more document formats (PDF, DOCX)
- [ ] Multi-language support
- [ ] Advanced visualization tools
- [ ] Integration with popular BI tools
- [ ] Custom model fine-tuning
- [ ] API endpoint for external integrations
- [ ] Mobile app interface
- [ ] Advanced analytics and insights

---

**Data Dave** - Your expert companion for data analysis and data science! 🚀📊
