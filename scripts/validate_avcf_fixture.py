#!/usr/bin/env python3
"""Validate core AVCF SSSP message ordering for a fixture file."""

from __future__ import annotations

import struct
import sys
from pathlib import Path

MAGIC = b"SY"
VERSION = 2
CALL_START = 0x02
CALL_END = 0x03
CALL_METADATA = 0x05
AUDIO_DATA = 0x06


def read_messages(path: Path) -> list[int]:
    data = path.read_bytes()
    pos = 0
    messages: list[int] = []
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated SSSP header")
        magic, version, msg_type, payload_len = struct.unpack_from("<2sBBI", data, pos)
        pos += 8
        if magic != MAGIC or version != VERSION:
            raise ValueError("invalid SSSP header")
        if pos + payload_len > len(data):
            raise ValueError("truncated SSSP payload")
        pos += payload_len
        messages.append(msg_type)
    return messages


def validate(messages: list[int]) -> None:
    expected = [CALL_START, AUDIO_DATA, CALL_METADATA, CALL_END]
    if messages != expected:
        raise ValueError("expected message order %r, got %r" % (expected, messages))


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_avcf_fixture.py FILE.avcf", file=sys.stderr)
        return 2
    messages = read_messages(Path(sys.argv[1]))
    validate(messages)
    print("ok: %s messages" % len(messages))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
