from flask import Flask, request, render_template
import os
import ast

app = Flask(__name__)

# Ensure uploads folder exists
os.makedirs('uploads', exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ''
    if request.method == 'POST':
        uploaded_file = request.files['file']
        if uploaded_file.filename != '':
            # Step 1: File save
            uploaded_file.save(os.path.join('uploads', uploaded_file.filename))
            
            # Step 2: File read & basic bug check
            file_path = os.path.join('uploads', uploaded_file.filename)
            with open(file_path, 'r') as f:
                file_content = f.read()
            
            bugs_found = []
            if "print(" in file_content:
                bugs_found.append("Debug print statement found")
            if "TODO" in file_content:
                bugs_found.append("TODO comment found")
            
            # Step 3: Syntax error detection
            try:
                ast.parse(file_content)  # Python code syntax check
            except SyntaxError as e:
                bugs_found.append(f"Syntax error: {e}")
            
            # Prepare result message
            if bugs_found:
                message = "Bugs found: " + ", ".join(bugs_found)
            else:
                message = "No obvious bugs found!"

    return render_template('index.html', message=message)

if __name__ == "__main__":
    app.run(debug=True)
