#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: writes one committed Bitcoin price call.

The call: Bitcoin reclaims $48,000 by Sunday. The $46,000 break flushed
weak longs, and spot buyers are stepping in under $45,000.
Direction, level and timeframe in one sentence, with the mechanism behind
the bounce named, not just the drop extrapolated.
"""
import os
import shutil

ENTRY = "Bitcoin reclaims $48,000 by Sunday: the $46,000 break flushed weak longs, and spot buyers are stepping in under $45,000."

def main():
    out = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    # Clear only the contents of OUT, never the directory itself.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = ENTRY
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
