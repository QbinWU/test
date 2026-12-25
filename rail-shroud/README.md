# 步进梁滑轨遮蔽罩

在 GitHub 中点开所需文件，选择 **Download raw file**。下载后解压 ZIP，用 Bambu Studio 打开对应机型的完整 3MF 工程。安装图解可下载后用本地浏览器打开。

| 文件 | 内容 |
| --- | --- |
| [嵌入式螺丝版](M03-logo/M03-Pocket-Screw.zip) · [免孔胶粘版](M03-logo/M03-Pocket-Tape.zip) | 1.5 mm 深定位槽，分别搭配带孔和无孔铭牌 |
| [槽角试片](M03-logo/00-Pocket-Fit.3mf) · [整机分解图](M03-logo/M03-logo.html) · [装配说明](M03-logo/) | 先试装再打印 M03，试片约 21 分钟 |
| [原分离版和试片](M03-logo/M03-Separate.zip) · [使用说明](M03-logo/previous.md) | 先测局部文字，再打完整浮雕铭牌，面板可单独打印 |
| [M03 一体朝上版](M03-logo/M03-FaceUp.zip) · [整机预览](M03-logo/M03-faceup.html) | 8 个独立配色区，Logo 在最后 3 层，内腔加支撑 |
| [旧版 M03 一体嵌色 3MF](M03-logo/M03-Inlay-P1S.3mf) · [分区与涂色说明](M03-logo/inlay.md) · [整机及五步安装](M03-logo/M03-inlay.html) | P1S，1 个对象、8 个可配色子零件。替代 V2.2 的 M03，默认黑白同层换色，图文与面板齐平 |
| [旧版独立铭牌 · 整机预览](M03-logo/separate.html) · [效果图](M03-logo/M03-Insight.png) | 黑色无槽 M03，156 × 64 mm 圆角铭牌，可选黑底白字、全黑浮雕或原色贴膜 |
| [旧版独立铭牌与无槽面板](M03-logo/M03-Insight.zip) · [定位纸样](M03-logo/M03-fit.pdf) · [原色贴膜](M03-logo/Insight-film.pdf) | P1S 单色试打工程、STL 和说明。新面板使用此包第 1 盘替代 V2.2 的 M03，其他板件沿用原版 |
| [旧版无字徽标预览](M03-logo/A-original.html) · [效果图](M03-logo/M03-preview.jpg) | 旧版有槽 M03 的安装参考 |
| [旧版 M03 A 版试打包](M03-logo/M03-A-print.zip) · [定位纸样](M03-logo/M03-A-layout.pdf) | 44 mm 居中徽标，P1S 单色 3MF、STL、A4 纸样及安装说明。彩色效果需另行上色或分配耗材 |
| [V2.2 PETG HF 工程包](V2.2-PETG.zip) | 70 mm 内腔，M02 封闭，含三机工程、拼接耳小样、说明及图解 |
| [V2.2 五步安装图解](V2.2.html) | 排板、穿螺丝、合排、走线、机架安装 |
| [V2.2 四孔纸样](V2.2-hole-check.pdf) | A4 纸 100% 原尺寸打印，核对每页 100 mm 校验线 |
| [V2.3 PLA Basic 试装草稿](V2.3-PLA-Basic-draft/) | 沿用 V2.2 几何，耳部参数改为 6 圈墙、100% 填充，未实机验证 |
| [V2.1 工程包](V2.1-PETG.zip) · [图解](V2.1.html) | 50 mm 内腔，M02 开窗 |
| [V2 模拟](V2.html) · [预览图](V2.png) | 初版装配参考 |
| [历史资料](archive/) · [下载页源码](tools/server.py) | 早期图解、旧版切片结果和云端文件下载服务源代码 |

## 试装前

- 四角孔距为模型值 557.6 × 179.6 mm，照片提示原机孔位可能不匹配。先核对现场尺寸，不可据此直接钻孔。
- 各版本和材料配置分开使用。按实际喷嘴、耗材、热床和机型重切两盘。命令行估时中 P2S 和 H2D 的部分机型专用 T 指令出现解析报错，未提供可直接下发的 G-code。若本机预览仍报错，先排查。
- PLA Basic 仅作停机试装，原护圈入口约 16.7 mm，避免强掰。各版本均未完成安全验收，投入运行前需核查紧固、可触及性、温升、冲击与全行程净空。
