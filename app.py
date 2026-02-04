# Created by sayhan1610
# on 1/14/2026

# Modified by sayhan1610
# on 1/14/2026
from custompython import add2numbers
from flask import Flask, render_template, request, render_template_string
from table_generator import generate_table

app = Flask(__name__) 

# Home route
@app.route("/")
# Load index page
def index():
    head = """<!doctype html>
<html>
    <head>
        <title>Home Page</title>
    </head>"""
    body = """
    
    <body>
        <h1>Hello World</h1>
        <h2>Welcome to the Home Page</h2>
        <p>This is a <strong>simple Flask</strong> application.</p>

        {{ table | safe }}
    </body>


    """
    footer = """    
</html> """
    # Example data
    headers = ['Name', 'Hobby', 'Age']
    rows = [
        ['John', 'Reading', '25'],
        ['Jack', 'Swimming', '30'],
        ['James', 'Gaming', '22'],
        ['Jill', 'Cooking', '28'],
        ['Jerry', 'Hiking', '35'],
        ['Jason', 'Painting', '27']
    ]
    table = generate_table(headers, rows)
    return render_template_string(head + body + footer, table=table)


# if we are main app
# run the app in debug mode
if __name__ == '__main__':
    app.run(debug=True) 
