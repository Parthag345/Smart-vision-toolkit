# Contributing to Smart Vision Toolkit

Thanks for considering a contribution! This project is set up to be
beginner-friendly for anyone learning OpenCV, Flask, or open-source workflow.

## Getting Started

1. Fork the repo and clone your fork
2. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the model downloader and start the app:
   ```bash
   cd app
   python download_models.py
   python main.py
   ```
4. Make your changes on a new branch:
   ```bash
   git checkout -b feature/my-improvement
   ```

## Before Submitting a PR

- Run the test suite: `pytest tests/ -v`
- Lint your code: `flake8 app --max-line-length=110`
- Keep functions in `vision.py` pure (image in → image + metadata out) so
  they stay easy to test
- Add or update tests for any new vision function
- Update the README if you add a new mode or change setup steps

## Ideas for Contributions

Check the **Roadmap** section in `README.md` for open ideas, or open an
issue to propose your own.

## Code Style

- Follow PEP8 (enforced via flake8 in CI)
- Keep route handlers in `main.py` thin — business logic belongs in `vision.py`
- Prefer clear variable names over comments where possible

## Reporting Bugs

Open an issue with:
- Steps to reproduce
- Expected vs actual behavior
- Sample image (if relevant and shareable) or error traceback

Happy hacking! 🚀
