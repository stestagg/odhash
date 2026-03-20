import hashlib
import struct
from typing import Protocol

from . import parse

class HashProto(Protocol):
    def digest(self) -> bytes: ...


def hash(inp: str | bytes | HashProto, algo=hashlib.sha256, words=4) -> str:
    if isinstance(inp, str):
        inp = inp.encode()
    if isinstance(inp, bytes):
        inp = algo(inp)
    digest = inp.digest()

    wordlist = parse.get_wordlist()
    n = len(wordlist)
    indices = struct.unpack_from(f">{words}H", digest)
    return "-".join(wordlist[i % n] for i in indices)
