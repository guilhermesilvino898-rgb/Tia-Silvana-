"""Inicializa Django localmente dentro do aplicativo Android."""
import os
import sys
import threading
import zipfile
from pathlib import Path

_server = None
_thread = None
_lock = threading.Lock()


def start_server(data_directory):
    global _server, _thread
    with _lock:
        if _thread and _thread.is_alive():
            return "already-running"

        app_dir = Path(data_directory)
        data_dir = app_dir / "tia_silvana_data"
        data_dir.mkdir(parents=True, exist_ok=True)
        project_dir = data_dir / "school_project"
        archive = app_dir / "django_project.zip"
        if not (project_dir / "manage.py").exists():
            if not archive.exists():
                raise FileNotFoundError("Pacote interno do Django não encontrado.")
            with zipfile.ZipFile(archive) as package:
                package.extractall(data_dir)
        sys.path.insert(0, str(project_dir))

        key_file = data_dir / "django_secret_key.txt"
        if key_file.exists():
            secret_key = key_file.read_text(encoding="utf-8").strip()
        else:
            import secrets
            secret_key = secrets.token_urlsafe(64)
            key_file.write_text(secret_key, encoding="utf-8")

        os.environ.update({
            "DJANGO_SETTINGS_MODULE": "config.settings",
            "DJANGO_MOBILE": "1",
            "DJANGO_ENV": "production",
            "DJANGO_DEBUG": "0",
            "DJANGO_SECRET_KEY": secret_key,
            "DJANGO_DATA_DIR": str(data_dir),
        })

        import django
        django.setup()
        from django.core.management import call_command
        call_command("migrate", interactive=False, verbosity=0)
        call_command("collectstatic", interactive=False, verbosity=0, clear=False)

        from django.core.wsgi import get_wsgi_application
        from wsgiref.simple_server import make_server, WSGIRequestHandler

        class QuietHandler(WSGIRequestHandler):
            def log_message(self, format, *args):
                pass

        application = get_wsgi_application()
        _server = make_server("127.0.0.1", 8765, application, handler_class=QuietHandler)
        _thread = threading.Thread(target=_server.serve_forever, name="DjangoLocalServer", daemon=True)
        _thread.start()
        return "started"
