
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
expenses = []
@app.route('/')
def index():
    total = sum(e['amount'] for e in expenses)
    return render_template('index.html', expenses=expenses, total=total)
@app.route('/add', methods=['GET','POST'])
def add_expense():
    if request.method == 'POST':
        n = request.form.get('name')
        a = request.form.get('amount')
        if n and a:
            expenses.append({'name': n, 'amount': float(a)})
        return redirect(url_for('index'))
    return render_template('add.html')
if __name__=='__main__':
    app.run(host='0.0.0.0', port=5000)
