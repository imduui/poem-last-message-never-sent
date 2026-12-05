#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Writes the poem to /output/entry.txt. Stdlib only, no network,
no extra files.
"""

import os

POEM = """Drafts

At 2 a.m. I wrote it — all of it —
the apology, the I miss you, the please —
the blue light painting my ceiling
while the cursor blinked like a held breath,
and the words sat there, glowing, unclaimed.

My thumb hovered over send
the way you hover over a door
you have already decided not to knock on.
Delete. Delete. Delete.

The screen went dark. My face went with it.
Somewhere, in a server's cold drawer,
a ghost of that sentence still sits —
never read, never answered, never quite gone.

I tell myself the quiet was a kindness,
that some doors are better left unknocked.
But some nights the unsent message
types itself again in my chest,
word by word, backspace by backspace,
until morning finds me holding
a phone full of nothing
and a heart full of drafts."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)
        f.write("\n")


if __name__ == "__main__":
    main()
