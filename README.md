# 南宫启臻中学 · 2024

从南门钟塔看向诚意楼，广场上摆着 G2024 高考纪念车票。沿林荫道往北可找到闻香厅和蓝顶餐厅，校园西侧是看台和跑道。

| 钟塔与南门 | 广场锦鲤池 |
| --- | --- |
| ![钟塔与南门](previews/gate.jpg) | ![广场锦鲤池](previews/koi.jpg) |

## 打开模型

下载 [Blender 工程](南宫启臻中学-校园模型-2024版.blend)，用 Blender 5.3 打开即可。贴图已嵌入，直接查看无需安装 Python。按空格播放，按小键盘 0 切换相机视角。

工程打开时停在第 **150 帧**，共 1308 帧，每秒 24 帧。在时间轴输入帧号可跳到以下镜头。

1 全校鸟瞰 · 235 钟塔校门 · 313 G2024 车票 · 397 锦鲤池 · 469 诚意楼 · 769 闻香厅 · 961 看台 · 1045 跑道

## 修改与重建

- [campus.py](src/campus.py) 生成校园建筑、场地、植被和标识贴图。
- [build_blend.py](src/build_blend.py) 在 Blender 中组装网格、材质、灯光和动画。
- [views.py](src/views.py) 定义相机位置、朝向和镜头时间。

在建模脚本中搜索 `ticket()` 可修改车票，`carp` 控制锦鲤造型，`building` 生成楼体。相机脚本的第 10 秒对应工程第 1 帧。

如需从源码重建，下载整个目录，在目录中运行以下命令。已在 Windows、Python 3.14 和 Blender 5.3.1 下验证。

```powershell
python -m pip install -r requirements.txt
python rebuild.py
```

找不到 Blender 时，用 `python rebuild.py --blender "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"` 指定安装路径。缺少原字体时，可将 `NotoSansCJK-Regular.ttc` 放入环境变量 `CAMPUS_FONT_DIR` 指向的目录，字形会略有不同。

重建结果写入 `build/`，再次运行会更新其中的文件，根目录的原工程保持不变。建模过程中使用了 AI（ChatGPT）辅助。

---

审慎 · 个人校园纪念作品。建筑尺寸依据影像估算，示意图的光影与 Blender 视口可能有差异。
