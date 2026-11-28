# -*- coding: utf-8 -*-
"""Simplified Chinese (zh_CN) string tables for openMotor.

纯数据模块：只放「英文原文 -> 中文译文」的映射，不含任何逻辑。
翻译改动只需编辑本文件；`uilib/i18n.py` 负责查表与降级。

术语依据：《固体火箭发动机设计》（天弓动力译本）用词 ——
药柱 / 药型 / 内孔 / 肉厚 / 燃面 / 退移 / 端面包覆 / 体积装填 / 喉部 / 喷管 /
翼柱型 / 星型 / 套装管状 / 端面燃烧。
"""

LANGUAGE = 'zh_CN'

# ---------------------------------------------------------------------------
# 通用文案：属性名、单位类别、通道名、菜单/按钮、对话框、工具、转换器、告警句
# ---------------------------------------------------------------------------
STRINGS = {
    # --- 药柱 / 喷管 / 推进剂 / 发动机配置 属性名 -------------------------
    'Diameter': '直径',
    'Length': '长度',
    'Inhibited ends': '端面包覆',
    'Core Diameter': '内孔直径',
    'Core diameter': '内孔直径',
    'Core offset': '内孔偏心距',
    'Forward Core Diameter': '前端内孔直径',
    'Aft Core Diameter': '后端内孔直径',
    'Core geometry': '内孔几何（DXF）',
    'DXF Unit': 'DXF 单位',
    'Number of fins': '翼片数量',
    'Fin width': '翼片宽度',
    'Fin length': '翼片长度',
    'Inverted fins': '翼片方向反向',
    'Number of points': '星角数量',
    'Point length': '星角长度',
    'Point base width': '星角底宽',
    'Slot width': '槽宽',
    'Slot length': '槽长',
    'Slot offset': '槽偏心距',
    'Rod Diameter': '芯棒直径',
    'Support Diameter': '支撑直径',
    'Throat Diameter': '喉部直径',
    'Exit Diameter': '出口直径',
    'Efficiency': '效率',
    'Divergence Half Angle': '扩张半角',
    'Convergence Half Angle': '收敛半角',
    'Throat Length': '喉部长度',
    'Slag Buildup Coefficient': '渣沉积系数',
    'Throat Erosion Coefficient': '喉部烧蚀系数',
    'Name': '名称',
    'Density': '密度',
    'Properties': '性能参数',
    'Minimum Pressure': '最小压强',
    'Maximum Pressure': '最大压强',
    'Burn rate Coefficient': '燃速系数',
    'Burn rate Exponent': '燃速指数 n',
    'Specific Heat Ratio': '比热比',
    'Combustion Temperature': '燃烧温度',
    'Exhaust Molar Mass': '排气摩尔质量',
    'Characteristic Velocity': '特征速度',

    # --- 发动机配置（MotorConfig）属性名 ---------------------------------
    'Maximum Allowed Pressure': '最大允许压强',
    'Maximum Allowed Mass Flux': '最大允许质量流密度',
    'Maximum Allowed Core Mach Number': '最大允许内孔马赫数',
    'Minimum Allowed Port/Throat Ratio': '最小允许通道-喉部面积比',
    'Flow Separation Warning Threshold': '流动分离预警阈值',
    'Web Burnout Threshold': '肉厚燃尽阈值',
    'Thrust Burnout Threshold': '推力燃尽阈值',
    'Simulation Timestep': '仿真时间步长',
    'Ambient Pressure': '环境压强',
    'Grain Map Dimension': '药柱栅格分辨率',
    'Separation Pressure Ratio': '分离压比',

    # --- 结果通道名 -------------------------------------------------------
    'Time': '时间',
    'Kn': 'Kn',
    'Chamber Pressure': '燃烧室压强',
    'Thrust': '推力',
    'Propellant Mass': '装药质量',
    'Volume Loading': '装填率',
    'Mass Flow': '质量流量',
    'Mass Flux': '质量流密度',
    'Regression Depth': '退移深度',
    'Web': '肉厚',
    'Nozzle Exit Pressure': '喷管出口压强',
    'Change in Throat Diameter': '喉部直径变化量',
    'Core Mach Number': '内孔马赫数',
    'Burn Rate Coefficient': '燃速系数',
    'Nozzle Slag Coefficient': '渣沉积系数',
    'Nozzle Erosion Coefficient': '喉部烧蚀系数',

    # --- 单位类别（preferences 里的 EnumProperty 显示名）-----------------
    'Volume': '体积',
    'Velocity': '速度',
    'Force': '力',
    'Impulse': '冲量',
    'Pressure': '压强',
    'Mass': '质量',

    # --- 工具（uilib/tools/*.py）名与描述 --------------------------------
    'Motor Diameter': '发动机直径',
    'Use this tool to set the diameter of all grains in the motor.':
        '用此工具统一设置发动机内所有药柱的直径。',
    'Nozzle Expansion': '喷管扩张优化',
    'Use this tool to set the nozzle exit diameter to optimize expansion for your configured ambient pressure.':
        '用此工具设置喷管出口直径，使喷管在当前环境压强下达到最佳膨胀。',
    'Initial Kn': '初始 Kn',
    'Use this tool to set the nozzle throat to achieve a specific Kn at startup.':
        '用此工具设置喷管喉部，使点火时刻达到指定的 Kn。',
    'Max Kn': '最大 Kn',
    'Use this tool to set the nozzle throat to keep the Kn below a certain value during the burn.':
        '用此工具设置喷管喉部，使燃烧过程中 Kn 不超过指定值。',
    'Max Pressure': '最大压强',
    'Use this tool to set the nozzle throat to keep the chamber pressure below a certain value during the burn.':
        '用此工具设置喷管喉部，使燃烧过程中燃烧室压强不超过指定值。',
    'Neutral BATES Geometry': '中性 BATES 药型',
    'Use this tool to generate the geometry for a neutral BATES motor of a specified diameter and length. '
    'The length field should be the total length that the propellant fits into, including spacers.':
        '用此工具按指定直径与长度生成中性燃烧的 BATES 药柱几何。'
        '长度应填入推进剂可占用的总长度（含间隔件）。',
    'Nozzle Erosion/Slag Coefficient': '喷管烧蚀/渣沉积系数',
    'Use this tool to back-calculate the throat erosion or slag buildup coefficient from a measured post-firing '
    'throat diameter. If the throat grew, the erosion coefficient will be set (and slag cleared). If the throat '
    'shrank, the slag buildup coefficient will be set (and erosion cleared).':
        '用实测的试车后喉部直径反算喉部烧蚀或渣沉积系数。'
        '若喉部变大，则设置烧蚀系数（并清除渣沉积）；若喉部变小，则设置渣沉积系数（并清除烧蚀）。',
    'Post-Fire Throat Diameter': '试车后喉部直径',
    'Convergence Threshold': '收敛阈值',
    'Propellant length': '装药长度',
    'Propellant diameter': '装药直径',
    'Grain spacer length': '药柱间隔长度',

    # --- 转换器（导入/导出）名与描述 -------------------------------------
    'BurnSim File': 'BurnSim 文件',
    'Loads motor files for BurnSim 3.0': '载入 BurnSim 3.0 的发动机文件',
    'Exports the current motor for use in BurnSim 3.0': '导出当前发动机，供 BurnSim 3.0 使用',
    'Current motor must have a propellant set to export as a BurnSim file.':
        '当前发动机必须选定推进剂才能导出为 BurnSim 文件。',
    'CSV File': 'CSV 文件',
    'Exports the results of a simulation in a csv.': '把仿真结果导出为 CSV 文件。',
    'Comma separated value file': '逗号分隔值文件',
    'Must have run a simulation to export a .CSV file.': '必须先运行仿真才能导出 .CSV 文件。',
    'ENG File': 'ENG 文件',
    'Exports the results of a simulation in the RASP ENG format': '把仿真结果导出为 RASP ENG 格式',
    'RASP Files': 'RASP 文件',
    'Must have run a simulation to export a .ENG file.': '必须先运行仿真才能导出 .ENG 文件。',
    'Image File': '图像文件',
    'Exports the results of a simulation in a graph.': '把仿真结果导出为曲线图。',
    'Portable network graphic': 'PNG 图像',
    'Must have run a simulation to export a .PNG file.': '必须先运行仿真才能导出 .PNG 文件。',
    'Requirement not met!': '条件不满足！',
    'Export to \'{}\' failed:': '导出到「{}」失败：',
    'Import of \'{}\' failed:': '导入「{}」失败：',
    'Export {}': '导出{}',
    'Import {}': '导入{}',

    # --- 主窗口 / 通用控件 -----------------------------------------------
    'Type': '类型',
    'Details': '详情',
    'Edit': '编辑',
    'Copy': '复制',
    'Delete': '删除',
    'New': '新建',
    'Add Grain': '添加药柱',
    'Propellant Editor': '推进剂编辑器',
    'Motor Statistics': '发动机性能统计',
    'Motor Designation:': '发动机型号：',
    'Delivered ISP:': '实际比冲：',
    'Peak Pressure:': '峰值压强：',
    'Peak Kn:': '峰值 Kn：',
    'Burn Time:': '燃烧时间：',
    'Impulse:': '总冲：',
    'Propellant Dimensions:': '装药尺寸：',
    'Peak Mass Flux:': '峰值质量流密度：',
    'Port/Throat Ratio:': '通道-喉部面积比：',
    'Initial Kn:': '初始 Kn：',
    'Average Pressure:': '平均压强：',
    'Propellant Mass:': '装药质量：',
    'Volume Loading:': '装填率：',
    'Ideal Thrust Coefficient:': '理想推力系数：',
    'Delivered Thrust Coefficient:': '实际推力系数：',
    'ISP:': '比冲：',
    'Results': '结果',
    'Simulation Output': '仿真输出',
    'Simulating': '仿真中',
    'Running simulation...': '正在运行仿真……',
    'All errors must be resolved to view simulation results.': '必须解决所有错误后才能查看仿真结果。',
    'Level': '级别',
    'Location': '位置',
    'Consumed': '已消耗',
    'Remaining': '剩余',
    'Port': '内孔',
    'Mass Flow (Port)': '质量流量（内孔）',
    'Mass Flux (Port)': '质量流密度（内孔）',
    'Channels': '通道',
    'X Axis': 'X 轴',
    'Y Axis': 'Y 轴',
    'Apply': '应用',
    'Cancel': '取消',
    'Select': '选择',
    'Load core geometry': '载入内孔几何',
    'DXF Files (*.dxf *.DXF)': 'DXF 文件 (*.dxf *.DXF)',
    'Load motor': '打开发动机文件',
    'Save motor': '保存发动机文件',
    'Motor Files (*.ric)': '发动机文件 (*.ric)',
    'The current file has unsaved changes. Close without saving?': '当前文件有未保存的修改，是否不保存就关闭？',
    'Close without saving?': '不保存就关闭？',
    'Close without saving current propellant?': '关闭前不保存当前推进剂？',
    'An error occurred while saving the file: ': '保存文件时出错：',
    'An error occurred while loading the file: ': '打开文件时出错：',
    'New propellant added': '已添加新推进剂',
    'Add Pressure Range': '添加压强区间',
    'Remove Pressure Range': '删除压强区间',

    # --- 关于对话框（HTML，保留原 <p>/<a> 结构，### 为版本号占位）--------
    '<html><head/><body><p>openMotor ###</p><p>Released under the GNU GPL V3 License.</p>'
    '<p><a href="https://github.com/reilleya/openMotor"><span style=" text-decoration: underline; '
    'color:#0000ff;">https://github.com/reilleya/openMotor</span></a></p><p><br/>Warning: Rocket motors '
    'can be dangerous! Always verify calculations before testing a motor, <br/>and test far enough away '
    'from people and structures to avoid damage. The results from this<br/>program are provided as an '
    'estimate and come with no guarantees.</p></body></html>':
        '<html><head/><body><p>openMotor ###</p><p>依据 GNU GPL V3 许可协议发布。</p>'
        '<p><a href="https://github.com/reilleya/openMotor"><span style=" text-decoration: underline; '
        'color:#0000ff;">https://github.com/reilleya/openMotor</span></a></p><p><br/>警告：火箭发动机具有'
        '危险性！试车前务必核对计算结果，<br/>并在远离人员与建筑物的安全距离外试车。本程序给出的结果'
        '<br/>仅为估算值，不提供任何保证。</p></body></html>',

    # --- 偏好设置说明 -----------------------------------------------------
    'Set the default motor configuration. Every motor you create will copy its configuration from these '
    'settings, and they can be changed for each motor individually in the grain table.':
        '设置默认的发动机配置。此后新建的每台发动机都会复制这些设置；'
        '每台发动机的配置也可在药柱表格中单独修改。',
    'Set the default motor configuration. Every motor you create will copy its configuration from these '
    'settings, and they can be changed for each motor individually in the grain table. ':
        '设置默认的发动机配置。此后新建的每台发动机都会复制这些设置；'
        '每台发动机的配置也可在药柱表格中单独修改。',

    # --- 结果表内部的字段名（resultsWidget 用 QLabel(field) 显示）---------
    'mass': '质量',
    'massFlow': '质量流量',
    'massFlux': '质量流密度',
    'web': '肉厚',

    # --- 告警位置（alert.location）---------------------------------------
    'Motor': '发动机',
    'Nozzle': '喷管',
    'Propellant': '推进剂',

    # --- 告警描述（motorlib 的 SimAlert，全部为静态串）--------------------
    'Aft core diameter cannot be larger than grain diameter.': '后端内孔直径不能大于药柱直径。',
    'Forward core diameter cannot be larger than grain diameter.': '前端内孔直径不能大于药柱直径。',
    "Chamber pressure deviated from propellant's entered ranges. Results may not be accurate.":
        '燃烧室压强超出了推进剂设定的参数范围，结果可能不准确。',
    'Core diameter must be less than grain diameter': '内孔直径必须小于药柱直径',
    'Core diameter must be less than or equal to grain diameter': '内孔直径必须小于或等于药柱直径',
    'Core diameter must not be 0': '内孔直径不能为 0',
    'Core diameters cannot be the same, use a BATES for this case.':
        '前后内孔直径不能相同，这种情况请改用 BATES 药柱。',
    'Core offset must be greater than negative grain radius': '内孔偏心距必须大于负的药柱半径',
    'Core offset must not be greater than grain radius': '内孔偏心距不能大于药柱半径',
    'Core offset should be less than or equal to grain radius': '内孔偏心距应小于或等于药柱半径',
    'Core radius plus fin length should be less than or equal to grain radius':
        '内孔半径加翼片长度应小于或等于药柱半径',
    'Diameter must not be 0': '直径不能为 0',
    'Efficiency must not be 0': '效率不能为 0',
    'End burning grains must be the forward-most grain in the motor': '端面燃烧药柱必须位于发动机最前端',
    'Exit diameter must not be smaller than throat diameter': '出口直径不能小于喉部直径',
    'Fin length must not be 0': '翼片长度不能为 0',
    'Fin length should be less than or equal to grain radius': '翼片长度应小于或等于药柱半径',
    'Fin tips intersect': '翼片相互干涉（相交）',
    'Fin tips outside of core': '翼片超出内孔范围',
    'Fin width must not be 0': '翼片宽度不能为 0',
    'Length must not be 0': '长度不能为 0',
    'Low exit pressure, nozzle flow may separate': '出口压强偏低，喷管可能发生流动分离',
    'Max core Mach number exceeded allowable subsonic limit (M>1.0)':
        '内孔马赫数超过允许的亚声速上限（M>1.0）',
    'Max core Mach number exceeded configured limit': '内孔马赫数超过设定上限',
    'Max pressure exceeded configured limit': '燃烧室压强超过设定上限',
    'Motor did not generate thrust. Check Kn, chamber pressure and expansion ratio.':
        '发动机未产生推力。请检查 Kn、燃烧室压强与面积膨胀比。',
    'Motor must have at least one propellant grain': '发动机至少需要一个推进剂药柱',
    'Peak mass flux exceeded configured limit': '峰值质量流密度超过设定上限',
    'Point length must not be 0': '星角长度不能为 0',
    'Point length should be less than or equal to grain radius': '星角长度应小于或等于药柱半径',
    'Point width must not be 0': '星角宽度不能为 0',
    'Rod diameter must be less than core diameter': '芯棒直径必须小于内孔直径',
    'Slot length must not be 0': '槽长不能为 0',
    'Slot length should be less than or equal to grain radius': '槽长应小于或等于药柱半径',
    'Slot offset should be greater than negative grain radius': '槽偏心距应大于负的药柱半径',
    'Slot offset should be less than grain radius': '槽偏心距应小于药柱半径',
    'Slot width must not be 0': '槽宽不能为 0',
    'Slot width should be less than or equal to grain diameter': '槽宽应小于或等于药柱直径',
    'Slot width should not be greater than grain diameter': '槽宽不应大于药柱直径',
    'Star grain has 0 points': '星型药柱的星角数量为 0',
    'Support for custom grains with multiple cores is experimental': '自定义药柱的多内孔支持仍处于实验阶段',
    'Throat diameter must not be 0': '喉部直径不能为 0',

    # --- 补充：药型下拉以外的界面词 ---------------------------------------
    'Config': '发动机配置',
    'Set': '设置',
    'Optimize': '优化',
    'Design': '设计',
    'Analyze': '分析',
    'BurnSim Files': 'BurnSim 文件',

    # --- 菜单 / 动作 / 窗口标题 --------------------------------------------
    'File': '文件',
    'Import': '导入',
    'Export': '导出',
    'Open Recent': '最近打开',
    'Simulate': '仿真',
    'Help': '帮助',
    'Tools': '工具',
    'Preferences': '偏好设置',
    'Quit': '退出',
    'Open': '打开',
    'Save': '保存',
    'Save As': '另存为',
    'Undo': '撤销',
    'Redo': '重做',
    'Run Simulation': '运行仿真',
    'About openMotor': '关于 openMotor',
    'Grains': '药柱',
    'Simulating': '正在仿真',
    'Results': '结果',
    'Simulation Output': '仿真输出',
    'Export CSV': '导出 CSV',
    'Export .eng file': '导出 .eng 文件',
    'Export Image': '导出图像',
    'Simulation must have been run to export a CSV.': '必须先运行仿真才能导出 CSV。',
    'Simulation must have been run to export a RASP .eng file.': '必须先运行仿真才能导出 RASP .eng 文件。',
    'Simulation must have been run to export an image.': '必须先运行仿真才能导出图像。',

    # --- ENG 导出设置（EngSettings 的 dispName）--------------------------
    'Motor Diameter': '发动机直径',
    'Motor Length': '发动机长度',
    'Hardware Mass': '硬件质量',
    'Motor Designation': '发动机型号',
    'Motor Manufacturer': '发动机制造商',
    'Existing File': '已有文件',

    # --- 载入发动机时的去重/合并提示（fileManager，{} 为占位符）----------
    'The propellant from the loaded motor ("{}") was not in the library, but the properties match "{}" from the library. Should the loaded motor be updated to use this propellant?':
        '载入的发动机所使用的推进剂不在库中，但其参数与库里的「{}」完全一致。是否将载入的发动机改用该推进剂？',
    'The propellant from the loaded motor was not in the library, so it was added as "{}"':
        '载入的发动机所使用的推进剂不在库中，已按原名「{}」加入推进剂库。',
    'The propellant from the loaded motor matches an existing item in the library, but they have different properties. The propellant from the motor has been added to the library as "{}"':
        '载入的发动机所使用的推进剂与库中某项重名，但参数不同，已按「{}」存入推进剂库。',
    'Propellant from loaded motor has the same name as one in the library ("{}"), but their properties do not match. It does match "{}", so it has been updated to that propellant.':
        '载入的发动机所使用的推进剂与库中的「{}」重名但参数不同；它与「{}」一致，已改用该推进剂。',
}

# ---------------------------------------------------------------------------
# 药型名（键是 grain.geomName，会写进 .ric 存档，绝不能改）
# 写法：全中文 + 专名首次带英文注释
# ---------------------------------------------------------------------------
GRAIN_NAMES = {
    'BATES': 'BATES 管状',
    'End Burner': '端面燃烧',
    'Finocyl': '翼柱型 (Finocyl)',
    'Moon Burner': '偏心孔 (Moon Burner)',
    'Star Grain': '星型 (Star Grain)',
    'X Core': 'X 形槽 (X Core)',
    'C Grain': 'C 形槽',
    'D Grain': 'D 形槽',
    'Rod and Tube': '套装管状 (Rod and Tube)',
    'Conical': '锥形孔 (Conical)',
    'Custom Grain': '自定义 (DXF)',
}

# ---------------------------------------------------------------------------
# 枚举值的显示文案（键是写入存档的英文值，绝不能改）
# 单位符号（m / in / psi / ft ...）不在表里，tr() 会原样返回
# ---------------------------------------------------------------------------
ENUM_LABELS = {
    'Neither': '不包覆',
    'Top': '前端包覆',
    'Bottom': '后端包覆',
    'Both': '两端包覆',
    'Append': '追加',
    'Overwrite': '覆盖',
}

# 告警级别与类型（motorlib/simResult.py 的 alertLevelNames / alertTypeNames）
ALERT_LEVELS = {
    'Error': '错误',
    'Warning': '警告',
    'Message': '提示',
}

ALERT_TYPES = {
    'Geometry': '几何',
    'Constraint': '约束',
    'Value': '参数',
}

# ---------------------------------------------------------------------------
# 格式化模板（trf() 查这张表，然后再 .format）
# ---------------------------------------------------------------------------
TEMPLATES = {
    'Grain {}': '药柱 {}',
    'Grain {} - {}': '药柱 {} - {}',
    '{} - {}': '{} - {}',
    '{} - Grain {} - {}': '{} - 药柱 {} - {}',
    '{} - Grain {}': '{} - 药柱 {}',
    'Expansion ratio: -': '面积膨胀比：-',
    'Expansion ratio: {:.3f}': '面积膨胀比：{:.3f}',
    'Characteristic Velocity: -': '特征速度：-',
    'Characteristic Velocity: {}': '特征速度：{}',
}

# ---------------------------------------------------------------------------
# 药柱/喷管 getDetailsString() 的前缀（motorlib 里拼好的字符串，UI 侧替换）
# ---------------------------------------------------------------------------
DETAIL_PREFIXES = {
    'Length: ': '长度：',
    'Throat: ': '喉部：',
}

# ---------------------------------------------------------------------------
# 药柱 getDetailsString() 里的字段标签与连接词（可出现在串中间，故用全文替换）
# 例：'Length: 717.6 mm, Core: 24.6 mm, Fins: 6'-> '长度：717.6 mm，内孔：24.6 mm，翼片：6'
# ---------------------------------------------------------------------------
DETAIL_TOKENS = {
    ', Length: ': '，长度：',
    ', Core: ': '，内孔：',
    ', Rod: ': '，棒径：',
    ', Points: ': '，星角数：',
    ', Fins: ': '，翼片数：',
    ', Slots: ': '，槽：',
    ', Slot offset: ': '，槽偏置：',
    ', Propellant: ': '，推进剂：',
    ' by ': ' × ',
}
