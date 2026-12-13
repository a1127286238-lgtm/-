# Blender 动作短片导演

用一句话描述一个镜头，让 Codex 调用 Blender 制作三维角色短片。可以上传自己的人物，也可以从文字开始建模。

> 一位纸偶邮差穿过雨后的山城，跨过两座屋顶，把最后一封信送到灯塔。纸雕建筑、水墨远山，12 秒竖屏，只有雨声和脚步声。

这是一个 **Codex Skill**，包含制作流程、分镜与绑定指南，以及 GLB 检查工具。Codex 根据每次创意编写并执行场景脚本。安装包不含 Blender、角色资产或预制场景，渲染时间和效果取决于设备、素材和执行环境。

## 安装

在可执行本地代码的 Codex 中发送以下内容。

```text
请用 $skill-installer 从 https://github.com/a1127286238-lgtm/-/tree/main/blender-action-film 安装 blender-action-film，并检查 Blender、Python 和 FFmpeg 是否可用。
```

也可以 [下载 ZIP](https://github.com/a1127286238-lgtm/-/archive/refs/heads/main.zip)，解压后将里面的 **blender-action-film** 文件夹复制到用户技能目录。

- Windows 使用 `%USERPROFILE%\.agents\skills\`
- macOS 或 Linux 使用 `~/.agents/skills/`

确认最终路径为 `.agents/skills/blender-action-film/SKILL.md`。如果没有显示，重启 Codex，在对话中输入 `$blender-action-film`。

## 试拍

**无模型，从零建模**

```text
$blender-action-film 用 Blender 原创建模一位白发信使。在雨夜霓虹城市追逐飞行器，第三人称跟拍，冲刺、撑越、滑铲、前空翻，最后拉升揭示城市最高塔。20 秒，2.35:1，配原创电子乐，只交付 MP4。
```

**上传角色，替换动作**

```text
$blender-action-film 使用我附上的 GLB，保留发型、装甲和贴图。检查骨骼，缺少时补绑。用许可明确的专业动作替换跑姿，让脚步、水花和落地声同步。交付视频和带动画的 GLB。
```

**自由风格**

```text
$blender-action-film 用黏土定格风格做一段 8 秒舞蹈，角色是穿雨靴的小机器人，暖黄舞台灯，低机位，一镜到底，方形画幅。
```

## 运行与排查

- 需要能访问本地文件并运行命令的 Codex。建模用 Blender 或可用的 bpy 环境，合成视频用 FFmpeg。部分导入格式需要额外插件。首次建议先试拍 3 秒。
- 检查模型可在仓库根目录运行 `python blender-action-film/scripts/glb_info.py "角色.glb"`。仅使用 Python 3 标准库，列出蒙皮、骨骼和动作时长。检查结果不能代替试播。
- 角色滑步时核对根位移与路径是否重复叠加。人物被遮挡时先检查低清预演。默认短片规格为 20 秒、30 fps、2068 × 880，可自由修改。
- 已测试 GLB 静态与动画模型的元数据检测。无模型的 Blender 自动建模流程尚未完成端到端实测。

[技能说明](blender-action-film/SKILL.md) · [风格与分镜](blender-action-film/references/direction.md) · [建模与动作](blender-action-film/references/production.md)

## 开源与贡献

本仓库原创文档与脚本采用 [MIT 许可证](LICENSE)。用户角色、第三方动作及其他外部资产各自遵循原许可。可参考 [Quaternius 动作库](https://github.com/tilakpatell/tilakverse-assets)，使用前核对具体文件的授权。

欢迎提交 Issue 或 Pull Request。反馈问题时请附系统、Blender 版本、复现步骤和脱敏后的报错。
