# Strategy

## The brief
One original poem, in English, at most 2000 characters, about the last
message the writer never sent. An AI judge compares poems in pairs and
weighs, in order: (1) how strongly the poem captures the feeling of the
unsent message, (2) craft — imagery, rhythm, language, (3) originality,
(4) fit to the theme. The gate requires 1–1000 characters of UTF-8 text,
so the poem is kept well under 1000 characters.

## Approach
- **Show, don't explain.** The poem never says "I was sad I didn't send
  it." Instead it stages the moment: 2 a.m., blue phone light, the cursor
  blinking like a held breath, the thumb hovering over send like a hand
  over a door already decided not to knock on.
- **One concrete, physical act carries the feeling.** The repeated
  "Delete. Delete. Delete." is the emotional centre — the small violence
  of erasing your own words. The unsent message then persists as a ghost
  in "a server's cold drawer": never read, never answered, never quite
  gone.
- **A fresh closing image.** The poem ends on the contrast "a phone full
  of nothing / and a heart full of drafts" — the drafts folder as a place
  the heart keeps living in.
- **Form:** free verse, four stanzas, short lines with a steady rhythm,
  so the poem feels controlled and alive when read aloud.

## Revision
The first draft was revised once: a flat opening line ("then watched the
cursor blink") became a sensory image ("the blue light painting my
ceiling / while the cursor blinked like a held breath"), and the
explanatory middle ("I tell myself you wouldn't have wanted it") became
the more felt "I tell myself the quiet was a kindness, / that some doors
are better left unknocked."

## Entry program
`main.py` is Python 3.13, standard library only, no network, no extra
files: it writes the poem (772 characters) to `/output/entry.txt` and
exits 0. Verified locally and as user `nobody`.
