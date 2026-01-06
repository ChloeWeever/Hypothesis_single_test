# Hypothesis_single_test

This is a simple test for hypothesis, which is a part of the final report for the course 《软件分析与验证前沿》.

How to run:

#### 1. Set up environment

Install uv (if you didn't install uv yet)

```bash
pip install uv
```

------------------------------------------------------------------------------------------------
**ex.** How to change source for uv(for China main land)

create uv global config file:

- Windows:
create `/uv/uv.toml` under `%APPDATA%/`
- Linux/MacOS:
create `/uv/uv.toml` under `~/.config/`

add following lines to `uv.toml`:

```
[[index]]
url = "https://mirrors.aliyun.com/pypi/simple/"
default = true
# 或使用清华源
# url = "https://pypi.tuna.tsinghua.edu.cn/simple/"
```
------------------------------------------------------------------------------------------------

Then, run `uv sync` to install dependencies.

#### 2. Run test

Run `uv run example_1.py` to run the test.

#### 3. Replace shrinker

You can copy the `shrinker.py` to `.venv/lib/python3.12/site-packages/hypothesis/internal/conjecture/shrinker.py` to replace the default shrinker and get more information output when shrinking.
