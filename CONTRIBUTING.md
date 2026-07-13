# Contributing to ProductLens AI

Thank you for your interest in contributing to ProductLens AI! 
This project is an AI-powered strategic product research copilot designed for product managers and technology analysts.

Here are the guidelines for contributing to this project.

## How to Contribute

1. **Fork the Repository**: Create your own copy of the repository on GitHub.
2. **Clone the Fork**: Clone the project locally on your machine.
   ```bash
   git clone https://github.com/<your-username>/productlens-ai.git
   ```
3. **Set Up Environment**:
   - Install dependencies:
     ```bash
     pip install -r requirements.txt
     ```
   - Copy `.env.example` to `.env` and fill in your API credentials.
4. **Create a Branch**: Create a new feature branch for your changes:
   ```bash
   git checkout -b feat/your-feature-name
   ```
5. **Implement & Format**: Make your changes. Ensure code adheres to standards:
   - Use type hints for all parameters and return types.
   - Include docstrings on all functions and classes.
   - Run compilation checks to verify clean execution.
6. **Submit a Pull Request (PR)**: Push your branch to GitHub and open a Pull Request.

## Development Style Guidelines

- **Formatting**: Adhere to PEP 8 style standards.
- **Documentation**: All new features must be documented in the code and in the README if applicable.
- **Type Safety**: Use Pydantic schemas for data modeling to enforce runtime typing.
- **No Hardcoded Secrets**: Never commit secret API keys or credentials. Verify your changes do not write keys to git history.
