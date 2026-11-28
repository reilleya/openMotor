# -*- coding: utf-8 -*-
"""Lightweight display-layer translation layer for openMotor.

设计要点（见 plans/openmotor-zh-cn.md）：

1. **只翻显示，不碰数据。** ``motorlib`` 里写进 ``.ric`` 存档的值（``grain.geomName``、
   ``EnumProperty.values``、转换器的扩展名、单位符号）一律保持英文；本模块只负责
   把「给人看的字符串」换成中文。
2. **查不到就原样返回。** 任何漏译、新加文案、单位符号（``m``/``psi``）都不会炸，
   最多退化成英文。
3. **默认跟随系统语言**：系统是中文环境就用中文，其他环境保持原版英文；
   需要强制指定时用 ``OPENMOTOR_LANG=zh_CN`` / ``OPENMOTOR_LANG=en``。

用法::

    from ..i18n import tr, trf
    label = QLabel(tr('Diameter'))
    title = trf('Grain {}', gid + 1)
"""

import locale
import os

from . import i18n_zh

__all__ = [
    'LANG', 'is_chinese', 'tr', 'trf', 'grain_name', 'enum_label',
    'alert_level', 'alert_type', 'translate_details',
]

def _detect_language():
    """返回生效的语言代码：环境变量优先，否则按系统语言猜测。"""
    forced = os.environ.get('OPENMOTOR_LANG', '').strip()
    if forced:
        return forced

    tag = ''
    try:
        tag = locale.getlocale()[0] or ''
    except (ValueError, TypeError):
        tag = ''
    if not tag:
        try:
            tag = locale.getdefaultlocale()[0] or ''
        except (ValueError, TypeError):
            tag = ''

    # Windows 上简体中文可能返回 'Chinese (Simplified)_China' 之类，统一归一。
    lowered = tag.lower()
    if 'zh' in lowered or 'chinese' in lowered:
        return 'zh_CN'
    return tag or 'en'


#: 生效的语言代码，如 ``zh_cn`` / ``en``。
LANG = _detect_language().strip().lower().replace('-', '_')

#: 是否处于中文模式（所有查表函数的快速开关）
is_chinese = LANG.startswith('zh')


def tr(text):
    """把一条界面文案译成当前语言；查不到返回原文。"""
    if not is_chinese or not isinstance(text, str):
        return text
    if text in i18n_zh.STRINGS:
        return i18n_zh.STRINGS[text]
    # .ui 里的标签有时带尾随空格，容错一次 strip 后的精确匹配
    stripped = text.strip()
    if stripped != text and stripped in i18n_zh.STRINGS:
        return i18n_zh.STRINGS[stripped]
    return text


def trf(template, *args, **kwargs):
    """先翻译格式化模板再填充，例如 ``trf('Grain {}', 3)`` -> ``药柱 3``。"""
    if not is_chinese:
        return template.format(*args, **kwargs)
    translated = i18n_zh.TEMPLATES.get(template)
    if translated is None:
        translated = tr(template)
    return translated.format(*args, **kwargs)


def grain_name(geom_name):
    """药柱类型名的显示文案（``'Finocyl'`` -> ``'翼柱型 (Finocyl)'``）。

    注意：返回值**只用于显示**。取类型、写存档必须仍用原始的 ``geom_name``。
    """
    if not is_chinese:
        return geom_name
    return i18n_zh.GRAIN_NAMES.get(geom_name, geom_name)


def enum_label(value):
    """枚举值（端面包覆、偏好设置等）的显示文案，值本身保持不变。"""
    if not is_chinese:
        return value
    return i18n_zh.ENUM_LABELS.get(value, tr(value))


def alert_level(level_name):
    """告警级别名：Error / Warning / Message。"""
    if not is_chinese:
        return level_name
    return i18n_zh.ALERT_LEVELS.get(level_name, level_name)


def alert_type(type_name):
    """告警类型名：Geometry / Constraint / Value。"""
    if not is_chinese:
        return type_name
    return i18n_zh.ALERT_TYPES.get(type_name, type_name)


def translate_details(text):
    """处理 ``motorlib`` 里拼好的详情串（``'Length: 76.2 mm'`` -> ``'长度：76.2 mm'``）。

    只替换前缀，数值与单位原样保留。
    """
    if not is_chinese or not isinstance(text, str):
        return text
    for english, chinese in i18n_zh.DETAIL_PREFIXES.items():
        if text.startswith(english):
            text = chinese + text[len(english):]
            break
    for english, chinese in i18n_zh.DETAIL_TOKENS.items():
        if english in text:
            text = text.replace(english, chinese)
    return text
