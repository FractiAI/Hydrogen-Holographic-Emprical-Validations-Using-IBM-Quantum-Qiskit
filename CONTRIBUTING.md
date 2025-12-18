# Contributing to HHF Validation

Thank you for your interest in contributing to the Hydrogen Holographic Fractal (HHF) Validation project! This document provides guidelines and information for contributors.

## Code of Conduct

This project follows a code of conduct to ensure a welcoming environment for all contributors. By participating, you agree to:

- Be respectful and inclusive
- Focus on constructive feedback
- Accept responsibility for mistakes
- Show empathy towards other contributors
- Help create a positive community

## Development Setup

### Prerequisites

- Python 3.9+
- Git
- IBM Quantum account (for hardware testing)

### Installation

1. Fork and clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/hhf-validation.git
cd hhf-validation
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -e ".[dev,test]"
```

4. Set up pre-commit hooks:
```bash
pre-commit install
```

### Configuration

1. Copy the environment template:
```bash
cp env.example .env
```

2. Edit `.env` with your IBM Quantum API token:
```bash
# Get your token from https://quantum-computing.ibm.com/account
IBM_QUANTUM_API_TOKEN=your_token_here
```

## Development Workflow

### 1. Choose an Issue

- Check the [Issues](../../issues) page for open tasks
- Look for issues labeled `good first issue` or `help wanted`
- Comment on the issue to indicate you're working on it

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/issue-number-description
```

### 3. Make Changes

- Write clear, concise commit messages
- Follow the existing code style
- Add tests for new functionality
- Update documentation as needed

### 4. Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=hhf_validation

# Run specific tests
pytest tests/test_boundary_phase_experiment.py
```

### 5. Code Quality

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint code
flake8 src/ tests/

# Type checking
mypy src/
```

### 6. Commit Changes

```bash
git add .
git commit -m "feat: add your feature description

- What was changed
- Why it was changed
- Any breaking changes
"
```

### 7. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub with:
- Clear title and description
- Reference to the issue being solved
- Screenshots/demo for UI changes
- Test results

## Code Style Guidelines

### Python Style

- Follow PEP 8
- Use type hints for function parameters and return values
- Write docstrings for all public functions/classes
- Keep functions small and focused
- Use descriptive variable names

### Documentation

- Use Google-style docstrings
- Include examples in docstrings where helpful
- Keep README and docs up to date
- Comment complex algorithms

### Testing

- Write unit tests for all new functions
- Aim for >80% code coverage
- Test edge cases and error conditions
- Use descriptive test names

### Git Commit Messages

Follow conventional commit format:

```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Testing
- `chore`: Maintenance

## Project Structure

```
hhf-validation/
├── src/hhf_validation/          # Main package
│   ├── __init__.py
│   ├── boundary_phase_experiment.py
│   ├── analyze_results.py
│   └── scripts/                 # Command-line scripts
├── tests/                       # Test files
├── docs/                        # Documentation
├── examples/                    # Example notebooks/scripts
├── data/                        # Data files
├── results/                     # Generated results
├── pyproject.toml              # Project configuration
├── requirements.txt            # Dependencies
└── README.md                   # Project documentation
```

## Testing on Quantum Hardware

⚠️ **Important**: Hardware testing requires an IBM Quantum account and consumes compute resources.

### Guidelines for Hardware Testing

1. **Test locally first**: Use simulators for development
2. **Minimize shots**: Use small shot counts for testing (1024-4096)
3. **Document costs**: Note expected compute time and costs
4. **Share results**: Make hardware test results available to the community

### Running Hardware Tests

```bash
# Safe testing (small scale)
python -m hhf_validation.scripts.run_complete_experiment --time-steps 5 --shots 1024

# Full experiment (use with caution)
python -m hhf_validation.scripts.run_complete_experiment --backend ibm_kyoto
```

## Reporting Issues

When reporting bugs or requesting features:

1. **Check existing issues** first
2. **Use issue templates** when available
3. **Provide complete information**:
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (Python version, OS, etc.)
   - Error messages/logs
4. **Attach files** if relevant (logs, screenshots, etc.)

## Security Considerations

- Never commit API keys or credentials
- Use environment variables for sensitive configuration
- Report security vulnerabilities privately
- Follow secure coding practices

## Getting Help

- **Documentation**: Check the [docs/](docs/) directory
- **Issues**: Search existing [issues](../../issues)
- **Discussions**: Use [discussions](../../discussions) for questions
- **Code**: Read the source code and docstrings

## Recognition

Contributors will be recognized in:
- The project README
- Release notes
- Academic publications (where applicable)

Thank you for contributing to HHF Validation! 🚀



