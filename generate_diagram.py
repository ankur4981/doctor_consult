from graphviz import Digraph

# Create a new directed graph
dot = Digraph(comment='Data Flow Diagram')
dot.attr(rankdir='TD', splines='ortho')

# Define nodes
dot.node('A', 'User (Patient/Doctor)', shape='ellipse')
dot.node('B', 'Browser', shape='box')
dot.node('C', 'Flask Application (app.py)', shape='box')
dot.node('D', 'Database Manager (database.py)', shape='box')
dot.node('E', 'SQLite3 Database (medicare.db)', shape='cylinder')
dot.node('F', 'HTML Templates (Jinja2)', shape='note')

# Define edges
dot.edge('A', 'B', label='Interacts with')
dot.edge('B', 'C', label='HTTP Request (GET/POST)')
dot.edge('C', 'D', label='Calls DB functions')
dot.edge('D', 'E', label='Executes SQL queries')
dot.edge('E', 'D', label='Returns data')
dot.edge('D', 'C', label='Returns data')
dot.edge('C', 'F', label='Renders template with data')
dot.edge('F', 'B', label='Rendered HTML')
dot.edge('B', 'A', label='Displays page')

# Save the diagram
dot.render('static/data_flow', format='png', cleanup=True)

print("Data flow diagram image created successfully as static/data_flow.png")