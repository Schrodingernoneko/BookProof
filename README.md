# BookProof · 书校
<img width="1329" height="917" alt="6dd90c8bc2163b9cb775af9cb4c29d3c" src="https://github.com/user-attachments/assets/63c2f2f3-bec1-4634-9e3a-460e815c2f19" />

（使用截图）

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)　｜　1.0 · Windows x64

东亚传统古籍使用竖排排版，每一列从上往下读，各列从右往左排。如果是看香港和台湾出版的繁体中文书的读者，也常常会遇到这样的排法。

作为大陆读者，习惯了横排简体字，读这样的书会觉得很吃力。想在电脑上摘录一段文字，还得把分在几列里的句子接起来。读明治至昭和年间出版的竖排日文书，还得再过翻译这一关。

这就是我想做书校的原因。左边放原书影像，右边放横排译文。读到拿不准的地方，再看左边的原文。如果只想打印译文，可以单独导出「仅译文打印版 PDF」。

## 从影印本到对照本

日本国立国会图书馆的 [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) 已经能够识别竖排日语文字，分析版面与阅读顺序，并把扫描影像转换为可编辑的文字。对于竖排繁体中文，则使用 [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 的繁体中文竖排识别模型（`chi_tra_vert`）。

书校调用它们完成基础识别，在此基础上用 AI 模型校订原文、翻译全书，再由书校把原书影像和译文排成对照本。

<img width="2560" height="1392" alt="bca37953ed94efb6dc7d8109c094b802" src="https://github.com/user-attachments/assets/faf753c8-9d12-4831-880b-d8df0fbf2645" />

（校对截图）

- **校订。** 把跨列的整句接起来，再交给模型校订。遇到 OCR 识别置信度较低的字，还可以让本地视觉模型对照原图，结合上下文判断。AI 建议修改的字会用黄色标出。你可以采纳建议，也可以按 `F2` 自己改。译文里的黄色提示你回看相关段落，不会印进 PDF。
- **译书。** 翻译前，可以先让模型预读全书，再用 CSV 文件指定术语的译法，列出需要保留的原书用字。翻译时尽量按条文、段落和对白分段，并提醒模型辨认「擧／舉」等异体字。翻译法规时，如果译文的条号和原文对不上，书校会提示你复核。
- **换个读法。** 如果只是想换个排法读中文书，竖排繁中可以转成横排简中，反过来也能把横排简中排成从右往左读的竖版繁中。
- **截图翻译和日漫模式。** 按 `Ctrl+Alt+S` 框选截图，快捷键可改。「现代日漫」风格会按发言区域合并对白，参考相邻气泡判断整句并翻译。

## 先试两页

1. 安装 [uv](https://docs.astral.sh/uv/)，解压源码，双击 `BookProof.cmd`。首次启动通常需要联网，程序会准备 Python 3.12 环境和 NDLOCR-Lite 2.0，并调用 .NET Framework 4.x 的 C# 编译器。
2. 打开 PDF，选原文方向和页码。只做 OCR 可以直接开始。要校对或翻译，先在 [LM Studio](https://lmstudio.ai/) 加载模型、启动本地服务，再到书校连接模型，勾选「启用 AI」。
3. 确认阅读顺序和译文，再选「全书范围」→「开始推理 / 续跑」→「导出对照全文PDF」。

默认在本机模型处理。也可点「LM Studio」切换到 DeepSeek 或 OpenAI 调用 API key。云端会收到书籍文字、上下文、术语和提示词。

[使用手册](GUIDE.md) · [术语表](examples/terms.csv) · [保护词](examples/protected.csv) · [第三方说明](THIRD_PARTY.md)

## 许可证

书校的原创代码采用 [GNU AGPL v3.0（仅限第 3 版）](LICENSE)，原创文档采用 [CC BY 4.0](LICENSE-DOCS)。转载或改编文档时，请注明作者 [Schrodingernoneko](https://github.com/Schrodingernoneko/BookProof)、原文出处和许可协议，并说明所作修改。第三方内容按[各自的许可条款](THIRD_PARTY.md)使用。
