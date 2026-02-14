import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, template_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Templates')), static_folder=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'static')))

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/calculate')
def calculate():
    expr = request.args.get("expr", "")
    
    if not expr:
        return jsonify({"result": "Error"})
    
    try:
        # Replace display symbols with actual operators
        expr = expr.replace("÷", "/").replace("×", "*").replace("−", "-")
        
        # Evaluate the expression safely
        result = eval(expr, {"__builtins__": {}}, {})
        
        # Format the result
        if isinstance(result, float):
            result = round(result, 10)
        
        return jsonify({"result": result})
    except ZeroDivisionError:
        return jsonify({"result": "Cannot divide by 0"})
    except SyntaxError:
        return jsonify({"result": "Syntax Error"})
    except Exception as e:
        return jsonify({"result": "Error"})

if __name__ == "__main__":
    app.run(debug=True)