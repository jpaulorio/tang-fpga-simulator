"""Open examples, compile drafts, and store named designs locally."""
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import tempfile

from .simulator import ROOT, TARGETS, LabError, Simulator, design_sources, source_text

FILE_LIMIT = 256_000
PROJECT_LIMIT = 1_000_000
SOURCE_FILE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,63}\.(?:v|vh|sv|svh)")
DESIGN_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
STARTER = """module top (
    input wire btn1,
    input wire btn2,
    output wire led
);
    assign led = ~btn1;
endmodule
"""


def paths_for(target, chapter):
    spec = TARGETS[target]
    paths = design_sources(target, chapter)
    paths.extend(chapter / name for name in spec.get("assets", [])
                 if Path(name).suffix in {".vh", ".svh"})
    if not spec.get("pins"):
        paths.append(chapter / spec.get("constraints", f"{target}.cst"))
    return paths


def validate_files(target, chapter, files):
    if not isinstance(files, dict) or not 1 <= len(files) <= 32:
        raise LabError("A design needs 1–32 source files")
    if any(not isinstance(name, str) for name in files):
        raise LabError("Source filenames must be text")
    if len({name.casefold() for name in files}) != len(files):
        raise LabError("Source filenames must be unique")
    required = {path.name for path in paths_for(target, chapter)}
    missing = required - files.keys()
    if missing:
        raise LabError(f"Required sources are missing: {', '.join(sorted(missing))}")
    size = 0
    for name, contents in files.items():
        if (name not in required and
                (not SOURCE_FILE.fullmatch(name) or name.casefold() in {"wrapper.v", "gowin_video.v"})):
            raise LabError(f"Unsupported source name {name!r}")
        if not isinstance(contents, str) or "\x00" in contents:
            raise LabError(f"{name} must contain text")
        encoded_size = len(contents.encode())
        if encoded_size > FILE_LIMIT:
            raise LabError(f"{name} exceeds the 256 KB editor limit")
        size += encoded_size
    if size > PROJECT_LIMIT:
        raise LabError("The design exceeds the 1 MB editor limit")
    return files


def example_name(target):
    chapter = TARGETS[target]["chapter"]
    return f"{chapter[:2]} · {chapter[3:].replace('-', ' ').capitalize()} · {target}"


@dataclass
class Draft:
    target: str
    name: str
    chapter: Path
    files: dict
    kind: str = "example"
    slug: str = ""

    @classmethod
    def example(cls, target, chapter=None, edits=None):
        if not isinstance(target, str) or target not in TARGETS:
            raise LabError("Unknown tutorial example")
        chapter = chapter or ROOT / "upstream" / TARGETS[target]["chapter"]
        files = {path.name: source_text(path, edits or {}) for path in paths_for(target, chapter)}
        files.update(edits or {})
        return cls(target, example_name(target), chapter, files)

    def info(self):
        return {"target": self.target, "name": self.name, "kind": self.kind,
                "id": self.slug if self.kind == "saved" else self.target,
                "entry": paths_for(self.target, self.chapter)[0].name,
                "files": self.files}


class Workspace:
    def __init__(self, simulator, library=None):
        self.simulator = simulator
        self.library = library if library is not None else ROOT / "designs"
        self.draft = Draft.example(simulator.target, simulator.chapter, simulator.edits)
        self.applied = dict(self.draft.files)
        self.saved = dict(self.draft.files)
        self.diagnostic = None

    def catalog(self):
        saved = []
        paths = [] if self.library.is_symlink() else sorted(self.library.glob("*.json"))
        for path in paths:
            try:
                if path.is_symlink() or not DESIGN_ID.fullmatch(path.stem):
                    continue
                data = self.read_saved(path.stem)
                saved.append({"id": path.stem, "name": data.name})
            except (OSError, ValueError, LabError):
                continue
        return {"examples": [{"id": target, "name": example_name(target)} for target in TARGETS],
                "saved": saved}

    def info(self):
        return {"design": self.draft.info(), "board": self.simulator.info(),
                "unsaved": self.draft.files != self.saved, "diagnostic": self.diagnostic,
                "applied": self.draft.files == self.applied and
                self.draft.target == self.simulator.target and
                self.draft.chapter == self.simulator.chapter, **self.catalog()}

    def compile(self, files):
        self.draft.files = validate_files(self.draft.target, self.draft.chapter, files)
        previous = self.simulator
        replacement = Simulator(self.draft.target, self.draft.chapter, previous.sandbox,
                                previous.requested_backend, self.draft.files)
        try:
            replacement.__enter__()
        except (LabError, OSError, ValueError) as error:
            self.diagnostic = str(error)
            raise
        self.simulator = replacement
        self.applied = dict(self.draft.files)
        self.diagnostic = None
        previous.close()
        return replacement.info()

    def reload(self):
        previous = self.simulator
        replacement = Simulator(previous.target, previous.chapter, previous.sandbox,
                                previous.requested_backend, previous.edits)
        replacement.__enter__()
        self.simulator = replacement
        previous.close()
        return replacement.info()

    def open(self, kind, identifier=""):
        if kind == "example":
            draft = Draft.example(identifier)
        elif kind == "saved":
            draft = self.read_saved(identifier)
        elif kind == "new":
            draft = Draft.example("gate")
            draft.kind = "new"
            draft.name = "Untitled design"
            draft.files["gate.v"] = STARTER
        else:
            raise LabError("Choose a tutorial example or saved design")
        self.draft = draft
        self.saved = dict(draft.files)
        try:
            self.compile(draft.files)
        except (LabError, OSError, ValueError) as failure:
            self.diagnostic = str(failure)
        return self.info()

    def checked_path(self, slug):
        if (not isinstance(slug, str) or len(slug) > 64 or
                not DESIGN_ID.fullmatch(slug) or self.library.is_symlink()):
            raise LabError("Invalid design path")
        path = self.library / f"{slug}.json"
        if path.is_symlink():
            raise LabError("A design must be a regular file")
        return path

    def read_saved(self, slug):
        path = self.checked_path(slug)
        if not path.is_file():
            raise LabError("Saved design was not found")
        if path.stat().st_size > 2 * PROJECT_LIMIT:
            raise LabError("Saved design is too large")
        data = json.loads(path.read_text())
        target = data.get("target") if isinstance(data, dict) else None
        if not isinstance(target, str) or target not in TARGETS:
            raise LabError("Invalid saved design")
        chapter = ROOT / "upstream" / TARGETS[target]["chapter"]
        name = data.get("name")
        if not isinstance(name, str) or not 1 <= len(name) <= 64:
            raise LabError("Invalid design name")
        files = validate_files(target, chapter, data.get("files"))
        return Draft(target, name, chapter, files, "saved", slug)

    def save(self, files, name=None):
        draft = self.draft
        files = validate_files(draft.target, draft.chapter, files)
        update = name is None and draft.kind == "saved"
        if update:
            name, slug = draft.name, draft.slug
        else:
            if not isinstance(name, str) or not 1 <= len(name.strip()) <= 64:
                raise LabError("Enter a design name between 1 and 64 characters")
            name = name.strip()
            slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
            if not slug:
                raise LabError("Include a letter or number in the design name")
        destination = self.checked_path(slug)
        self.library.mkdir(parents=True, exist_ok=True)
        record = {"target": draft.target, "name": name, "files": files}
        with tempfile.NamedTemporaryFile("w", dir=self.library, delete=False) as handle:
            temporary = Path(handle.name)
            try:
                json.dump(record, handle, indent=2, ensure_ascii=False)
                handle.write("\n")
                handle.close()
                if update:
                    os.replace(temporary, destination)
                else:
                    try:
                        os.link(temporary, destination)
                    except FileExistsError as error:
                        raise LabError("A saved design already uses that name") from error
            finally:
                temporary.unlink(missing_ok=True)
        draft.name, draft.slug, draft.kind, draft.files = name, slug, "saved", files
        self.saved = dict(files)
        return self.info()
