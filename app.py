from flask import Flask, render_template, request, session
import random

app = Flask(__name__, template_folder='templates')
# Clé secrète nécessaire pour utiliser les sessions (cookies sécurisés)
app.secret_key = 'cle_secrete_super_simple_pour_le_jeu'

@app.route('/', methods=['GET', 'POST'])
def index():
    # Initialiser une nouvelle partie si nécessaire
    if 'secret_number' not in session or request.form.get('action') == 'reset':
        session['secret_number'] = random.randint(1, 100)
        session['attempts'] = 0
        session['message'] = ""
        session['game_over'] = False
        session['status'] = ""

    # Traitement d'une proposition du joueur
    if request.method == 'POST' and request.form.get('action') == 'guess':
        try:
            guess = int(request.form.get('guess'))
            if guess < 1 or guess > 100:
                session['message'] = "⚠️ Entre un nombre valide entre 1 et 100."
                session['status'] = "warning"
            else:
                session['attempts'] += 1
                secret = session['secret_number']

                if guess == secret:
                    session['message'] = f"🎉 Bravo ! C'était bien {secret} !"
                    session['game_over'] = True
                    session['status'] = "win"
                elif guess < secret:
                    session['message'] = "📈 C'est plus grand !"
                    session['status'] = "hint"
                else:
                    session['message'] = "📉 C'est plus petit !"
                    session['status'] = "hint"
        except (ValueError, TypeError):
            session['message'] = "⚠️ Veuillez entrer un nombre entier."
            session['status'] = "warning"

    return render_template(
        'index.html',
        message=session.get('message', ''),
        attempts=session.get('attempts', 0),
        game_over=session.get('game_over', False),
        status=session.get('status', '')
    )

if __name__ == '__main__':
    app.run(debug=True)