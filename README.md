# 项目

# 轻轻点一下，网页就打开啦~ ✨

## 项目介绍

哇！你发现了一个超~级厉(làn)害(duò)的工具！

这是一个用于打开特定网址的小可爱~ 🐣

emm，虽然好像也没什么用，不过可以用于装酷（bushi）😎

双击exe，网页自动弹开，就是这么简单粗暴！

## 快速开始

### 面向使用者(使用exe文件)

> 只需要轻轻双击一下下就好啦~

1. 下载打包好的 exe 文件
2. 双击运行
3. 叮！网页自动打开 ✨

### 面向开发者（从源码运行）

```bash
# 克隆项目
git clone <项目地址>

# 进入项目目录
cd <项目目录>

# 激活虚拟环境
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 安装依赖
pip install -r requirements.txt

# 运行程序
python main.py
```

## 实现方法

emmm...其实实现方法超级简单啦：

- 使用 `os.path.dirname(os.path.abspath(__file__))` 获取程序所在的目录
- 用 `webbrowser.open()` 打开网址
- 就这样！✨

## 版本日志

- **v1.0.0** (2026-07-15): 初次见面，请多指教~

## 许可证

本项目采用 Prosperity Public License 2.0.0 许可证，详见 LICENSE 文件。

---

made with 💖 by someone who loves coding