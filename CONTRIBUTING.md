# 贡献指南

欢迎任何形式的贡献：Issue、文档改进、Bug 修复或新功能。

## 本地开发

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
python -m unittest discover -s tests -v
```

## 提交流程

1. Fork 本仓库并创建特性分支：`git checkout -b feat/your-idea`
2. 修改代码并补充单元测试，确保 `python -m unittest discover -s tests -v` 通过
3. 提交并推送：`git commit -m "feat: ..." && git push origin feat/your-idea`
4. 发起 Pull Request，说明改动动机与测试情况

## 代码规范

- 仅使用 Python 标准库，保持零第三方运行时依赖
- 公共函数需提供类型注解与简洁文档字符串
- 遵循 [Conventional Commits](https://www.conventionalcommits.org/) 提交信息格式
