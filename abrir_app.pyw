import ctypes
import os
import socket
import subprocess
import sys
import tempfile
import time
import webbrowser

PORT = 8501
URL = f"http://localhost:{PORT}"


def is_server_running(port: int = PORT) -> bool:
    """Verifica se ja existe um servidor escutando na porta informada."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.4):
            return True
    except OSError:
        return False


def main():
    if is_server_running():
        webbrowser.open(URL)
        return

    base_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(tempfile.gettempdir(), "lista_compras_streamlit.log")

    creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    log_file = open(log_path, "w", encoding="utf-8")

    proc = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "main.py",
            "--server.headless",
            "true",
            "--server.port",
            str(PORT),
        ],
        cwd=base_dir,
        stdout=log_file,
        stderr=subprocess.STDOUT,
        creationflags=creation_flags,
    )

    # Aguarda o servidor subir antes de abrir o navegador
    for _ in range(80):
        if is_server_running():
            webbrowser.open(URL)
            return
        if proc.poll() is not None:
            log_file.close()
            ctypes.windll.user32.MessageBoxW(
                0,
                f"Nao foi possivel iniciar o aplicativo.\nVerifique o log em:\n{log_path}",
                "Lista de Compras Inteligente",
                0x10,
            )
            return
        time.sleep(0.25)

    webbrowser.open(URL)


if __name__ == "__main__":
    main()

