from flask import Flask, render_template, request, redirect

app = Flask(__name__, template_folder='app/templates')

# Lista de datos en memoria
personas = [{"id": 1, "nombre": "Carlos"}]

# 1. LISTAR
@app.route('/')
def index():
    return render_template('index.html', personas=personas)

# 2. AGREGAR
@app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form.get('nombre')
    personas.append({"id": len(personas) + 1, "nombre": nombre})
    return redirect('/')

# 3. ACTUALIZAR
@app.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    for p in personas:
        if p['id'] == id:
            p['nombre'] = request.form.get('nombre')
    return redirect('/')

# 4. ELIMINAR
@app.route('/eliminar/<int:id>')
def eliminar(id):
    global personas
    personas = [p for p in personas if p['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)