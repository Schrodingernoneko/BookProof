# BookProof · 书校

[简体中文](README.md) · [日本語](README.ja.md) · **English**　｜　1.0 · Windows x64

A Chinese translation of an old Japanese law said members of parliament were *selected*. Shouldn’t that be *elected*? The scan said 選擧. Elected.

I built BookProof so checking a word like that takes a glance. **The scan stays on the left, the translation on the right.** Export a side-by-side PDF and every page stays paired. If you’re printing a reading copy, you can save just the translation.

Read vertical or horizontal Chinese and Japanese, including older Japanese printed horizontally from right to left. Translate into Simplified or Traditional Chinese, Japanese or English.

## From scan to reading copy

[NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite), developed by Japan’s National Diet Library, handles vertical text recognition, layout analysis and reading order. BookProof picks up from there.

- **Check the text.** BookProof joins sentences across columns before proofreading. A local vision model can inspect a crop of a doubtful character. Both applied and pending AI suggestions appear in yellow. Press `F2` to edit. Yellow in the translation points to a passage worth checking. The highlights stay out of the PDF.
- **Translate a book.** Let the model preview the book first, or import a CSV of preferred translations and words to leave alone. BookProof looks for article, paragraph and dialogue boundaries, prompts the model to account for historical forms like 擧 and 舉, and flags mismatched article numbers.
- **Change the layout.** Turn vertical Traditional Chinese into horizontal Simplified Chinese, or go the other way and set the columns from right to left. Neither needs a language model.
- **Grab a line.** Select a region with `Ctrl+Alt+S` or set your own shortcut. Manga mode groups dialogue by speech region and uses neighboring bubbles for context. It leaves the artwork alone.

## Try two pages first

1. Install [uv](https://docs.astral.sh/uv/), extract the source and double-click `BookProof.cmd`. First launch sets up Python 3.12 and NDLOCR-Lite 2.0. You’ll usually need internet access and the .NET Framework 4.x C# compiler.
2. Open a PDF, choose the source language and reading direction, and select two pages. OCR works on its own. For AI proofreading or translation, load a model in [LM Studio](https://lmstudio.ai/), start its local server, then connect in BookProof and enable AI.
3. Check the reading order and translation before processing the whole book and exporting the parallel PDF.

Processing is local by default. The **LM Studio** button also lets you choose DeepSeek or OpenAI. These services receive book text, context, terminology and prompts, but not the PDF or images. API charges may apply.

[Guide (Chinese)](GUIDE.md) · [Glossary](examples/terms.csv) · [Protected words](examples/protected.csv) · [Third-party notices (Chinese)](THIRD_PARTY.md)
