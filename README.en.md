# BookProof · 书校

[简体中文](README.md) · [日本語](README.ja.md) · **English**　｜　1.0 · Windows x64

In traditional East Asian books, you read each column from top to bottom, starting on the right and working your way left. Many books published in Hong Kong and Taiwan in Traditional Chinese still follow this convention.

As a reader from mainland China, I’m used to reading Simplified Chinese in horizontal lines. I find vertical text hard going. Even copying a passage into a document on my computer means piecing together sentences that run across several columns. When I read Japanese books published between the Meiji and Shōwa eras, there’s the added work of translating them.

That’s why I built BookProof. The scanned page sits on the left, with the translation laid out horizontally on the right. If I’m unsure about a passage, I can glance back at the original. If you just want to print the translation, you can export it as a separate PDF.

## From scans to a side-by-side edition

For vertical Japanese text, BookProof uses [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite), developed by Japan’s National Diet Library. It analyzes the page layout, determines the reading order, and turns scanned text into editable text. For vertical Traditional Chinese, BookProof uses the `chi_tra_vert` model from [Tesseract OCR](https://github.com/tesseract-ocr/tesseract).

After OCR, you can use an AI model to proofread the recognized text and translate the whole book. BookProof then lays out the scanned pages and the translation side by side.

<img width="2560" height="1392" alt="BookProof showing a scanned Japanese book on the left and the corresponding text selected for proofreading on the right" src="https://github.com/user-attachments/assets/faf753c8-9d12-4831-880b-d8df0fbf2645" />

- **Proofreading.** BookProof joins sentences that span several columns before passing them to the model. When OCR confidence is low, a local vision model can check the character against the scan and the surrounding text. Suggested changes appear in yellow. Accept a suggestion or press `F2` to make your own correction. Yellow highlights in the translation mark passages worth checking. They won’t appear in the PDF.
- **Whole-book translation.** You can have the model read through the book first. Use CSV files to specify how to translate terms and which characters to keep as printed. BookProof tries to keep individual articles, paragraphs, and lines of dialogue intact and prompts the model to distinguish variant characters such as 擧 and 舉. When translating legislation, it flags any mismatch between article numbers in the original and the translation.
- **Changing the layout.** You can convert vertical Traditional Chinese to horizontal Simplified Chinese, or go the other way and set Traditional Chinese in vertical columns running from right to left.
- **Screenshot translation and manga.** Press `Ctrl+Alt+S` and drag to select an area of the screen. You can change the shortcut. The Modern Japanese Manga preset (「现代日漫」) groups dialogue by speech region and uses neighboring bubbles to work out where a sentence ends before translating it.

## Try two pages first

The Chinese labels below match the screenshot.

1. Install [uv](https://docs.astral.sh/uv/), extract the source archive, and double-click `BookProof.cmd`. The first launch usually requires an internet connection. BookProof sets up a Python 3.12 environment and NDLOCR-Lite 2.0 and calls the C# compiler included with .NET Framework 4.x.
2. Open a PDF, choose the original text direction, and select two pages. For OCR alone, you can start right away. For proofreading or translation, first load a model in [LM Studio](https://lmstudio.ai/) and start the local server. In BookProof, connect to the model and check Enable AI (「启用 AI」).
3. Check the reading order and translation. Select Entire book (「全书范围」), then Start / Resume (「开始推理 / 续跑」). Once processing finishes, export the full side-by-side PDF (「导出对照全文PDF」).

By default, the model runs on your computer. To use DeepSeek or OpenAI instead, click “LM Studio” to switch providers and enter your API key. **If you use a cloud provider, it receives the book text, surrounding context, terminology, and prompts.**

[User guide](GUIDE.md) · [Glossary](examples/terms.csv) · [Protected terms](examples/protected.csv) · [Third-party notices](THIRD_PARTY.md)

## License

BookProof’s original code is licensed under [GNU AGPL v3.0 only](LICENSE). Original documentation is licensed under [CC BY 4.0](LICENSE-DOCS). When sharing or adapting the documentation, credit [Schrodingernoneko](https://github.com/Schrodingernoneko/BookProof), link to the source and license, and indicate any changes. [Third-party materials](THIRD_PARTY.md) retain their own terms.
