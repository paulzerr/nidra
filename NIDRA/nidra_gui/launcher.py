
import os
from pathlib import Path
import platform
import socket
import subprocess
import sys
import threading
import webbrowser
import multiprocessing
from werkzeug.serving import make_server
from NIDRA.nidra_gui import app as nidra_app


def find_free_port(preferred_ports=[5001, 5002, 5003, 62345, 62346, 62347, 62348, 62349]):
    """
    Finds a free port on the host machine.
    It first tries a list of preferred ports and then falls back to a random port.
    """
    for port in preferred_ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return port
        except OSError:
            continue  # Port is already in use

    # If no preferred ports are available, ask the OS for a random one
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('', 0))
            return s.getsockname()[1]
    except Exception as e:
        raise RuntimeError("Could not find any free port.") from e

class ServerWrapper(threading.Thread):
    """A Werkzeug server that can be stopped programmatically."""
    def __init__(self, app, port):
        super().__init__(daemon=True)
        self.server = make_server('127.0.0.1', port, app, threaded=True)

    def run(self):
        print("Starting Flask server...")
        self.server.serve_forever()

    def shutdown(self):
        print("Shutting down Flask server...")
        self.server.shutdown()
        self.server.server_close()


def neutralino_binary() -> Path:
    root = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent)) / 'neutralino'
    machine = platform.machine().lower()
    if sys.platform == 'win32' and machine in ('amd64', 'x86_64', 'arm64'):
        name = 'neutralino-win_x64.exe'
    elif sys.platform == 'darwin' and machine in ('x86_64', 'arm64', 'aarch64'):
        name = 'neutralino-mac_arm64' if machine != 'x86_64' else 'neutralino-mac_x64'
    elif sys.platform.startswith('linux') and machine in ('x86_64', 'aarch64', 'arm64', 'armv7l'):
        arch = {'x86_64': 'x64', 'aarch64': 'arm64', 'arm64': 'arm64', 'armv7l': 'armhf'}[machine]
        name = f'neutralino-linux_{arch}'
    else:
        raise RuntimeError(f'Neutralino does not support {sys.platform}/{machine}. Use NIDRA_BROWSER=1.')
    binary = root / 'bin' / name
    if not binary.is_file():
        raise FileNotFoundError(
            f'Neutralino runtime missing: {binary}. '
            'From a source checkout, run python build_support.py; '
            'for an installed package, reinstall NIDRA. Use NIDRA_BROWSER=1 for browser mode.'
        )
    return binary


def run_neutralino(url: str) -> None:
    binary = neutralino_binary()
    # Wheels installed by pip may lose executable permission on Unix.
    if os.name != 'nt' and not os.access(binary, os.X_OK):
        binary.chmod(binary.stat().st_mode | 0o111)
    process = subprocess.Popen([
        str(binary), f'--path={binary.parent.parent}', '--res-mode=directory',
        '--mode=window', f'--url={url}',
    ])
    try:
        returncode = process.wait()
        if returncode:
            raise RuntimeError(
                f'Neutralino exited with status {returncode}. '
                'Check the runtime output and the desktop prerequisites in README.md.'
            )
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()

def main():
    """
    Serve the GUI locally and display it in a Neutralino desktop window.
    """
    multiprocessing.set_start_method('spawn', force=True)
    multiprocessing.freeze_support()

    # One-shot silent Matplotlib font cache build to suppress FreeType emoji noise
    try:
        import contextlib, logging
        # Temporarily silence Matplotlib/font_manager during cache priming
        mpl_logger = logging.getLogger('matplotlib')
        fm_logger = logging.getLogger('matplotlib.font_manager')
        prev_mpl_level = mpl_logger.level
        prev_fm_level = fm_logger.level
        mpl_logger.setLevel(logging.CRITICAL)
        fm_logger.setLevel(logging.CRITICAL)
        with open(os.devnull, 'w') as devnull, contextlib.redirect_stderr(devnull):
            import matplotlib
            matplotlib.use('Agg', force=True)
            from matplotlib import font_manager
            font_manager.FontManager()
        # restore levels
        mpl_logger.setLevel(prev_mpl_level)
        fm_logger.setLevel(prev_fm_level)
    except Exception:
        pass

    browser = os.environ.get('NIDRA_BROWSER') == '1'
    headless = os.environ.get('NIDRA_NO_BROWSER') == '1'
    nidra_app.app.config['NIDRA_DESKTOP'] = not browser and not headless

    # make_server binds the socket before the window is launched.
    port = int(os.environ['NIDRA_PORT']) if os.environ.get('NIDRA_PORT') else find_free_port()
    server = ServerWrapper(nidra_app.app, port)
    server.start()

    url = f'http://127.0.0.1:{port}'
    print(f'NIDRA GUI: {url}', flush=True)
    try:
        if headless:
            server.join()
        elif browser:
            webbrowser.open(url)
            server.join()
        else:
            run_neutralino(url)
    except KeyboardInterrupt:
        pass
    finally:
        nidra_app.cancel_event.set()
        server.shutdown()
        server.join()

    print("Server has shut down. Exiting.")

if __name__ == '__main__':
    main()
