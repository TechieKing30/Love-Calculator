from flask import Flask, render_template, request
import random

app = Flask(__name__)

def calculate_love_percentage(name1, name2):
    # Check if the names are Daksh and nehal (in any order)
    names_lower = [name1.lower(), name2.lower()]
    if ('daksh' in names_lower and 'Nehal' in names_lower):
        return 90
    
    # Check if the names are Daksh and jimisha (in any order)
    if ('daksh' in names_lower and 'jimisha' in names_lower):
        return 90
    
    # For all other combinations, return random percentage from specified list
    random_percentages = [10, 40, 69, 90, 55, 0]
    return random.choice(random_percentages)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    name1 = request.form.get('name1', '').strip()
    name2 = request.form.get('name2', '').strip()
    
    if name1 and name2:
        percentage = calculate_love_percentage(name1, name2)
        return render_template('result.html', name1=name1.capitalize(), name2=name2.capitalize(), percentage=percentage)
    else:
        return render_template('index.html', error="Please enter both names!")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
