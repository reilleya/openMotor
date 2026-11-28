openMotor（中文汉化版）
========================

[English](README.md) | **简体中文**
![Logo](./resources/oMIconCycles.png)

> 本文件为中文汉化版，由社区翻译，英文原文见上游仓库 <https://github.com/reilleya/openMotor> 或本仓库的 git 历史。
> 界面语言跟随系统语言：中文系统自动显示中文，其他系统保持英文。
> 也可用环境变量强制指定，如 `OPENMOTOR_LANG=zh_CN` 或 `OPENMOTOR_LANG=en`。

概述
----
openMotor 是一款面向火箭发动机试验者的开源内弹道仿真软件。它根据推进剂特性、药柱几何形状与喷管参数，
估算发动机的燃烧室压强与推力。程序使用快速行进法（Fast Marching Method）计算药柱燃面的退移过程，
因此可以使用任意形状的内孔几何。

当前功能：
* 公制与英制单位
* 支持 BATES、翼柱型（Finocyl）、星型等常见药柱形状
* 可从 DXF 文件导入自定义药柱几何
* 推进剂编辑器，可录入任意数量的推进剂配方
* 药柱编辑器可显示燃面退移过程，减少反复试凑几何参数的工作量
* 导出 ENG 文件
* 导入、导出 Burnsim 文件
* 支持保存/载入设计，并提供撤销与重做
* 内置工具，方便修改并优化设计

所用计算方法源自 George Sutton 的《Rocket Propulsion Elements》以及
[Richard Nakka 的网站](https://www.nakka-rocketry.net/rtheory.html)（火箭推进理论）。

![Screenshot](https://reilley.net/openMotor/screenshot.png)

下载
----
可在[此处](https://github.com/reilleya/openMotor/releases/latest)下载适用于你所在系统的最新版本。
下载后解压并运行即可。也可以从源码运行以获取最新功能。openMotor 已收录于 AUR（包名 `openmotor`）
以及 Debian apt 源（包名 `openmotor`）。

从源码构建
----------
本程序目前使用 python 3.10 开发。依赖项见 `requirements.txt`，主要包括 `PyQt6`、`matplot`、`numpy`、
`scipy`、`scikit-fmm` 和 `scikit-image`。由于图形界面使用 PyQt6 绑定，还需要安装 Qt6。

从源码构建/运行最简单的方式是克隆仓库，并在虚拟环境中安装所需依赖：

```
$ git clone https://github.com/reilleya/openMotor
$ cd openMotor
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
```

如果你使用的 python 版本没有某个依赖的预编译包，上面的 `pip` 命令可能报错：
```
Failed building wheel for scikit-fmm
skfmm/fmm.cpp:4:10: fatal error: Python.h: No such file or directory
```
解决办法是安装 `python3-dev` 或你的系统包管理器中对应的开发包。

如果你在 Windows 上装完依赖后运行程序时报 `DLL load failed while importing _cext` 之类的错误，
可能需要安装最新的 Microsoft Visual C++ Redistributable。

#### UI 表单文件：
openMotor 使用 Qt Designer 设计图形界面，它会生成描述界面的 `.ui` 文件。
我们使用 `pyuic6` 把这些文件编译成 Python 源码，再作为普通源码一并纳入程序。

由于这些自动生成的文件不提交到源码树，你必须先构建它们：
```
$ python setup.py build_ui
```
注意：如果你修改了 `.ui` 表单，必须用同一条命令重新构建。

#### Cython 文件：
为了加速代码库中计算量较大的部分，openMotor 使用 Cython 语言把计算放到 C 层执行。

由于 Cython 代码需要针对每个系统单独编译，你必须先构建该库：
```
$ python setup.py build_ext --inplace
```
注意：如果你修改了任何 `.pyx` 文件，必须用同一条命令重新编译 Cython 库。

#### 运行程序：

一切就绪后，运行 `python main.py` 即可启动 openMotor。

###### 注：某些系统同时安装了 Python 2 与 3，创建虚拟环境时可能需要指定版本。虚拟环境激活后，`python` 和 `pip` 已指向该环境专用的运行时，请使用这两个命令（在 Debian Linux 等系统上不要用 `pip3` 和 `python3`）。

数据文件
--------
openMotor 使用 [YAML](https://en.wikipedia.org/wiki/YAML) 存储数据。发动机文件的扩展名为 `.ric` 以便区分，
但其内容实际就是 YAML，如果愿意也可以用文本编辑器直接编辑。这类文件推荐的 MIME 类型为
`application/vnd.openmotor+yaml`。

其余用户信息（如推进剂数据与偏好设置）以纯 YAML 文件保存：Windows 位于 `<AppData>\Local\openMotor`，
Mac OS 位于 `/Users/<username>/Library/Application Support/openMotor`，
Linux 位于 `/home/<username>/.local/share/openMotor`。

许可证
------
openMotor 依据 GNU GPL v3 许可协议发布。源码公开是为了让你能用它做出有趣的东西，也是为了你不必盲信
计算结果——如果对结果有疑问，请自己核对（并提交 issue！）。

参与贡献
--------
openMotor 是开源项目，其目标之一就是让尽可能多的人审阅代码——这是避免缺陷、也是让新功能进入软件
最容易的途径。如果你有改进建议或发现了错误，请提交 issue 讨论，可能的话直接提交 pull request。

免责声明
--------

火箭发动机具有危险性！试车前务必核对计算结果，并在远离人员与建筑物的安全距离外试车。
本程序给出的结果仅为估算值，**不提供任何保证**！
