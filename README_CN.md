# SQLAlchemy ER图设计工具

[English](./README.md) | [日本語](./README_JP.md) | [简体中文](./README_CN.md)

> 一个最小化的SQLAlchemy模型ER图生成项目，无需创建数据库和第三方服务即可可视化数据模型。

## 项目简介

本项目提供了一个轻量级解决方案，允许开发者通过编写SQLAlchemy模型代码直接生成ER图，避免设计阶段和开发阶段的重复工作。设计完成后，模型代码可直接用于正式项目开发。

**针对 Windows 环境进行了专门优化**，无需编译复杂的图形库依赖。

## 核心特性

- **零数据库依赖** - 直接从SQLAlchemy模型元数据生成ER图
- **代码即设计** - 设计阶段的代码就是最终交付代码
- **自动关系识别** - 外键和关联关系自动转换为图形连线
- **纯Python实现** - 只要安装Graphviz软件，无需复杂的C++编译环境
- **高清美化** - 生成 300DPI 高清图，现代极简风格，自动布局

## 快速开始

### 前置要求

1. **安装 uv** (推荐的 Python 包管理器):
   ```bash
   pip install uv
   
   # 或者查看 uv 官网获取其他安装方式
   # https://docs.astral.sh/uv/getting-started/installation/#shell-autocompletion
   ```

2. **安装 Graphviz 软件**:
   - 下载并安装 [Graphviz for Windows](https://graphviz.org/download/)
   - **重要**: 安装时必须勾选 `Add Graphviz to the system PATH for all users`

### 安装步骤

1. **初始化环境与依赖**:
   ```bash
   # 创建虚拟环境
   uv venv --python 3.13

   # 激活虚拟环境
   .venv\Scripts\activate

   # 安装依赖
   uv pip install -r requirements.txt
   ```

### 项目结构

```
my_project/
├── models.py          # SQLAlchemy模型定义 (在这里设计你的表结构)
├── generate_erd.py    # ER图生成脚本
└── requirements.txt   # 项目依赖
```

### 使用步骤

1. **定义模型** - 在 `models.py` 中编写 SQLAlchemy 模型类
2. **生成ER图** - 运行生成脚本:
   ```bash
   # Windows Powershell
   .venv\Scripts\python generate_erd.py
   ```
3. **查看结果** - 在 `output_ER/` 目录下查看带有时间戳的生成的图片
4. **迭代优化** - 调整模型代码 -> 重新运行脚本 -> 查看新图

## 常见问题

**Q: 运行脚本提示 `FileNotFoundError: [WinError 2] ...`**
A: 这是因为系统未找到 Graphviz 可执行文件。请确保你安装了 Graphviz 软件，并且将其添加到了系统环境变量 PATH 中。安装后可能需要重启终端。

## 依赖说明

| 包名 | 用途 | 说明 |
|------|------|--------|
| sqlalchemy | ORM框架 | 定义数据模型 |
| sqlalchemy-schemadisplay | 可视化工具 | 从模型生成图形结构 |
| pydot | 图形渲染 | 生成 PNG 图片 |

## 许可证

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE)：除 Anthropic, PBC 及其关联公司外，任何人都可以按 MIT 式条款使用。
这是“源码可见”许可证，不是 OSI 认可的开源许可证。
