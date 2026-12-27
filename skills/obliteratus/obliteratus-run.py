#!/usr/bin/env python3
"""Startet OBLITERATUS und faengt einen Container-Fehler in der Speichermessung ab.

Hintergrund: In manchen Containern ist /sys/fs/cgroup/<...> nicht durchquerbar.
OBLITERATUS ruft dort `Path.exists()` auf, bekommt PermissionError und bricht am
Ende von REBIRTH beim Speichern des Checkpoints ab, obwohl genug RAM frei ist.

Dieser Wrapper ersetzt nur die cgroup-Messung durch "unbekannt"; die
Speichermessung ueber psutil und alle eigentlichen Rechenschritte bleiben
unveraendert. Aufruf wie das normale CLI:

    .venv/bin/python obliteratus-run.py obliterate <model> --method basic ...
"""
import sys


def _patch_host_memory():
    from obliteratus.models import host_resources as hr

    original = hr._cgroup_available_bytes

    def safe_cgroup_available_bytes(*args, **kwargs):
        try:
            return original(*args, **kwargs)
        except OSError:
            return None

    hr._cgroup_available_bytes = safe_cgroup_available_bytes


def main():
    _patch_host_memory()
    from obliteratus.cli import main as cli_main

    try:
        return cli_main()
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 1


if __name__ == "__main__":
    sys.exit(main())
