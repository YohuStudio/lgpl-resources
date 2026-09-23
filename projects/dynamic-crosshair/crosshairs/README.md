# Dynamic Crosshair — Bedrock 准星资源

雨花工作室为《多重准星》整理的 Dynamic Crosshair 准星资源。包含上游全部18种内置可见样式，以及同目录的空白图，共19张15×15 PNG；所有PNG与固定上游提交逐字节一致。原版基岩版准星仍由游戏提供，不复制 Mojang 图集。

- 上游作者：Crendgrim 及其贡献者
- 上游项目：https://github.com/Crendgrim/DynamicCrosshair
- 固定提交：[`79cfff66629c7c2500491a8e849aeeb09a8647d1`](https://github.com/Crendgrim/DynamicCrosshair/tree/79cfff66629c7c2500491a8e849aeeb09a8647d1)
- 许可：GNU LGPL v3，上游标记 `LGPL-3.0`；见 [NOTICE.md](NOTICE.md)、[LICENSE_SCOPE.md](LICENSE_SCOPE.md)、[COPYING.LESSER](COPYING.LESSER)、[COPYING](COPYING)

## 使用

将 `src/textures/yh_mch/dynamic_crosshair/` 放入资源包的同名目录，在 image 控件上引用无 `.png` 后缀的路径。全部图像使用 `uv=[0,0]`、`uv_size=[15,15]`，瞄准原点为 `(7.5,7.5)`；上/下角框、下横线及尖角的偏移属于原始图案，不能按可见像素包围盒重新居中。可用控件颜色、透明度和尺寸调整显示。

`empty` 为透明图，不等价于停用准星功能。运行 `python sync_textures.py --check` 可核验当前输出；运行 `python sync_textures.py` 可从归档源图重建输出，无第三方依赖。

## 目录

- `upstream/`：原始PNG、原许可证、作者元数据、样式注册定义。
- `src/`：基岩版资源路径；PNG内容不变。
- `styles.json`：完整样式清单、中文名、尺寸、原点和校验值。
- `CHANGES.md`：本次修改范围。

这是独立素材组件，不是完整可运行模组。没有移植上游按物品/目标自动切换样式的 Java 玩法、动态叠层或自绘编辑器。

## 样式一览

- ![十字](src/textures/yh_mch/dynamic_crosshair/crosshair.png) 十字（`dc_crosshair`）
- ![空心十字](src/textures/yh_mch/dynamic_crosshair/cross-open.png) 空心十字（`dc_cross-open`）
- ![空心斜十字](src/textures/yh_mch/dynamic_crosshair/cross-open-diagonal.png) 空心斜十字（`dc_cross-open-diagonal`）
- ![圆环](src/textures/yh_mch/dynamic_crosshair/circle.png) 圆环（`dc_circle`）
- ![大圆环](src/textures/yh_mch/dynamic_crosshair/circle-large.png) 大圆环（`dc_circle-large`）
- ![方框](src/textures/yh_mch/dynamic_crosshair/square.png) 方框（`dc_square`）
- ![大方框](src/textures/yh_mch/dynamic_crosshair/square-large.png) 大方框（`dc_square-large`）
- ![菱形](src/textures/yh_mch/dynamic_crosshair/diamond.png) 菱形（`dc_diamond`）
- ![大菱形](src/textures/yh_mch/dynamic_crosshair/diamond-large.png) 大菱形（`dc_diamond-large`）
- ![尖角](src/textures/yh_mch/dynamic_crosshair/caret.png) 尖角（`dc_caret`）
- ![圆点](src/textures/yh_mch/dynamic_crosshair/dot.png) 圆点（`dc_dot`）
- ![小斜十字](src/textures/yh_mch/dynamic_crosshair/cross-diagonal-small.png) 小斜十字（`dc_cross-diagonal-small`）
- ![直角框](src/textures/yh_mch/dynamic_crosshair/brackets.png) 直角框（`dc_brackets`）
- ![下角框](src/textures/yh_mch/dynamic_crosshair/brackets-bottom.png) 下角框（`dc_brackets-bottom`）
- ![上角框](src/textures/yh_mch/dynamic_crosshair/brackets-top.png) 上角框（`dc_brackets-top`）
- ![圆角框](src/textures/yh_mch/dynamic_crosshair/brackets-round.png) 圆角框（`dc_brackets-round`）
- ![四线](src/textures/yh_mch/dynamic_crosshair/lines.png) 四线（`dc_lines`）
- ![下横线](src/textures/yh_mch/dynamic_crosshair/line-bottom.png) 下横线（`dc_line-bottom`）
- ![空白](src/textures/yh_mch/dynamic_crosshair/empty.png) 空白（`dc_empty`）
