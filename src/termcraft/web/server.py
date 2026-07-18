from flask import Flask, render_template
from flask_socketio import SocketIO
import pty
import os
import subprocess
import select
import threading

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

fd = None
child_pid = None

def set_winsize(fd, row, col, xpix=0, ypix=0):
    import struct, fcntl, termios
    winsize = struct.pack("HHHH", row, col, xpix, ypix)
    fcntl.ioctl(fd, termios.TIOCSWINSZ, winsize)

def read_and_forward_pty_output():
    global fd
    max_read_bytes = 1024 * 20
    while True:
        socketio.sleep(0.01)
        if fd:
            timeout_sec = 0
            (data_ready, _, _) = select.select([fd], [], [], timeout_sec)
            if data_ready:
                out = os.read(fd, max_read_bytes)
                socketio.emit("pty-output", {"output": out.decode("utf-8", "replace")})

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("pty-input")
def pty_input(data):
    if fd:
        os.write(fd, data["input"].encode())

@socketio.on("resize")
def resize(data):
    if fd:
        set_winsize(fd, data["rows"], data["cols"])

def start_server(port=5000):
    global fd, child_pid
    if child_pid is None:
        (child_pid, fd) = pty.fork()
        if child_pid == 0:
            subprocess.run(["bash"])
        else:
            socketio.start_background_task(target=read_and_forward_pty_output)
    socketio.run(app, host='0.0.0.0', port=port, debug=False)
