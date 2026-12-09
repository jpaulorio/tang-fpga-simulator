"""Apply child resource limits before executing a simulator or build tool."""
import os
import resource
import sys

for name, limit in {
    "RLIMIT_CPU": 600,
    "RLIMIT_FSIZE": 16 * 1024 * 1024,
    "RLIMIT_NOFILE": 64,
    "RLIMIT_AS": 2 * 1024**3,
    "RLIMIT_NPROC": 1024,
}.items():
    if not hasattr(resource, name) or (sys.platform == "darwin" and name == "RLIMIT_AS"):
        continue
    kind = getattr(resource, name)
    _, hard = resource.getrlimit(kind)
    resource.setrlimit(kind, (limit if hard == resource.RLIM_INFINITY else min(limit, hard), hard))
os.execv(sys.argv[1], sys.argv[1:])
