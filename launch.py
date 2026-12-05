#!/usr/bin/python3
"""Start Mechstermination Force with its window creation check corrected on Wine."""
import hashlib
import os
from pathlib import Path
import sys
import tempfile

args = sys.argv[1:]
for index, arg in enumerate(args):
    if Path(arg).name.lower() != 'skrotd3d.exe':
        continue
    original = Path(arg)
    data = original.read_bytes()
    if hashlib.sha256(data).hexdigest() != 'befc422689b891945bfd451f15390a4dae295c088eeaab24eed6307fa655095d':
        break
    offset = 0xaa4b7
    old = bytes.fromhex('ff15cbdf160085c0753e')
    # CreateWindowExW returned HWND in RAX. Skip ShowWindow only on a null HWND.
    new = bytes.fromhex('4885c074439090909090')
    if data[offset:offset+len(old)] != old:
        break
    patched = data[:offset] + new + data[offset+len(old):]
    target = original.with_name('skrotd3d-ally.exe')
    if not target.is_file() or target.read_bytes() != patched:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
            out.write(patched)
            temp = out.name
        os.chmod(temp, 0o755)
        os.replace(temp, target)
    args[index] = str(target)
    break
os.execvp(args[0], args)
