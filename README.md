# Alpöge–Claude vs OpenAI: comparing two AI-assisted proof corpora

This is a comparison of two public repositories, each of which claims proofs of abc, Vojta, the extended Riemann hypothesis and Zilber–Pink:

- [AndrewVSutherland/alpoge-anon-claude](https://github.com/AndrewVSutherland/alpoge-anon-claude) (the Alpöge–Claude corpus, Lean only)
- [openai/math](https://github.com/openai/math) (the OpenAI corpus, Lean and TeX)

The work is based on local checkouts made on 16 December 2026. It compares the statements and arguments as each repository presents them. It doesn't judge whether any proof is correct, and nothing in either repository was built or run.

**Main finding:** both abc proofs follow the same route up to and including the construction of a Witt-vector auxiliary polynomial. After that they finish in unrelated ways. In each corpus, all four headline proofs rely on a single shared tensor foundation.

## Contents

| Folder | What's in it |
|---|---|
| [`reports/`](reports) | The full comparison report, as Markdown and as Word (`.docx`), and the converter script `md2docx.py` |
| [`research_notes/`](research_notes) | Notes per topic (abc, ERH, Vojta and Bombieri–Lang, Zilber–Pink, tensor foundations, scope), plus an abc deep dive for each corpus |
| [`infographic/`](infographic) | Two static infographics, each as an HTML source and a rendered PNG |
| [`video/`](video) | A 76-second silent explainer of the two abc proofs (`abc-proofs-explainer.mp4`, 1920×1080), its HTML animation source, and the renderer |
| [`analysis/`](analysis) | Scripts for the import and declaration closures, their outputs, bibliography extracts from the OpenAI preprints, and the list of source links that were read |

## Re-rendering the video

`video/render_frames.mjs` opens the animation in headless Chrome over the DevTools protocol, captures a screenshot for each frame and pipes the frames into ffmpeg, so no PNGs are written to disk. It needs Node 22 or later, Google Chrome in `/Applications`, and ffmpeg at `/opt/homebrew/bin/ffmpeg`:

```bash
node video/render_frames.mjs video/abc-proofs-animation.html unused 30 "" video/abc-proofs-explainer.mp4
```

Pass comma-separated times as the fourth argument and leave out the fifth to write single stills to the folder named in the second argument.

## Notes on the analysis scripts

The scripts in `analysis/scripts/` were written for one-off use. They expect checkouts of the two source repositories at hard-coded temporary paths, so edit those paths before running them. Copies of the third-party repositories are deliberately not included; follow the links above instead.
