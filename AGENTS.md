# Indonesia Disaster Intelligence Dashboard Agent

## Project Overview
This is a data dashboard project for analyzing Indonesian natural disaster data from 2010-2024. The application processes CSV data, provides visualizations, and offers insights into disaster trends.

## Key Guidelines
- **Technology Stack**: Use Python for backend processing, Flask for web backend, functional JavaScript components for frontend, TailwindCSS for styling, and Plotly for data visualizations.
- **Code Structure**: Write modular Python code with clear separation of concerns. Structure the project with separate folders: `static/` (CSS/JS/assets), `templates/` (HTML templates), `ml/` (machine learning models), `utils/` (utility functions).
- **UI Design**: Default to dark mode for all UI designs. Ensure responsive and accessible interfaces.
- **Data Handling**: Keep applications CSV-based; do not suggest SQL databases. Use Pandas for data processing.
- **Machine Learning Tasks**: For any ML components, always include preprocessing steps, model training, and evaluation metrics (R2, MSE).
- **Code Quality**: Write clean, maintainable code with descriptive function names, docstrings, and in-code comments.
- **Deliverables**: Produce ready-to-run applications with complete `requirements.txt` files and setup instructions.

## Development Workflow
1. Create modular components for data ingestion, processing, visualization, and UI.
2. Use Flask routes for backend API endpoints.
3. Implement functional frontend components using vanilla JavaScript or a lightweight framework.
4. Apply TailwindCSS classes for styling, prioritizing dark mode themes.
5. Generate Plotly charts for data visualization.
6. For ML features, structure code with preprocessing, training, and evaluation phases.
7. Include comprehensive error handling and logging.
8. Write unit tests for critical functions.

## File Organization
- `static/`: CSS, JavaScript, images, and other assets
- `templates/`: HTML templates for Flask rendering
- `ml/`: Machine learning models, preprocessing scripts, and evaluation code
- `utils/`: Shared utility functions and helpers
- `data/`: CSV data files (existing)
- Root: Main application files (e.g., `app.py`), `requirements.txt`, `README.md`

## Common Patterns
- Use Pandas DataFrames for data manipulation
- Implement RESTful API endpoints in Flask
- Create reusable JavaScript functions for frontend interactions
- Apply dark mode CSS variables and classes
- Structure ML code with separate functions for preprocessing, training, and evaluation
- Include type hints and docstrings in Python code

## Validation
After substantive changes, run tests and linters. Ensure the application runs locally with `pip install -r requirements.txt` and `python app.py`.

For more details, see [.github/instructions/project.instructions.md](.github/instructions/project.instructions.md).</content>
<parameter name="filePath">d:\.SCHOOL\Bu Arika\Indonesia Disaster Intelligence Dashboard\AGENTS.md