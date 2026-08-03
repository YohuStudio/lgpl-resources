# Alex’s Mobs Void Worm — Bedrock Resource Port

这是 Alex’s Mobs「虚空蠕虫（Void Worm）」美术资源由雨花工作室转换为 Minecraft Bedrock / 中国版资源格式后的独立开源项目。

本项目用于公开雨花工作室实际采用的、受 LGPLv3 约束的转换资源，并提供可审计的上游来源和修改记录。它不是完整可运行的模组，也不包含《修仙百艺·凡人问道》的 AI、战斗、数值、仪式、奖励、维度或同步代码。

## 来源

- 原项目：[AlexModGuy/AlexsMobs](https://github.com/AlexModGuy/AlexsMobs)
- 官方发布页：[Alex’s Mobs on CurseForge](https://www.curseforge.com/minecraft/mc-mods/alexs-mobs)
- 原项目作者列表：Alexthe668、Carro1001、Paint_Ninja
- 原项目许可证：GNU Lesser General Public License Version 3（LGPLv3）
- Bedrock / 中国版资源转换与适配：Yohu Studio（雨花工作室）
- 雨花工作室使用项目：《修仙百艺·凡人问道》

CurseForge 官方项目页将 Alex’s Mobs 标记为 LGPLv3；其 `mods.toml` 同样声明 `GNU LESSER GENERAL PUBLIC LICENSE`。

## 仓库内容

`src/` 包含当前网易基岩版适配实际使用的受 LGPLv3 约束资源：

- 由 Java 模型结构转换得到的头部、身体、尾部、传送门与虚空弹 Bedrock 几何模型；
- 骨骼动画、动画控制器与渲染控制器；
- 虚空蠕虫、传送门、虚空弹及相关物品贴图；
- 传送门粒子、虚空弹片元着色器；
- 虚空蠕虫与传送门音效。

`upstream/alexs_mobs/java/` 保存了用于溯源和理解原始造型结构的 Alex’s Mobs Java 模型源文件快照。

## 不包含的内容

- 雨花工作室原创 Boss 音乐《渡劫裂界》；
- 《修仙百艺·凡人问道》的 Python 运行逻辑；
- 召唤仪式、虚空维度、战斗技能、奖励和修仙数值；
- 与虚空蠕虫移植无关的其它模组资源。

## 许可证

本项目整体按照 **GNU LGPL Version 3 only（LGPL-3.0-only）** 提供。

你可以使用、修改和再分发这些文件，包括商业使用，但必须继续遵守 LGPLv3，包括保留版权与许可证说明、标注修改，并向接收者提供相应的可修改源文件。

许可证正文见：

- [`COPYING.LESSER`](COPYING.LESSER)
- [`COPYING`](COPYING)
- [`LICENSE_SCOPE.md`](LICENSE_SCOPE.md)

## 署名建议

> Void Worm resources are derived from Alex’s Mobs by Alexthe668, Carro1001 and Paint_Ninja, licensed under LGPLv3. The Bedrock / China Edition resource conversion and adaptation are maintained by Yohu Studio.

## 非官方声明

本项目不是 Alex’s Mobs 官方基岩版，也不代表 Alex’s Mobs 原作者、Mojang、Microsoft 或网易对本项目提供认可或背书。
