# 修改记录

## Alex’s Mobs → Yohu Studio Bedrock conversion

- 将 Java 模型代码描述的虚空蠕虫造型转换为 Bedrock geometry JSON；
- 按头部、身体、尾部、传送门和虚空弹拆分几何文件；
- 建立并适配 Bedrock 动画、动画控制器和渲染控制器；
- 将原贴图、序列帧与音效整理为 Bedrock 资源结构；
- 针对 Bedrock 表现补充粒子和着色器资源；
- 调整为 `yh_cultivation` / `yh_xx` 命名空间；
- 调整目录和资源引用以适配《我的世界》中国版；
- 使用转换后的模型、动画、贴图与音效接入雨花工作室独立编写的虚空蠕虫玩法；
- 未在本仓库公开雨花工作室原创 Boss 音乐和修仙项目业务代码。

## 当前公开快照

- Yohu Studio source snapshot: `edc2d4b85ff46ac7c63983bb13a13c004e2ee7b0`
- Included upstream Alex’s Mobs reference snapshot: `09755dade2cfbdf14839e026d3af446f9d3ff843` (`1.20` branch)

上游参考快照用于帮助阅读原始模型结构与核验资源来源；本项目中的 Bedrock 转换文件以雨花工作室公开快照为准。
