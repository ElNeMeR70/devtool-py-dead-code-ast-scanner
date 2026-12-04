# devtool-py-dead-code-ast-scanner — Python AST Dead Code, Orphan Import & Complexity Scanner

> Zero-dependency static analyzer using Python AST to pinpoint unused imports, unreferenced private functions, unreachable statements after return/raise, and cyclomatic complexity.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Zero-dependency static analyzer using Python AST to pinpoint unused imports, unreferenced private functions, unreachable statements after return/raise, and cyclomatic complexity.

**AR (فاحص شجرة AST لكشف الأكواد الميتة والاستيرادات غير المستخدمة):** محلل ثابت يعتمد على AST لاكتشاف الدوال الميتة والمكتبات غير المستخدمة وتعقيد الدوال البرمجية.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-dead-code-ast-scanner.git
cd devtool-py-dead-code-ast-scanner
python core.py path/to/module.py
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-dead-code-ast-scanner)
