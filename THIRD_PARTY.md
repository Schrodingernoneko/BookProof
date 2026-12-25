# 第三方组件与许可

BookProof · 书校 © 2026 Schrodingernoneko。原创代码采用 [AGPL-3.0-only](LICENSE)，原创文档采用 [CC BY 4.0](LICENSE-DOCS)。这些许可不替代第三方程序、模型、字典、书籍或图像的使用条款。

## OCR 与模型

- [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) 由日本国立国会图书馆（National Diet Library, Japan）开发。原程序采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。书校通过自编桥接程序调用安装时获取的原版程序，源码包不含该程序或权重。请查阅上游 LICENCE、LICENCE_DEPENDENCIES。使用配套训练模型时还须遵守 [DINOv3 条款](https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md)。
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 和 [tessdata](https://github.com/tesseract-ocr/tessdata) 采用 Apache-2.0。用户自行安装外部命令和语言包，书校源码包不包含这些文件。

## Python 依赖

- [PyMuPDF](https://github.com/pymupdf/PyMuPDF)：GNU AGPL v3 或商业许可。按 AGPL 分发时须遵守相应的源代码提供等义务。
- [Pillow](https://github.com/python-pillow/Pillow)：适用上游提供的 [LICENSE](https://github.com/python-pillow/Pillow/blob/main/LICENSE)。
- [opencc-python-reimplemented 0.1.7](https://pypi.org/project/opencc-python-reimplemented/)：安装时获取。代码、字典及 [OpenCC](https://github.com/BYVoid/OpenCC) 资源分别以各自的许可和声明为准。

重新打包或分发第三方组件时，请保留相应的版权和许可声明，并核对所用版本的分发条件。
