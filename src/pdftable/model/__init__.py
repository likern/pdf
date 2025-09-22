#!/usr/bin/env python
# -*- coding: UTF-8 -*-
# @Project ：PdfTable 
# @File    ：__init__.py
# @Author  ：cycloneboy
# @Date    ：20xx/6/21 13:54

import warnings

try:
    from .center_net import *  # type: ignore[F401,F403]
except ImportError as center_net_error:  # pragma: no cover - optional dependency
    warnings.warn(
        f"未能加载 center_net 模块：{center_net_error}. 相关功能将被跳过。",
        RuntimeWarning,
    )

try:
    from .convnext_vit import *  # type: ignore[F401,F403]
except ImportError as convnext_error:  # pragma: no cover - optional dependency
    warnings.warn(
        f"未能加载 convnext_vit 模块：{convnext_error}. 相关功能将被跳过。",
        RuntimeWarning,
    )

try:
    from .lore import *  # type: ignore[F401,F403]
except ImportError as lore_error:  # pragma: no cover - optional dependency
    warnings.warn(
        f"未能加载 lore 模块：{lore_error}. 相关功能将被跳过。",
        RuntimeWarning,
    )

try:
    from .db_net import *  # type: ignore[F401,F403]
except ImportError as db_net_error:  # pragma: no cover - optional dependency
    warnings.warn(
        f"未能加载 db_net 模块：{db_net_error}. 相关功能将被跳过。",
        RuntimeWarning,
    )

from .pdf_table import *


