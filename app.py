from flask import Flask, request, render_template


app = Flask(__name__)

@app.route('/index', methods=['GET', 'POST'])
def index():
        resultado = None
        
    if request.method == 'POST':
        
        KM = float(request.form['KM'])
        Consumo = float(request.form['Consumo'])
        Litro = float(request.form['Litro'])

        resultado = KM / Consumo

    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)
