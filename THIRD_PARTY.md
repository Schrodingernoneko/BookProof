# 第三方声明（发布前核对）
- NDLOCR-Lite：日本国立国会图书馆 National Diet Library, Japan；https://github.com/ndl-lab/ndlocr-lite 。上游程序 CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ 。书校通过自编桥调用安装时获取的原版程序，未修改或随源码包分发上游程序及权重。请查阅上游 LICENCE、LICENCE_DEPENDENCIES。上游明确要求使用配套训练模型时遵守 DINOv3 条款 https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md 。安装、使用和再分发前请核对适用条件。
- PyMuPDF https://github.com/pymupdf/PyMuPDF ：AGPL-3.0 或商业授权。公开分发前应核查整个组合的授权与对应源代码提供义务。
- Pillow https://github.com/python-pillow/Pillow ：请参阅上游 LICENSE。
本候选包未为书校自身指定开源许可证。仅用于本地测试，未完成再分发审查。

- OpenCC Python reimplementation 0.1.7: https://pypi.org/project/opencc-python-reimplemented/ ，依赖在安装时获取；请核查代码、字典及上游 OpenCC 许可。

- Tesseract OCR 和 tessdata（Apache-2.0）：https://github.com/tesseract-ocr/tesseract 和 https://github.com/tesseract-ocr/tessdata 。可选外部命令及语言包，由用户自行安装，不随包分发。
