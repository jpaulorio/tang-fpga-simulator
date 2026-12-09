import { attach, ordered, request, setRunning } from './board.js';

const node = id => document.getElementById(id);
const CodeMirror = window.CodeMirror;
const sourceName = /^[A-Za-z0-9_][A-Za-z0-9_.-]{0,63}\.(v|sv|vh|svh)$/;
const reserved = new Set(['wrapper.v', 'gowin_video.v']);
const controls = ['design-picker', 'new-design', 'save-design', 'save-as', 'reload',
  'source-file', 'add-source', 'suggest'];
const keywords = (
  'always always_comb always_ff assign begin case default else end endcase endgenerate endmodule ' +
  'for function generate if initial input integer localparam logic module negedge output parameter ' +
  'posedge reg signed task unsigned wire'
).split(' ');
const snippets = [
  ['always @(posedge …)', 'always @(posedge clk) begin\n    \nend'],
  ['assign …', 'assign out = in;'],
  ['module …', 'module name (input wire clk, output wire out);\n    \nendmodule'],
];
let design;
let documents = new Map();
let savedFiles;
let compiledFiles;
let busy = false;
let selectedFile;
let issue;
let hintTimer;

const editor = CodeMirror(node('source-editor'), {
  lineNumbers: true,
  mode: 'verilog',
  theme: 'tang',
  matchBrackets: true,
  indentUnit: 4,
  inputStyle: 'contenteditable',
  readOnly: true,
  extraKeys: {
    'Ctrl-Space': showSuggestions,
    'Ctrl-Enter': compileDesign,
    'Cmd-Enter': compileDesign,
    'Ctrl-S': () => saveDesign(false),
    'Cmd-S': () => saveDesign(false),
    'Ctrl-/': 'toggleComment',
    'Cmd-/': 'toggleComment',
  },
});
editor.getInputField().setAttribute('aria-label', 'Source code');

function contents() {
  return Object.fromEntries([...documents].map(([name, doc]) => [name, doc.getValue()]));
}

function fingerprint() {
  return JSON.stringify(contents());
}

function updateStatus() {
  if (!design || busy) return;
  const data = fingerprint();
  const changes = [];
  if (data !== savedFiles) changes.push('Unsaved');
  if (data !== compiledFiles) changes.push('Needs recompile');
  node('source-status').textContent = changes.length ? changes.join(' · ') : 'Compiled source';
}

function setBusy(value) {
  busy = value;
  for (const id of controls) node(id).disabled = value || !design;
  node('save-as').hidden = design?.kind !== 'saved';
  editor.setOption('readOnly', value || !design);
}

function addOptions(group, items, kind) {
  const element = document.createElement('optgroup');
  element.label = group;
  for (const item of items) {
    element.append(new Option(item.name, kind + ':' + item.id));
  }
  if (items.length) node('design-picker').append(element);
}

function chooseCurrent() {
  const key = design.kind + ':' + design.id;
  const picker = node('design-picker');
  picker.value = [...picker.options].some(option => option.value === key) ? key : '';
}

function updateCatalog(state) {
  const picker = node('design-picker');
  picker.replaceChildren(new Option('Choose a design', ''));
  addOptions('Tutorial boards', state.examples, 'example');
  addOptions('Saved designs', state.saved, 'saved');
  chooseCurrent();
}

function chooseFile(name) {
  if (!documents.has(name)) return;
  selectedFile = name;
  node('source-file').value = name;
  editor.swapDoc(documents.get(name));
  editor.refresh();
  markError();
}

function listFiles() {
  const files = node('source-file');
  files.replaceChildren(...[...documents.keys()].map(name => new Option(name, name)));
}

function load(state) {
  clearDiagnostic();
  design = state.design;
  documents = new Map(Object.entries(design.files).map(([name, source]) =>
    [name, new CodeMirror.Doc(source, name.endsWith('.cst') ? null : 'verilog')]));
  node('design-name').textContent = design.name;
  const fileState = fingerprint();
  savedFiles = state.unsaved ? null : fileState;
  compiledFiles = state.applied ? fileState : null;
  updateCatalog(state);
  listFiles();
  chooseFile(design.entry);
  attach(state.board);
  if (state.diagnostic) showDiagnostic(state.diagnostic);
  setBusy(false);
  updateStatus();
}

function clearDiagnostic() {
  if (issue?.file && documents.has(issue.file)) {
    documents.get(issue.file).removeLineClass(issue.line, 'background', 'compile-error-line');
  }
  issue = null;
  node('diagnostics').hidden = true;
  node('first-error').hidden = true;
  node('build-output').textContent = '';
}

function markError() {
  if (issue && issue.file === selectedFile) {
    editor.addLineClass(issue.line, 'background', 'compile-error-line');
  }
}

function showDiagnostic(text) {
  clearDiagnostic();
  const match = /([a-z0-9_.-]+\.(?:v|vh|sv|svh|cst)):(\d+)/i.exec(text);
  if (match && documents.has(match[1])) {
    issue = { file: match[1], line: Math.max(0, Number(match[2]) - 1) };
    node('first-error').hidden = false;
    markError();
  }
  node('build-output').textContent = text;
  node('diagnostics').hidden = false;
}

function compileDesign() {
  if (!design || busy) return;
  setRunning(false);
  node('status').textContent = 'Paused';
  clearDiagnostic();
  node('source-status').textContent = 'Compiling Verilog…';
  const files = contents();
  setBusy(true);
  ordered(async () => {
    try {
      const board = await request('/api/compile', { files });
      compiledFiles = JSON.stringify(files);
      attach(board);
    } catch (error) {
      showDiagnostic(error.message);
    } finally {
      setBusy(false);
      updateStatus();
    }
  });
}

function openDesign(kind, id) {
  if (busy) return;
  if (design && fingerprint() !== savedFiles &&
      !window.confirm('Open another design and discard these unsaved edits?')) {
    chooseCurrent();
    return;
  }
  setRunning(false);
  node('status').textContent = 'Paused';
  node('source-status').textContent = 'Opening design…';
  setBusy(true);
  ordered(async () => {
    try {
      load(await request('/api/open', { kind, id }));
    } catch (error) {
      showDiagnostic(error.message);
      chooseCurrent();
    } finally {
      setBusy(false);
      updateStatus();
    }
  });
}

function askName(title, label, button, value = '') {
  const dialog = node('name-dialog');
  const input = node('entry-name');
  node('name-title').textContent = title;
  node('name-label').textContent = label;
  node('confirm-name').textContent = button;
  input.value = value;
  dialog.returnValue = '';
  dialog.showModal();
  input.focus();
  input.select();
  return new Promise(resolve => {
    dialog.addEventListener('close', () => {
      resolve(dialog.returnValue === 'confirm' ? input.value.trim() : null);
    }, { once: true });
  });
}

async function saveDesign(asCopy) {
  if (!design || busy || node('name-dialog').open) return;
  const needsName = asCopy || design.kind !== 'saved';
  const name = needsName ? await askName('Save design', 'Design name', 'Save') : null;
  if (needsName && !name) return;
  const files = contents();
  setBusy(true);
  ordered(async () => {
    try {
      const state = await request('/api/save', name === null ? { files } : { files, name });
      design = state.design;
      savedFiles = JSON.stringify(files);
      node('design-name').textContent = design.name;
      updateCatalog(state);
    } catch (error) {
      showDiagnostic(error.message);
    } finally {
      setBusy(false);
      updateStatus();
    }
  });
}

async function addFile() {
  if (!design || busy || node('name-dialog').open) return;
  const name = await askName('Add source file', 'Filename', 'Add', 'logic.v');
  if (!name) return;
  if (!sourceName.test(name) || reserved.has(name.toLowerCase()) ||
      [...documents.keys()].some(file => file.toLowerCase() === name.toLowerCase())) {
    showDiagnostic('Choose an unused filename ending in .v, .sv, .vh or .svh');
    return;
  }
  documents.set(name, new CodeMirror.Doc('', 'verilog'));
  listFiles();
  chooseFile(name);
  updateStatus();
  editor.focus();
}

function suggestions(cm) {
  const cursor = cm.getCursor();
  const line = cm.getLine(cursor.line);
  const term = /[A-Za-z_][\w$]*$/.exec(line.slice(0, cursor.ch));
  const prefix = term?.[0] || '';
  const end = /^[\w$]*/.exec(line.slice(cursor.ch))[0].length;
  const options = new Map(keywords.map(label => [label, 'keyword']));
  for (const [name, doc] of documents) {
    if (!sourceName.test(name)) continue;
    const source = doc.getValue().replace(/\/\*[\s\S]*?\*\/|\/\/[^\n]*|"(?:[^"\\]|\\.)*"/g, '');
    const declarations = /\b(module|input|output|wire|reg|logic|parameter|localparam)\s+(?:(?:wire|reg|logic|integer|signed|unsigned)\s+)*(?:\[[^\]\n]+\]\s*)?([A-Za-z_][\w$]*)/g;
    for (const [, type, symbol] of source.matchAll(declarations)) options.set(symbol, type);
    for (const [symbol] of source.matchAll(/\b[A-Za-z_][\w$]*/g)) {
      if (!options.has(symbol)) options.set(symbol, 'identifier');
    }
  }
  const list = [...options.entries()]
    .filter(([symbol]) => symbol.startsWith(prefix) && symbol !== prefix)
    .sort(([a], [b]) => a.localeCompare(b))
    .slice(0, 80)
    .map(([text, type]) => ({ text, displayText: text + '  ·  ' + type }));
  for (const [label, text] of snippets) {
    if (label.startsWith(prefix)) list.unshift({ text, displayText: label + '  ·  snippet' });
  }
  return {
    list,
    from: CodeMirror.Pos(cursor.line, cursor.ch - prefix.length),
    to: CodeMirror.Pos(cursor.line, cursor.ch + end),
  };
}

function showSuggestions() {
  if (!busy && sourceName.test(selectedFile || '')) {
    editor.showHint({ hint: suggestions, completeSingle: false });
  }
}

editor.on('change', updateStatus);
editor.on('inputRead', (cm, change) => {
  clearTimeout(hintTimer);
  if (change.origin !== '+input') return;
  const cursor = cm.getCursor();
  if (/[A-Za-z_][\w$]+$/.test(cm.getLine(cursor.line).slice(0, cursor.ch))) {
    hintTimer = setTimeout(() => {
      if (cm.hasFocus() && !cm.state.completionActive) showSuggestions();
    }, 140);
  }
});
node('source-file').addEventListener('change', event => chooseFile(event.target.value));
node('design-picker').addEventListener('change', event => {
  if (event.target.value) openDesign(...event.target.value.split(':'));
});
node('new-design').addEventListener('click', () => openDesign('new'));
node('reload').addEventListener('click', compileDesign);
node('save-design').addEventListener('click', () => saveDesign(false));
node('save-as').addEventListener('click', () => saveDesign(true));
node('add-source').addEventListener('click', addFile);
node('suggest').addEventListener('click', () => {
  editor.focus();
  showSuggestions();
});
node('first-error').addEventListener('click', () => {
  if (!issue) return;
  chooseFile(issue.file);
  editor.setCursor(issue.line, 0);
  editor.focus();
});
window.addEventListener('beforeunload', event => {
  if (design && fingerprint() !== savedFiles) {
    event.preventDefault();
    event.returnValue = '';
  }
});

ordered(async () => load(await request('/api/workspace')));
