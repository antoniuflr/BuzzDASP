#!/usr/bin/env python3
"""Replay one exported audit case using ngspice from the active KiCad installation."""

import argparse
import ctypes
import ctypes.util
import glob
import os
from pathlib import Path
import tempfile


def find_ngspice():
    configured = os.environ.get("NGSPICE_LIBRARY")
    if configured:
        return configured
    bundled = glob.glob("/tmp/.mount_kicad*/shared/lib/libngspice.so.*")
    if bundled:
        return sorted(bundled)[0]
    system = ctypes.util.find_library("ngspice")
    if system:
        return system
    raise RuntimeError("Open KiCad or set NGSPICE_LIBRARY to the shared ngspice library.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="Case directory name under verification/cases")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    case = (base / "cases" / args.case).resolve()
    if case.parent != (base / "cases").resolve() or not (case / "test.cir").is_file():
        parser.error("Choose an existing case directory under verification/cases.")

    output = Path(tempfile.mkdtemp(prefix="buzz-dasp-" + case.name + "-"))
    messages = []
    library_path = find_ngspice()
    library = ctypes.CDLL(library_path)
    callback_type = ctypes.CFUNCTYPE(
        ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p
    )

    @callback_type
    def receive(text, identifier, user_data):
        messages.append(text.decode(errors="replace"))
        return 0

    library.ngSpice_Init(receive, None, None, None, None, None, None)
    model_directories = [
        Path(library_path).parent / "ngspice",
        Path("/usr/lib/ngspice"),
        Path("/usr/local/lib/ngspice"),
    ]
    model_directory = next(
        (directory for directory in model_directories if (directory / "analog.cm").is_file()),
        None,
    )
    if model_directory is None:
        raise RuntimeError("The ngspice XSPICE code-model directory was not found.")

    def command(text):
        library.ngSpice_Command(text.encode())

    for model in sorted(model_directory.glob("*.cm")):
        command("codemodel " + str(model))
    command("set ngbehavior=kiltpsa")
    os.chdir(case)
    command("source test.cir")
    command("run")
    command("set filetype=binary")
    command("write " + str(output / "data.raw"))
    (output / "ngspice.log").write_text("\n".join(messages) + "\n")

    failures = [
        message for message in messages
        if "Error:" in message or "simulation(s) aborted" in message
    ]
    if failures:
        print("\n".join(failures[-5:]))
    print("Log", output / "ngspice.log")
    print("Waveforms", output / "data.raw")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
