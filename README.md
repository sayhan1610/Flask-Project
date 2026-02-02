# Flask Table Generator

A simple Flask web application that demonstrates dynamic table generation using Python.



## Project Structure

```
flask-project/
├── app.py                 # Main Flask application
├── table_generator.py     # Table generation function
├── custompython.py        # Additional utilities (not currently used)
├── templates/
│   └── index.html         # HTML template (not currently used)
└── __pycache__/           # Python cache files
```

## Installation

1. Ensure you have Python 3.x installed on your system.

2. Install the required dependencies:
   ```bash
   pip install flask
   ```

3. Clone or download this project to your local machine.

## Usage

1. Navigate to the project directory:
   ```bash
   cd "path/to/flask-project"
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your web browser and go to `http://localhost:5000` to view the application.

The application will display a webpage with a dynamically generated table showing sample data.

## Customization

To modify the table data, edit the `headers` and `rows` variables in the `index()` function within `app.py`:

```python
headers = ['Name', 'Hobby', 'Age']
rows = [
    ['John', 'Reading', '25'],
    ['Jack', 'Swimming', '30'],
    # Add more rows as needed
]
```
---
> ***Generated mostly using AI as it's extra***