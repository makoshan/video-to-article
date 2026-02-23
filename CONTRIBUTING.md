# Contributing to Video to Article

First off, thank you for considering contributing to Video to Article! 🎉

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues. When creating a bug report, include:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce**
- **Provide specific examples** (video URLs, commands run)
- **Describe the behavior you observed**
- **Explain which behavior you expected**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. Include:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the suggested enhancement**
- **Provide specific examples**
- **Explain why this enhancement would be useful**

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`python -m pytest tests/`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/video-to-article.git
cd video-to-article

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest black flake8
```

## Code Style

- Follow PEP 8
- Use type hints where appropriate
- Add docstrings to functions
- Keep functions focused and small

## Adding New Chart Types

To add a new chart type:

1. Add detection keywords in `detect_diagrams_needed()`
2. Create generator function `generate_YOUR_CHART()`
3. Add to `generate_all()` mapping
4. Update documentation in SKILL.md
5. Add example to examples/

Example:

```python
def detect_diagrams_needed(self):
    # ... existing code ...
    
    if 'your-keyword' in article_lower:
        needs.append('your-chart-type')
    
    return needs

def generate_your_chart(self):
    """Generate your custom chart"""
    fig, ax = plt.subplots(figsize=(10, 6))
    # ... chart code ...
    output = self.output_dir / 'your-chart.png'
    plt.savefig(output, dpi=150, bbox_inches='tight')
    plt.close()
    return output

def generate_all(self):
    # ... in generate_all ...
    if 'your-chart-type' in needs:
        generated.append(self.generate_your_chart())
```

## Testing

Run tests before submitting:

```bash
python -m pytest tests/ -v
```

## Documentation

- Update README.md if adding features
- Update SKILL.md for detailed usage
- Add examples to examples/
- Update CHANGELOG.md

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
