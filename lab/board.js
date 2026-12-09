const token = document.querySelector('meta[name=lab-token]').content;
const node = id => document.getElementById(id);
const labels = { 0: 'on', 1: 'off', x: 'unknown', z: 'high impedance' };
const hex = (value, width = 2) => value.toString(16).toUpperCase().padStart(width, '0');
const bytesHex = bytes => Array.from(bytes, byte => hex(byte)).join('');
let board;
let playback;
let timer;
let queue = Promise.resolve();
const monitor = node('monitor');
const monitorToggle = node('toggle-monitor');
let detachedMonitor;

async function request(path, body) {
  const options = { headers: { 'X-Lab-Token': token } };
  if (body !== undefined) {
    options.method = 'POST';
    options.body = JSON.stringify(body);
  }
  const response = await fetch(path, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

function ordered(task) {
  queue = queue.then(task).catch(error => {
    setRunning(false);
    node('status').textContent = error.message;
  });
  return queue;
}

function setRunning(value) {
  clearTimeout(timer);
  playback = value ? {} : null;
  node('run').textContent = value ? 'Pause' : 'Run';
  node('step').disabled = value || !board?.clocked;
  node('cpu-cycle').disabled = value;
  node('cpu-instruction').disabled = value;
  if (value) {
    const run = playback;
    run.breakpoint = board.cpu ? parseAddress(node('breakpoint').value, true) : null;
    timer = setTimeout(() => pump(run), 0);
  }
}

function pump(run) {
  ordered(async () => {
    if (playback !== run) return;
    const now = performance.now();
    if (run.started === undefined) {
      run.started = now;
      run.cycles = board.state.cycles;
    }
    const elapsed = now - run.started;
    const due = Math.floor(elapsed * board.clock_hz / 1000)
      - (board.state.cycles - run.cycles);
    const cycles = Math.min(due, board.browser_batch_cycles);
    if (cycles > 0) {
      const state = await request('/api/action', { cycles, breakpoint: run.breakpoint });
      render(state);
      if (state.cpu?.stop === 'breakpoint' && playback === run) {
        setRunning(false);
        node('status').textContent = 'Breakpoint at $' + hex(state.cpu.address, 4);
      }
    }
    if (playback !== run) return;
    const wallSeconds = (performance.now() - run.started) / 1000;
    if (wallSeconds >= 1) {
      const speed = (board.state.cycles - run.cycles) / (wallSeconds * board.clock_hz);
      const status = speed >= 0.95 ? 'Running at real time' : 'Running below real time';
      if (node('status').textContent !== status) node('status').textContent = status;
    }
    timer = setTimeout(() => pump(run), due > cycles ? 0 : 16);
  });
}

function render(state) {
  board.state = state;
  node('cycles').textContent = state.cycles.toLocaleString();
  node('time').textContent = (state.time_fs / 1e12).toFixed(6) + ' ms';
  [...node('leds').children].forEach((led, index) => {
    const level = state.leds[5 - index];
    const status = led.dataset.connected === 'true' ? labels[level] : 'unmapped';
    led.dataset.state = level;
    led.setAttribute('aria-label', 'LED' + index + ' ' + status);
    led.title = status;
  });
  [...node('buttons').children].forEach((button, index) => {
    button.setAttribute('aria-pressed', Boolean(state.buttons & (1 << index)));
  });
  if (board.monitor && state.frames > board.painted && !board.painting) {
    paintFrame(board, state.frames);
  }
  if (state.cpu) renderCpu(state.cpu);
  if (state.serial && board.serialSequence !== state.sequence) {
    board.serialSequence = state.sequence;
    const output = node('serial-output');
    const bytes = state.serial.match(/../g).map(byte => Number.parseInt(byte, 16));
    const incoming = String.fromCharCode(...bytes);
    output.textContent = (output.textContent + incoming)
      .replace(/\r\n?/g, '\n').slice(-32768);
    output.scrollTop = output.scrollHeight;
    acknowledgeUpload(incoming, state.time_fs);
  }
  if (board.upload?.deadline < state.time_fs) finishUpload('Upload stopped while waiting for the board’s echo');
  if (state.queue_full) node('status').textContent = 'Serial input queue is full';
}

function renderCpu(cpu) {
  const flags = [...'NV..DIZC'].map((flag, index) =>
    cpu.flags & (1 << (7 - index)) ? flag : '.').join('');
  const fields = {
    PC: '$' + hex(cpu.pc, 4),
    A: hex(cpu.a),
    X: cpu.x === undefined ? '—' : hex(cpu.x),
    Y: cpu.y === undefined ? '—' : hex(cpu.y),
    SP: cpu.s === undefined ? '—' : hex(cpu.s),
    Flags: flags,
    Bus: '$' + hex(cpu.address, 4) + ' ' + hex(cpu.write ? cpu.data_out : cpu.data_in) + (cpu.write ? ' W' : ' R'),
    'CPU cycles': cpu.cycles.toLocaleString(),
  };
  if (cpu.stack) fields.Stack = cpu.stack.match(/../g).join(' ').toUpperCase();
  for (const [label, value] of Object.entries(fields)) {
    let field = node('registers').querySelector('[data-field="' + label + '"]');
    if (!field) {
      field = document.createElement('div');
      field.dataset.field = label;
      const name = document.createElement('dt');
      name.textContent = label;
      field.append(name, document.createElement('dd'));
      node('registers').append(field);
    }
    if (field.lastChild.textContent !== value) field.lastChild.textContent = value;
  }
  if (cpu.peek) {
    node('memory-value').textContent = '$' + hex(cpu.peek_address, 4)
      + '  ' + cpu.peek.match(/../g).join(' ').toUpperCase();
  }
}

function dockMonitor() {
  const detached = detachedMonitor;
  if (!detached) return;
  detachedMonitor = undefined;
  monitor.hidden = false;
  monitorToggle.textContent = 'Detach monitor';
  detached.popup.close();
}

function syncDetachedMonitor() {
  if (!detachedMonitor) return;
  const { popup, canvas } = detachedMonitor;
  if (popup.closed) {
    dockMonitor();
    return;
  }
  if (canvas.width !== monitor.width || canvas.height !== monitor.height) {
    canvas.width = monitor.width;
    canvas.height = monitor.height;
  }
  const context = canvas.getContext('2d');
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.drawImage(monitor, 0, 0);
}

monitorToggle.addEventListener('click', () => {
  if (detachedMonitor && !detachedMonitor.popup.closed) {
    dockMonitor();
    return;
  }
  dockMonitor();
  const popup = window.open('', '_blank', 'popup,width=720,height=600');
  if (!popup || popup.closed) {
    node('monitor-status').textContent = 'Allow pop-ups for this simulator to detach the monitor.';
    return;
  }
  const doc = popup.document;
  doc.title = 'Virtual Monitor · Tang Nano 20K Simulator';
  doc.documentElement.lang = 'en';
  doc.body.className = 'monitor-popup';
  const stylesheet = doc.createElement('link');
  stylesheet.rel = 'stylesheet';
  stylesheet.href = new URL('/board.css', location.href).href;
  doc.head.append(stylesheet);
  const header = doc.createElement('header');
  header.className = 'monitor-bar';
  const title = doc.createElement('h2');
  title.textContent = 'Virtual monitor';
  const dock = doc.createElement('button');
  dock.type = 'button';
  dock.textContent = 'Dock monitor';
  dock.addEventListener('click', () => {
    dockMonitor();
    window.focus();
    monitorToggle.focus();
  });
  header.append(title, dock);
  const canvas = monitor.cloneNode();
  canvas.removeAttribute('id');
  doc.body.append(header, canvas);
  detachedMonitor = { popup, canvas };
  popup.addEventListener('pagehide', () => {
    if (detachedMonitor?.popup === popup) dockMonitor();
  }, { once: true });
  syncDetachedMonitor();
  monitor.hidden = true;
  monitorToggle.textContent = 'Dock monitor';
  node('monitor-status').textContent = '';
});
window.addEventListener('focus', () => {
  if (detachedMonitor?.popup.closed) dockMonitor();
});
window.addEventListener('pagehide', dockMonitor);

async function paintFrame(current, frame) {
  current.painting = true;
  try {
    const response = await fetch('/api/frame', { headers: { 'X-Lab-Token': token } });
    if (!response.ok || response.status === 204) return;
    const pixels = new Uint8ClampedArray(await response.arrayBuffer());
    const { width, height } = current.monitor;
    if (current !== board || pixels.length !== width * height * 4) return;
    monitor.getContext('2d').putImageData(new ImageData(pixels, width, height), 0, 0);
    current.painted = frame;
    syncDetachedMonitor();
  } catch (error) {
    if (current === board) node('status').textContent = error.message;
  } finally {
    current.painting = false;
  }
}

function attach(info) {
  board = info;
  board.painted = 0;
  node('monitor-panel').hidden = !info.monitor;
  node('monitor-status').textContent = '';
  if (info.monitor) {
    monitor.width = info.monitor.width;
    monitor.height = info.monitor.height;
    syncDetachedMonitor();
  } else {
    dockMonitor();
  }
  node('target').textContent = info.target + ' · ' + (info.backend === 'cxxrtl' ? 'CXXRTL' : 'Icarus');
  node('debugger').hidden = !info.cpu;
  node('terminal').hidden = !info.uart;
  node('keyboard').hidden = !info.keyboard;
  node('registers').replaceChildren();
  node('memory-value').textContent = '';
  node('serial-output').textContent = '';
  node('cancel-upload').hidden = true;
  node('upload-status').hidden = true;
  for (const id of ['send', 'serial-file', 'program-file']) node(id).disabled = false;
  pressedKeys.clear();
  node('leds').replaceChildren();
  node('buttons').replaceChildren();
  node('pins').replaceChildren();
  node('run').disabled = !info.clocked;
  node('step').disabled = !info.clocked;
  for (let index = 0; index < 6; index++) {
    const led = document.createElement('span');
    led.className = 'led';
    led.setAttribute('role', 'img');
    led.dataset.connected = info.ports.some(port => port.control === 'LED' + index);
    led.append(document.createElement('i'), 'LED' + index);
    node('leds').append(led);
  }
  info.buttons.forEach((label, index) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = label === 'S' + (index + 1) ? label : 'S' + (index + 1) + ' · ' + label;
    button.addEventListener('click', () => ordered(async () => {
      render(await request('/api/action', { buttons: board.state.buttons ^ (1 << index) }));
    }));
    node('buttons').append(button);
  });
  info.ports.forEach(port => {
    const row = node('pins').insertRow();
    [port.control, port.port, port.pin, port.direction].forEach(field => {
      row.insertCell().textContent = field;
    });
  });
  render(info.state);
  node('status').textContent = '';
}

node('run').addEventListener('click', () => {
  try {
    setRunning(!playback);
  } catch (error) {
    setRunning(false);
    node('status').textContent = error.message;
    return;
  }
  node('status').textContent = playback ? 'Running' : 'Pausing at the end of the current batch';
  if (!playback) ordered(() => {
    if (!playback) node('status').textContent = 'Paused';
  });
});
node('step').addEventListener('click', () => ordered(async () => {
  render(await request('/api/action', { cycles: 1 }));
}));
for (const mode of ['cycle', 'instruction']) {
  node('cpu-' + mode).addEventListener('click', () => ordered(async () => {
    const state = await request('/api/action', { cpu_step: mode });
    render(state);
    node('status').textContent = state.cpu.stop ? 'Paused' : 'No CPU step in this batch';
  }));
}
function parseAddress(input, empty = false) {
  const value = input.trim();
  if (!value && empty) return null;
  if (!/^[0-9a-f]{1,4}$/i.test(value)) throw new Error('Enter a hexadecimal address from 0000 through FFFF');
  return Number.parseInt(value, 16);
}
node('peek').addEventListener('click', () => ordered(async () => {
  render(await request('/api/action', { peek: parseAddress(node('memory-address').value) }));
}));

async function sendBytes(bytes) {
  if (bytes.length > 8192) throw new Error('Send at most 8192 bytes at a time');
  for (let offset = 0; offset < bytes.length; offset += 1024) {
    const state = await request('/api/action', { serial: bytesHex(bytes.subarray(offset, offset + 1024)) });
    render(state);
    if (state.queue_full) break;
  }
}
node('send').addEventListener('click', () => ordered(async () => {
  const input = node('serial-text');
  const ending = { cr: '\r', lf: '\n', crlf: '\r\n', raw: null }[node('line-ending').value];
  let text = ending === null ? input.value : input.value.replace(/\r\n|\r|\n/g, ending);
  if (ending !== null && !text.endsWith(ending)) text += ending;
  await sendBytes(new TextEncoder().encode(text));
  input.value = '';
}));
node('serial-file').addEventListener('change', event => {
  const file = event.target.files[0];
  if (file) ordered(async () => {
    await sendBytes(new Uint8Array(await file.arrayBuffer()));
    event.target.value = '';
  });
});

function finishUpload(message) {
  board.upload = null;
  node('cancel-upload').hidden = true;
  for (const id of ['send', 'serial-file', 'program-file']) node(id).disabled = false;
  node('upload-status').textContent = message;
}

async function sendUploadLine(upload) {
  if (board.upload !== upload) return;
  const line = upload.lines[upload.index];
  upload.heard = '';
  upload.deadline = board.state.time_fs + 10 ** 15;
  const state = await request('/api/action', { serial: bytesHex(new TextEncoder().encode(line + '\r')) });
  if (state.queue_full) finishUpload('Upload stopped because the serial input queue is full');
}

function acknowledgeUpload(data, time) {
  const upload = board.upload;
  if (!upload || upload.awaitingSend) return;
  upload.heard = (upload.heard + data).slice(-512);
  const line = upload.lines[upload.index];
  if (!upload.heard.includes(line + '\r') && !upload.heard.includes(line + '\n')) return;
  if (++upload.index === upload.lines.length) {
    finishUpload('Program loaded and started at $0300');
    return;
  }
  node('upload-status').textContent = 'Verified ' + upload.index + ' of ' + (upload.lines.length - 1) + ' data lines';
  upload.awaitingSend = true;
  upload.deadline = time + 10 ** 15;
  ordered(async () => {
    if (board.upload !== upload) return;
    upload.awaitingSend = false;
    await sendUploadLine(upload);
  });
}

node('program-file').addEventListener('change', event => {
  const file = event.target.files[0];
  event.target.value = '';
  if (!file) return;
  ordered(async () => {
    if (!file.size || file.size > 0x7d00) throw new Error('The program must fit in RAM between $0300 and $7FFF');
    const bytes = new Uint8Array(await file.arrayBuffer());
    const lines = [];
    for (let offset = 0; offset < bytes.length; offset += 8) {
      const data = Array.from(bytes.subarray(offset, offset + 8), byte => hex(byte)).join(' ');
      lines.push(hex(0x0300 + offset, 4) + ': ' + data);
    }
    lines.push('0300R');
    const upload = { lines, index: 0 };
    board.upload = upload;
    for (const id of ['send', 'serial-file', 'program-file']) node(id).disabled = true;
    node('cancel-upload').hidden = false;
    node('upload-status').hidden = false;
    node('upload-status').textContent = 'Waiting for the first line to echo';
    await sendUploadLine(upload);
  });
});
node('cancel-upload').addEventListener('click', () => finishUpload('Upload cancelled'));

const pressedKeys = new Map();
const specialKeys = {
  Enter: 0x28, Escape: 0x29, Backspace: 0x2a, Tab: 0x2b, Space: 0x2c,
  Minus: 0x2d, Equal: 0x2e, BracketLeft: 0x2f, BracketRight: 0x30, Backslash: 0x31,
  Semicolon: 0x33, Quote: 0x34, Backquote: 0x35, Comma: 0x36, Period: 0x37,
  Slash: 0x38, CapsLock: 0x39, Delete: 0x4c, ArrowRight: 0x4f, ArrowLeft: 0x50,
  ArrowDown: 0x51, ArrowUp: 0x52,
};
const modifiers = ['ControlLeft', 'ShiftLeft', 'AltLeft', 'MetaLeft',
  'ControlRight', 'ShiftRight', 'AltRight', 'MetaRight'];
function hidCode(code) {
  if (/^Key[A-Z]$/.test(code)) return code.charCodeAt(3) - 65 + 4;
  if (/^Digit[0-9]$/.test(code)) return (Number(code[5]) + 9) % 10 + 0x1e;
  return specialKeys[code];
}
function sendReport() {
  const keys = Array.from(pressedKeys.values()).filter(Boolean);
  const modifier = modifiers.reduce((mask, name, bit) => mask | (pressedKeys.has(name) ? 1 << bit : 0), 0);
  const slots = keys.length > 6 ? Array(6).fill(1) : keys.concat(Array(6 - keys.length).fill(0));
  const reports = bytesHex([modifier, 0, ...slots]);
  const current = board;
  ordered(async () => {
    if (board === current) render(await request('/api/action', { reports }));
  });
}
for (const type of ['keydown', 'keyup']) {
  node('keyboard').addEventListener(type, event => {
    const code = hidCode(event.code);
    if (!code && !modifiers.includes(event.code)) return;
    if (event.code === 'Tab' || event.code === 'Escape') return;
    event.preventDefault();
    if (event.repeat) return;
    if (type === 'keydown') pressedKeys.set(event.code, code);
    else pressedKeys.delete(event.code);
    sendReport();
  });
}
node('keyboard').addEventListener('blur', () => {
  if (pressedKeys.size) {
    pressedKeys.clear();
    sendReport();
  }
});
export { attach, ordered, request, setRunning };
