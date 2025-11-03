# app.py
#Controlador de visitas con Flask

from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'appjd'


@app.route('/')
def index():
    """
    Página principal que muestra el contador de visitas.
    Si la sesión no existe, se inicializa con valores por defecto.
    """
    # Inicializar las variables de sesión si no existen
    if 'visitas' not in session:
        session['visitas'] = 0

    if 'reinicios' not in session:
        session['reinicios'] = 0

    return render_template('index.html',
                           visitas=session['visitas'],
                           reinicios=session['reinicios'])


@app.route('/incrementar', methods=['POST'])
def incrementar():
    """Incrementa el contador de visitas en +2."""
    if 'visitas' in session:
        session['visitas'] += 2
    else:
        session['visitas'] = 2

    flash('¡Contador incrementado en +2!', 'success')
    return redirect(url_for('index'))


@app.route('/reiniciar', methods=['POST'])
def reiniciar():
    """Reinicia el contador de visitas y suma 1 al contador de reinicios."""
    if 'visitas' in session:
        session['visitas'] = 0

        # Aumentar el numero de reinicios
        if 'reinicios' not in session:
            session['reinicios'] = 0
        session['reinicios'] += 1

        flash('¡Contador reiniciado a 0!', 'info')
    else:
        flash('No hay contador para reiniciar', 'warning')

    return redirect(url_for('index'))


@app.route('/aumentar', methods=['POST'])
def aumentar():
    """Aumenta el contador de visitas según el valor ingresado en el formulario."""
    try:
        cantidad = int(request.form.get('cantidad', 0))

        if cantidad < 0:
            flash('La cantidad debe ser un número positivo', 'error')
            return redirect(url_for('index'))

        if 'visitas' not in session:
            session['visitas'] = 0

        session['visitas'] += cantidad
        flash(f'¡Contador aumentado en {cantidad} visitas!', 'success')

    except ValueError:
        flash('Por favor, ingresa un número válido', 'error')

    return redirect(url_for('index'))


@app.route('/destruir_sesion')
def destruir_sesion():
    """Elimina toda la sesión actual y redirige a la página principal."""
    session.clear()
    flash('¡Sesión destruida completamente!', 'warning')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
