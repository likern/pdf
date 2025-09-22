#!/user/bin/env python
# -*- coding: utf-8 -*-
# @Project  : PdfTable
# @File     : __init__.py
# @Author   : cycloneboy
# @Date     : 20xx/8/18 - 22:44

"""便捷导出 OCR 相关组件。

该包内的部分模型依赖 PyTorch。在缺少 PyTorch 的环境中，我们
仅暴露不需要 PyTorch 的轻量级工具，其它模块会在导入时自动跳过。
"""

from __future__ import annotations

import warnings

from .configuration_ocr_document import *  # type: ignore[F401,F403]
from .base_infer_task import *  # type: ignore[F401,F403]

_OPTIONAL_MODULES = [
    ("ocr_detection_task", "检测模型"),
    ("ocr_recognition_task", "识别模型"),
    ("ocr_table_structure_task", "表结构模型"),
    ("ocr_layout_task", "版面分析模型"),
    ("ocr_table_cell_task", "表格单元格模型"),
    ("ocr_pdf_text_task", "文本提取模型"),
    ("ocr_table_to_html_task", "表格转HTML模型"),
    ("ocr_to_html_task", "OCR转HTML模型"),
    ("modeling_ocr_pdf", "OCR建模"),
]


def _safe_import(module_name: str, description: str) -> None:
    """Import optional OCR submodules lazily.

    Args:
        module_name: 模块名称，不含当前包前缀。
        description: 人类可读描述，用于日志。
    """

    full_name = f"{__name__}.{module_name}"
    try:
        module = __import__(full_name, globals(), locals(), ["*"], 0)
    except ImportError as import_error:  # pragma: no cover - optional dependency
        warnings.warn(
            f"未能加载 {module_name}（{description}）：{import_error}. 相关能力将被跳过。",
            RuntimeWarning,
        )
        return

    exported = getattr(module, "__all__", None)
    if exported:
        for symbol in exported:
            globals()[symbol] = getattr(module, symbol)
    else:  # pragma: no cover - 模块未声明 __all__
        for symbol, value in module.__dict__.items():
            if not symbol.startswith("_"):
                globals()[symbol] = value


for module_name, desc in _OPTIONAL_MODULES:
    _safe_import(module_name, desc)


__all__ = [
    name
    for name in globals()
    if not name.startswith("_") and name not in {"warnings", "_OPTIONAL_MODULES", "_safe_import"}
]

