import base64
import hashlib
import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def load_payload():
    # The sandbox has no network, so the rendered PNG travels with the repo as base64 modules.
    # Importing art_N needs the repo dir on sys.path, which python3 -P -s does not add.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import art_1
    import art_2
    import art_3
    import art_4
    import art_5
    import art_6
    import art_7
    import art_8

    return "".join(
        m.CHUNK for m in (art_1, art_2, art_3, art_4, art_5, art_6, art_7, art_8)
    )


def decode_png(payload):
    data = base64.b64decode(payload)
    if data[:8] != PNG_SIGNATURE:
        print("error: payload is not a PNG", file=sys.stderr)
        raise SystemExit(1)
    return data


def resolve_output():
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    data = decode_png(load_payload())
    out_path = resolve_output()
    with open(out_path, "wb") as f:
        f.write(data)
    print(len(data), hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
