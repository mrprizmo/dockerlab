from flask import Flask, render_template

# Общий шаблон подключён через Compose в /storage.
app = Flask(__name__, template_folder='/storage')


# Корневой адрес из задания и прежний /hello показывают одну страницу.
@app.route('/')
@app.route('/hello')
def hello_world():
    # По приветствию можно определить, какое приложение ответило.
    return render_template('index.html', source_app='app2')


if __name__ == '__main__':
    # Оба приложения используют порт 8080 без отладчика.
    app.run(debug=False, host='0.0.0.0', port=8080)
