# Contributing to Data Dave

Thank you for your interest in contributing to Data Dave! This document provides guidelines for contributing to the project.

## How to Contribute

### 1. Fork the Repository
- Fork the repository on GitHub
- Clone your fork locally
- Set up the development environment

### 2. Development Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/data-dave.git
cd data-dave

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp env_example.txt .env
# Edit .env with your OpenAI API key
```

### 3. Making Changes
- Create a new branch for your feature: `git checkout -b feature/amazing-feature`
- Make your changes
- Test your changes thoroughly
- Update documentation if needed

### 4. Testing
```bash
# Run the test script
python test_questions.py

# Run the main application
python run_data_dave.py
```

### 5. Submitting Changes
- Commit your changes: `git commit -m 'Add amazing feature'`
- Push to your fork: `git push origin feature/amazing-feature`
- Create a Pull Request on GitHub

## Code Style Guidelines

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Include type hints where appropriate

## Areas for Contribution

### High Priority
- [ ] Add support for more document formats (DOCX, TXT, etc.)
- [ ] Implement advanced retrieval strategies
- [ ] Add more visualization options
- [ ] Improve error handling and logging

### Medium Priority
- [ ] Add unit tests
- [ ] Implement caching mechanisms
- [ ] Add configuration validation
- [ ] Create Docker support

### Low Priority
- [ ] Add multi-language support
- [ ] Implement user authentication
- [ ] Add API endpoints
- [ ] Create mobile app interface

## Knowledge Base Contributions

We welcome contributions to the knowledge base! You can add:
- New markdown documents in appropriate categories
- Updated best practices and methodologies
- Case studies and examples
- Tutorial content

## Reporting Issues

When reporting issues, please include:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages or logs

## Feature Requests

For feature requests, please:
- Describe the feature clearly
- Explain the use case
- Consider implementation complexity
- Check if similar features exist

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the golden rule

## Questions?

Feel free to open an issue for questions or reach out to the maintainers.

Thank you for contributing to Data Dave! 🚀
