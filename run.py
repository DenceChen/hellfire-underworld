from app import create_app

app = create_app()

if __name__ == '__main__':
    import os
    debug = os.environ.get('FLASK_DEBUG', '1') == '1'
    use_reloader = os.environ.get('FLASK_RELOADER', '1') == '1'
    app.run(debug=debug, port=5000, threaded=True, use_reloader=use_reloader)
