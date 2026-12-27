# Kelen 视频制作知识库

从选题、分镜、动效到审片，一套给视频创作者使用的中文制作手册。配套 50 条原创无声示范，每条 4 秒，可以逐帧检查，也可以把两种表现手法放在同一条时间轴上比较。

**[下载知识库公开包](https://github.com/kelen1421/kelen-video-handbook/raw/refs/heads/main/Kelen-Video-Handbook.zip)**　·　[下载离线放映室](https://github.com/kelen1421/kelen-video-handbook/raw/refs/heads/main/index.html)　·　[下载连播视频](https://github.com/kelen1421/kelen-video-handbook/raw/refs/heads/main/motion-reel.mp4)　·　[浏览 50 条片目](Scenes.md)

![四个片段的画面，分别展示日夜擦除、镜头拆解、纸张材质和像素景深](shots.jpg)

## 从一个镜头开始

下载上方放映室，双击打开 HTML。搜索 **M18**，点「对照」切到 **S14**。一边看材质和零件，一边看工程蓝图中的光路。点绿色帧号暂停，左右方向键逐帧前后看。

| 想解决的问题 | 可以对照的两条片 |
| --- | --- |
| 怎么让观众看懂时间过去了？ | M07 沿斜线揭开夜色 · M29 让天色与灯光一起变化 |
| 如何表现玻璃？ | M22 看字面折射 · S01 看面板上的读数 |
| 怎么解释同样时长里的取舍？ | M13 比较两版的时间分配 · CH03 看单版构成 |
| 怎样分开对象和画面风格？ | M18 镜头拆解 · S14 光路与镜片 |

## 在线阅读

| 章节 | 内容 |
| --- | --- |
| [制作手册](Production.md) | 制作原则、十个阶段的交接条件与常用表单 |
| [制作决策](Decisions.md) | 9 张决策卡，分配镜头投入、素材和工作量 |
| [分镜与连续性](Storyboards.md) | 观众已知信息、接下来该看见什么、何时切镜 |
| [动效方法](Motion.md) | 29 类动作机制和验收要点 |
| [参考放映室片目](Scenes.md) | 29 条动效、8 条界面、9 条风格和 4 条图表，附关键帧与参考来源 |
| [动态图表](Charts.md) | 53 张带来源和适用条件的参考卡 |
| [制作技能](Skills.md) | 38 项方法的输入、操作与验收条件 |
| [审片检查](Review.md) | 27 张检查卡，覆盖视听、技术交付与修复 |

## 用编号检索

公开包保留原目录和本地检索脚本。在解压目录中运行下方示例，查看结果里的 `study_target` 及 `study_focus_frame`。单独看放映室无需安装任何依赖。

```sh
python3 10_检索工具/predict_route.py example.json
```

## 本次修复

字幕工具现在能区分 `3.5%` 和 `35%`。只想听人声混音时，排除音乐仍会保留混音检查卡。日报栏目匹配、回执统计、导出与发布准备、技术总评、分镜事件和标题排版检索也已修复。

[查看逐项核验结果](AUDIT.md) · [下载核验脚本](https://github.com/kelen1421/kelen-video-handbook/raw/refs/heads/main/verify_public.py)

把脚本和公开 ZIP 放在同一目录，执行 `python3 verify_public.py`，可离线复核 15 项专项测试和 50 条示范检索。

## 版本与来源

当前公开版为 **V0.8.12**。项目专用工程、内部工作文件、声音样本与历史试产证据留在本地，公开包保留通用方法和示例。表格数字、物理过程和交互反馈均为示意。

参考资料可从 [结构收藏](https://kelen1421.github.io/dongxiao/template-library/)、[交互图鉴](https://kelen1421.github.io/dongxiao/motion-atlas/) 和 [镜刻](https://github.com/Vincentwei1021/video-shotcraft) 回查。外部作品、示例代码和资产沿用原有许可与来源标注。压缩包内保留镜刻的 Apache 2.0 许可。
