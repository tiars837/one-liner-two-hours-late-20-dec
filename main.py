"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up two hours late.
"""

import os
import shutil

MESSAGE = (
    "Boss, sorry, woke up two hours late. My cat sat on my phone "
    "and snoozed every alarm with her butt, looking proud. Leaving now!"
)

OUTPUT_DIR = "/output"
ENTRY_NAME = "entry.txt"


def clear_output(path):
    """Empty the output folder without removing the folder itself.

    The grader mounts /output, so deleting the directory would fail;
    only its contents are cleared.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert 1 <= len(MESSAGE) <= 180, "entry must fit the 1-180 character gate"
    assert len(MESSAGE.split()) <= 25, "entry must stay under 25 words"
    assert MESSAGE.strip(), "entry must not be only white space"
    clear_output(OUTPUT_DIR)
    entry_path = os.path.join(OUTPUT_DIR, ENTRY_NAME)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    with open(entry_path, encoding="utf-8") as handle:
        assert handle.read() == MESSAGE, "entry read-back mismatch"


if __name__ == "__main__":
    main()
