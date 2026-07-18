const term = new Terminal();
const fitAddon = new FitAddon.FitAddon();
term.loadAddon(fitAddon);
term.open(document.getElementById('terminal'));
fitAddon.fit();

const socket = io.connect('http://' + document.domain + ':' + location.port);

socket.on('pty-output', function(data) {
    term.write(data.output);
});

term.onData(function(data) {
    socket.emit('pty-input', {input: data});
});

window.addEventListener('resize', () => {
    fitAddon.fit();
    socket.emit('resize', {cols: term.cols, rows: term.rows});
});
