# Blockbench 龙类建模参考 skill

根据多视图设定制作四足龙，在 Blockbench 中检查轮廓、关节、纹理和动作，再用 Minecraft 客户端画面对照。

[下载 skill ZIP](https://raw.githubusercontent.com/Uone100/Uone100/refs/heads/skill-blockbench-dragon-reference/downloads/blockbench-dragon-reference.zip)

把压缩包中的 `blockbench-dragon-reference` 文件夹放进 `~/.codex/skills/`。Windows 用户也可以打开 `%USERPROFILE%\.codex\skills`。在新对话里输入 `$blockbench-dragon-reference`，附上模型和设定图即可使用。

两个辅助脚本都支持 `--help`。模型检查脚本使用 Python 标准库，视图对照脚本还需要 Pillow。几何与关键帧检查只能验证文件结构，外形和动作需要看实际画面。
