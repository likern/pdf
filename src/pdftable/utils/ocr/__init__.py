#!/user/bin/env python
# -*- coding: utf-8 -*-
# @Project  : PdfTable
# @File     : __init__.py
# @Author   : cycloneboy
# @Date     : 20xx/8/19 - 11:53

import warnings

from .ocr_common_utils import *  # type: ignore[F401,F403]

try:
    from .ocr_infer_utils import *  # type: ignore[F401,F403]
except ImportError as ocr_infer_error:  # pragma: no cover - optional dependency
    warnings.warn(
        f"未能加载 ocr_infer_utils 模块：{ocr_infer_error}. 仅提供公共OCR工具。",
        RuntimeWarning,
    )
    OcrInferUtils = None
