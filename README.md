# md-toc-cli

[![CI](https://github.com/fuboyu712/md-toc-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/fuboyu712/md-toc-cli/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)

一个零依赖的 Markdown 目录（Table of Contents）生成工具，自动生成 GitHub 风格锚点，并支持原地更新已有目录块。

<!-- TOC START -->
- [特性](#特性)
- [安装](#安装)
- [用法](#用法)
  - [输出到标准输出](#输出到标准输出)
  - [原地更新文档目录](#原地更新文档目录)
  - [自定义标题层级](#自定义标题层级)
  - [在 CI 中检查目录是否过期](#在-ci-中检查目录是否过期)
- [Python API](#python-api)
- [开发](#开发)
- [许可证](#许可证)
<!-- TOC END -->

## 特性

- 仅使用 Python 标准库，无第三方运行时依赖
- 生成 GitHub 风格锚点，兼容中文标题、行内 Markdown 格式与重复标题去重
- 自动跳过围栏代码块，避免把示例代码中的 `#` 误判为标题
- 支持 YAML front matter，并可通过 `<!-- TOC START -->` / `<!-- TOC END -->` 原地更新
- 提供 `--check` 模式，可直接接入 CI 检查文档目录是否过期

## 安装

```bash
pip install .
```

也可以直接从源码运行，无需安装：

```bash
PYTHONPATH=src python -m md_toc.cli README.md
```

## 用法

### 输出到标准输出

```bash
md-toc README.md
```

### 原地更新文档目录

```bash
md-toc README.md --write
```

如果文档中已存在 `<!-- TOC START -->` 与 `<!-- TOC END -->` 标记，只替换标记之间的内容；否则在 YAML front matter 之后（或文件开头）插入目录块。

### 自定义标题层级

```bash
md-toc README.md --min-level 2 --max-level 3 --write
```

### 在 CI 中检查目录是否过期

```bash
md-toc README.md --check
```

目录与标题不一致时命令返回退出码 `1`。

## Python API

```python
from md_toc import generate_toc, insert_toc

markdown = "# 项目名\n\n## 安装\n\n## 用法\n"
toc = generate_toc(markdown, min_level=2, max_level=4)
updated = insert_toc(markdown, toc)
print(updated)
```

## 开发

```bash
python -m unittest discover -s tests -v
```

更多细节见 [贡献指南](CONTRIBUTING.md) 与 [更新日志](CHANGELOG.md)。

## 许可证

本项目基于 [MIT License](LICENSE) 开源，可自由使用、修改与分发。
