# 计算机视觉与三维科研绘图 · TUM 图例

从 [TUM Computer Vision Group 论文列表](https://www.vision.cs.tum.edu/publications) 选取 24 张公开预览图。按读者要回答的问题选一组，查看缩略图，再沿图中的对应关系读解说。每张图均附出处，可点图查看源站大图。

| 读者要看清什么 | 图例 | 主要画法 |
|---|---|---|
| [同一场景如何呈现多种信息](#scene) | 01–04 | 同视角分屏、跨视图配色、图层分解、地形剖切 |
| [哪些步骤改变或共享数据](#method) | 05–08 | 场景与样本上下对照、共享状态、共用操作、实例追踪 |
| [差异出现在什么位置](#compare) | 09–12 | 方法与观察量矩阵、等倍率局部图、成本对照、全幅并排 |
| [状态怎样随步骤或时间变化](#motion) | 13–16 | 迭代与误差对齐、规范坐标、输入与生成帧、运动轨迹 |
| [位置与方向怎样对应](#space) | 17–20 | 相机视锥、路线放大、局部匹配、路径突出 |
| [结论有哪几种证据](#evidence) | 21–24 | 主结果与辅助输出、样例与分布、统计与个例、共轴曲线 |

**使用方法**　选定一张图后，指出一个应固定的条件和一个需要突出的变化。用手头材料重新构图。若现有材料无法支撑该关系，就换一种表达。可在仓库根目录运行 `python3 scripts/style.py comparison --examples` 查找适用图例，或用 `python3 scripts/style.py teaser --examples 01` 读取单例。

**来源与使用范围**　以下缩略图用于逐图讲解，原作归相应作者或权利人所有，不随仓库其他内容授权。年份沿用论文列表。图例分析和制作建议为独立归纳，不代表作者实际使用的软件、工程文件或参数。参考构图和标注方法，勿把图例作为新论文的素材或实验结果。

<a id="scene"></a>

## 场景主图

区分同一场景的几种表示。若读者要逐点比较，改看第 09、10 例。

### 01 · OccuFly　在同一片街区里切换三种表示

[![OccuFly · 在同一片街区里切换三种表示](../assets/tum/01-occufly.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/occufly.png)

[M Gross 等，2026 · OccuFly: A 3D Vision Benchmark for Semantic Scene Completion from the Aerial Perspective](https://www.vision.cs.tum.edu/_media/spezial/bib/occufly.png)

适用图型　`teaser` `abstract` `spatial`

**先看**　沿着路缘看过两条白线。左段保留真实颜色，中段用类别着色，右段能看到体素的阶梯边缘。道路和楼体的走向把三段连成一幅图。

1. 盯住第一条分界线两侧的屋面与道路，检查轮廓能否接上。
2. 顺着右侧停车位看过去，类别色延续了，表面颗粒却变粗了。

**画法**　固定投影、相机和输出尺寸，分别渲染三层。用相邻的矩形蒙版揭示每一层，调节分界线，让它穿过连续结构。最后在各段下方标明表示方式。

**核对**　三段覆盖不同位置。若要证明某个屋角重建得更准，另排一组同位置的完整裁图。

### 02 · SemCityLoc　让同一栋楼在两种视图里一眼可认

[![SemCityLoc · 让同一栋楼在两种视图里一眼可认](../assets/tum/02-semcityloc.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/semcityloc.jpg)

[J Mao 等，2026 · SemCityLoc: Aerial 6DoF Localization Using Semantic 3D City Models](https://www.vision.cs.tum.edu/_media/spezial/bib/semcityloc.jpg)

适用图型　`teaser` `spatial`

**先看**　左上斜放的航拍画面和右下模型都保留了围合的院落。屋顶红、墙面黄，周边楼群退成浅灰。

1. 先看小图的内院，再找大图中同形的空洞。
2. 屋顶和立面分色后，内院的空间关系在小尺寸下仍然可读。

**画法**　先选轮廓有辨识度的主体，再找两幅能同时看见这个轮廓的视图。只在对应部位复用强调色，其他建筑保留体量和阴影。

**核对**　这是项目封面。用于正文时应交代哪些颜色是人为标记，不能把视觉呼应当作已验证的配准。

### 03 · OrthoLoC　把共用平面位置的图层拉开

[![OrthoLoC · 把共用平面位置的图层拉开](../assets/tum/03-ortholoc.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ortholoc.jpg)

[O Dhaouadi 等，2025 · OrthoLoC: UAV 6-DoF Localization and Calibration Using Orthographic Geodata](https://www.vision.cs.tum.edu/_media/spezial/bib/ortholoc.jpg)

适用图型　`teaser` `abstract` `spatial`

**先看**　上层显示街区外观，下层用蓝色表达另一种表面。两层沿竖向错开，视线从无人机落在上层标记点。

1. 上层四边限定了街区范围，留意两侧露出的下层。
2. 蓝色统一了下层的视觉角色，轮廓和明暗仍然给出体量。

**画法**　先将两层按同一地理范围裁出，复制相机和底板。沿同一轴平移上层，留出能看到下层建筑的距离。用一两个对应角点检查投影。

**核对**　画图时拉开的间距可能被当成真实高差。图注应写明分层仅用于展示，定量图还需标注实际单位。

### 04 · GrounDiff　把地表变化画在同一块地形上

[![GrounDiff · 把地表变化画在同一块地形上](../assets/tum/04-groundiff.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/groundiff.jpg)

[O Dhaouadi 等，2026 · GrounDiff: Diffusion-Based Ground Surface Generation from Digital Surface Models](https://www.vision.cs.tum.edu/_media/spezial/bib/groundiff.jpg)

适用图型　`teaser` `abstract` `mechanism`

**先看**　左侧是带房屋和树木的地表，右侧是连续网格。前缘的地层剖面贯穿左右，把两种外观连在一起。

1. 先遮住上半部，看看仅靠底面能否读出整块地形。
2. 中部由建筑纹理过渡到网格，装饰粒子承担了转场作用。

**画法**　选择能看到顶面和侧面的斜视角。先画连续底面，再给两侧分配材质。让过渡发生在地形起伏清楚的位置，压低远景对比度。

**核对**　粒子和地层适合解释概念。展示真实剖面时需明确剖切位置，未测得的地下结构不要画成实测结果。

<a id="method"></a>

## 方法机制

解释对象间的关系。先问哪些步骤共享数据、哪些步骤按次序执行。

### 05 · SegFly　先看空间关系，再追踪一个样本

[![SegFly · 先看空间关系，再追踪一个样本](../assets/tum/05-segfly.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/segfly.png)

[M Gross 等，2026 · SegFly: A Dataset and 2D-3D-2D Paradigm for Aerial RGB-Thermal Semantic Segmentation at Scale](https://www.vision.cs.tum.edu/_media/spezial/bib/segfly.png)

适用图型　`overview` `flow` `mechanism` `spatial`

**先看**　上半幅在三维场景中摆放多台相机。下半幅从一张图出发，经过三维表面，再投向可见光和热红外视图。

1. 黑色与蓝色相机重复出现，留意箭头在场景与相机之间的方向。
2. 沿下层找到三维表面，再顺着分支辨认两种图像。

**画法**　先选一个能贯穿两层的样本。上层只解释相机和场景的位置，下层画出该样本真实的中间结果。两层沿用同样的相机符号和类别颜色。

**核对**　若栏宽有限，优先保留投影方向和中间结果。右侧统计可以单列，避免缩小所有标签。

### 06 · HI-SLAM2　把多个模块共用的状态放在中心

[![HI-SLAM2 · 把多个模块共用的状态放在中心](../assets/tum/06-hi-slam2.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/zhang2024hislam2.png)

[W Zhang 等，2025 · HI-SLAM2: Geometry-Aware Gaussian SLAM for Fast Monocular Scene Reconstruction](https://www.vision.cs.tum.edu/_media/spezial/bib/zhang2024hislam2.png)

适用图型　`architecture` `overview` `flow`

**先看**　关键帧缓冲区占据四个区域的交会处。沿不同颜色的短线，可以分别追踪跟踪、建图、闭环和离线优化。

1. 中心存放具体图像和相机，读者能判断共享的内容。
2. 沿右下方的蓝色路径反查，分清模型更新和关键帧更新。

**画法**　先写清每个模块向中心写入什么、从中心读出什么。按连接方向摆放模块，将频繁交互的端口移到相邻边。只给中心对象一次完整图示。

**核对**　这张图要表达共享关系。若工作只有单向先后顺序，直线排列会更容易读。

### 07 · Elastic Triangle Splatting　两项任务共用一段计算

[![Elastic Triangle Splatting · 两项任务共用一段计算](../assets/tum/07-ets.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ets.jpg)

[T Shi 等，2026 · Elastic Triangle Splatting](https://www.vision.cs.tum.edu/_media/spezial/bib/ets.jpg)

适用图型　`architecture` `mechanism` `overview`

**先看**　上排从球面到兔子，下排从松散三角形到街景。参数、渲染和监督放在两排之间，读者能看到两项任务共用哪些操作。

1. 两种起点用真实形态区分，纵向读就能比较。
2. 中间只出现一组操作，实线和虚线的方向值得单独核对。

**画法**　先独立画出两条路径，核对操作和参数的含义。将确实共用的部分合并置中，把有区别的输入与输出留在上下两侧。

**核对**　同一种操作不一定共享权重。若两条路径只在结构上类似，明确标出参数是否独立。

### 08 · IPFormer　让候选对象从照片走到三维结果

[![IPFormer · 让候选对象从照片走到三维结果](../assets/tum/08-ipformer.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ipformer.png)

[M Gross 等，2025 · IPFormer: Visual 3D Panoptic Scene Completion with Context-Adaptive Instance Proposals](https://www.vision.cs.tum.edu/_media/spezial/bib/ipformer.png)

适用图型　`overview` `mechanism` `flow`

**先看**　道路影像中的几个对象经彩色线条指向色块，再汇入补全模块。右侧用局部放大展示相邻实例的边界。

1. 按源位置排列线条终点，避免相邻连线互换顺序。
2. 右上小图和结果里的细框组成一对，读者可以追溯局部来源。

**画法**　选少量能看清轮廓的对象，在原图上定位，按垂直顺序排列对应色块。将多个对象汇入一次处理，在结果中保留可核查的相邻边界。

**核对**　颜色若只表示类别，不能据此推断跨视图的实例身份。需要证明对应时加编号或明确匹配线。

<a id="compare"></a>

## 结果对比

让读者用同样的条件检查相同部位。对齐比装饰更重要。

### 09 · NOVA3R　用两个观察量区分两种失败

[![NOVA3R · 用两个观察量区分两种失败](../assets/tum/09-nova3r.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/nova3r.png)

[W Chen 等，2026 · NOVA3R: Non-pixel-aligned Visual Transformer for Amodal 3D Reconstruction](https://www.vision.cs.tum.edu/_media/spezial/bib/nova3r.png)

适用图型　`comparison` `field` `cases`

**先看**　上下两行从相同的桌面影像出发。右侧两列分别按深度和密度着色，读者可以分别检查缺失和重复。

1. 纵读深度列，检查椅子和桌下被遮挡的区域。
2. 再纵读密度列，看高密度区域和缺失区域是否相同。

**画法**　先写出两个要验证的判断，再给每个判断配一种能暴露问题的观察量。每行放一种方法，每列展示一个观察量。同列锁定相机、单位和色域。

**核对**　两个色条都出现 0 到 1，仍可能表示不同物理量。读数只在同一列内比较，归一化方式写在图注里。

### 10 · Gradient-SDF　用两处纹理检验细节恢复

[![Gradient-SDF · 用两处纹理检验细节恢复](../assets/tum/10-gradient-sdf.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023high.png)

[L Sang 等，2023 · High-Quality RGB-D Reconstruction via Multi-View Uncalibrated Photometric Stereo and Gradient-SDF](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023high.png)

适用图型　`comparison` `cases`

**先看**　中列在相同部位画出绿框和红框。右列把两处纹理按固定顺序放大，上下两行分别给出初始与优化后的结果。

1. 中列两只小框承担定位任务，框内不放文字。
2. 比较右侧同色边框里的图案，尤其注意下方弧线能否分开。

**画法**　在一张母图上记录裁框坐标，再把坐标复制到已配准的结果图。导出等倍率细节，按原位置顺序摆放。可补 A、B 编号。

**核对**　避免单独锐化其中一幅。两处样本只能说明局部表现，整体提升还需要统计结果。

### 11 · VoxNeRF　让参考图、方法结果和用时放在一起

[![VoxNeRF · 让参考图、方法结果和用时放在一起](../assets/tum/11-voxnerf.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/wang2024voxnerf.png)

[S Wang 等，2025 · VoxNeRF: Bridging Voxel Representation and Neural Radiance Fields for Enhanced Indoor View Synthesis](https://www.vision.cs.tum.edu/_media/spezial/bib/wang2024voxnerf.png)

适用图型　`comparison` `effect`

**先看**　上排交代几何先验与真实图像，下排并列三种方法。每格重复同一组取样位置，用时贴在方法名旁。

1. 参考图也应展示被比较的细节。
2. 横着看相同位置的放大块，再读下方的成本。

**画法**　先排参考图，选一个边缘和一个纹理区域。给每种方法复用相同的取样框、局部图尺寸和标签顺序。时间数值用相同单位。

**核对**　比较速度时需核对硬件、分辨率和计时口径。若条件不同，把耗时移到带说明的表中。

### 12 · Semantic Self-adaptation　让同一条道路左右并排

[![Semantic Self-adaptation · 让同一条道路左右并排](../assets/tum/12-semantic-adaptation.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/bahmani2023ssa.png)

[S Bahmani 等，2023 · Semantic Self-adaptation: Enhancing Generalization with a Single Sample](https://www.vision.cs.tum.edu/_media/spezial/bib/bahmani2023ssa.png)

适用图型　`comparison` `cases`

**先看**　两张完整街景保持相近构图。可沿前车轮廓和路面向远处看，寻找两侧标签发生变化的位置。

1. 在左侧找出车轮附近和前方路面的色块。
2. 到右侧的同一位置核对。两边都展示完整画幅，适合逐点比较。

**画法**　复制一份原始画面，对两组预测应用同一调色表、透明度与遮罩规则。等宽并排，让相同物体落在各自画面的相同位置。

**核对**　颜色更平整仍可能分错。没有真值时，只描述标签变化，避免把变化直接解释成精度提升。

<a id="motion"></a>

## 迭代与运动

固定不应变化的元素，明确横轴表达的时间、帧序或迭代轮次。

### 13 · BA-T　让每次迭代都有可检查的结果

[![BA-T · 让每次迭代都有可检查的结果](../assets/tum/13-ba-t.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ba-t.jpg)

[G Zhang 等，2026 · BA-T: An Iterative Transformer for Two-View Bundle Adjustment](https://www.vision.cs.tum.edu/_media/spezial/bib/ba-t.jpg)

适用图型　`sequence` `mechanism` `field`

**先看**　顶行是连续迭代状态，中行是重建，底行是两幅输入各自的误差图。上下按列对齐，横看变化，竖看依据。

1. 单看一列，问自己能否对上迭代编号、重建和两幅误差图。
2. 横向扫过底部，青色与粉色边线始终指向两张输入。

**画法**　先定状态数，给每一步分配一列。把模型状态、重建和误差依次放上去。输入图的边色延续到下方对应误差图。

**核对**　随轮次变化的框不能视作固定采样窗。若要比较数值，所有轮次共用同一误差定义和色域。

### 14 · DynaTok　用上下两排分开运动与对齐

[![DynaTok · 用上下两排分开运动与对齐](../assets/tum/14-dynatok.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/dynatok.png)

[W Chen 等，2026 · DynaTok: Token-Based 4D Reconstruction from Partial Point Clouds](https://www.vision.cs.tum.edu/_media/spezial/bib/dynatok.png)

适用图型　`sequence` `comparison`

**先看**　上排点云边界明显转动，下排大致保持统一朝向。列下的符号标明各次取样，读者可以逐列核对。

1. 先看上排外轮廓，辨认旋转幅度。
2. 再看下排停车位的朝向和边界，沿同一列回查。

**画法**　选择能暴露方向变化的帧。上排保留原始变化，下排显示变换结果。两排共享列中心和取样标签，固定画布范围。

**核对**　逐帧自动缩放或手工旋正会掩盖漂移。若使用规范坐标，写明坐标变换来自哪里。

### 15 · TwoSquared　把输入帧和生成帧放在一条时间线上

[![TwoSquared · 把输入帧和生成帧放在一条时间线上](../assets/tum/15-twosquared.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/teaser_elephant.png)

[L Sang 等，2026 · TwoSquared: 4D reconstruction from 2D image pairs](https://www.vision.cs.tum.edu/_media/spezial/bib/teaser_elephant.png)

适用图型　`sequence` `teaser`

**先看**　带边框的输入图夹住一串去背景的网格。底部大象序列在中间再次插入输入图，形成两个连续片段。

1. 上排两端是输入，中间以轮廓说明连续变化。
2. 中间输入成为相邻两段共同的参照。

**画法**　先确定观测时刻，把输入放在时间轴上的真实位置。统一生成结果的相机、尺度和基线。用边框或短标签区分观测与预测。

**核对**　若间距均匀却非等时间取样，应标出时间戳。预测帧不能让读者误认成实拍帧。

### 16 · Flow4RT　把运动轨迹留在三维场景中

[![Flow4RT · 把运动轨迹留在三维场景中](../assets/tum/16-flow4rt.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4rt.jpg)

[S Qian 等，2026 · Flow4RT: Seeing Motion through Geometry](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4rt.jpg)

适用图型　`sequence` `spatial`

**先看**　摩托车和坡面提供方向感。多条彩色曲线横跨前后位置，较淡的远景让细线仍能被看清。

1. 车体轮廓和地面让轨迹有可追溯的空间起点。
2. 顺着轨迹向右看，检查交叉后是否还能追踪一条线。

**画法**　固定相机，选稀疏且空间上分散的跟踪点。保留一帧清晰主体，降低其他时刻的可见度。按深度处理前后遮挡，给时间方向一个明确标记。

**核对**　仅从封面无法确定颜色编码。若颜色代表时间或速度，需给出图例，不能让读者自行猜测。

<a id="space"></a>

## 空间关系

让人能在不同尺度或坐标系之间找回同一个位置。

### 17 · Initialization-Free BA　把相机位置和朝向画进点云

[![Initialization-Free BA · 把相机位置和朝向画进点云](../assets/tum/17-camera-poses.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/weber2026initialization.png)

[S Weber 等，2026 · Initialization-Free Bundle Adjustment Revisited: A Controlled Experimental Study](https://www.vision.cs.tum.edu/_media/spezial/bib/weber2026initialization.png)

适用图型　`spatial`

**先看**　灰褐色点云勾出建筑，红色相机视锥沿外圈分布。视锥既表达位置，也表达朝向。

1. 先看点云轮廓，找出建筑长轴。
2. 在稀疏处检查一个视锥的尖端与底面朝向。

**画法**　把相机外参转到点云坐标系。用相机中心和成像面四角构造线框，统一示意尺寸。先核对几台已知相机，再按需要抽稀。

**核对**　位姿方向用反会让视锥朝外。若做了抽稀，明确告知读者，不能再用图中数量表示采集密度。

### 18 · 4Seasons　让长路线的局部结构可读

[![4Seasons · 让长路线的局部结构可读](../assets/tum/18-4seasons.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/wenzel2020fourseasons.png)

[P. Wenzel 等，2020 · 4Seasons: A Cross-Season Dataset for Multi-Weather SLAM in Autonomous Driving](https://www.vision.cs.tum.edu/_media/spezial/bib/wenzel2020fourseasons.png)

适用图型　`spatial` `cases`

**先看**　大图保留整段路线，两个局部放大分别向上、下展开。底部用两排实景展示道路的外观差异。

1. 上方放大图占用路线外侧空白，不遮住整体结构。
2. 底部整齐的照片带提供外观语境，和点云承担不同任务。

**画法**　先把全图缩到栏宽，标记已经难以辨认的转角或交叉口。将放大图放入路线外的空白，从裁框邻近两角连接，不穿越其他证据。

**核对**　除非确实建立了对应关系，不要暗示底部照片与上方每个取样框逐一匹配。

### 19 · EchoMatch　同时解释能匹配和不能匹配的位置

[![EchoMatch · 同时解释能匹配和不能匹配的位置](../assets/tum/19-echomatch.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_ehm_echo.png)

[Y Xie 等，2025 · EchoMatch: Partial-to-Partial Shape Matching via Correspondence Reflection](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_ehm_echo.png)

适用图型　`mechanism` `spatial` `cases`

**先看**　两个人体的姿态不同。蓝色圈、点和虚线表达一类关系，粉色表达另一类关系，灰色表面保留形态。

1. 蓝圈贴着局部，文字放在身体轮廓外。
2. 顺着粉线检查两端的实际含义，避免仅凭颜色猜测方向。

**画法**　先摆好两个对象，给关键部位留空。每类关系只选一个容易核查的位置。标签、圈线和对应点同色，再用不同符号区分关系。

**核对**　不要为不存在的匹配画出确定的连线。可用空心点或终止符明确无对应，并在图例中说明。

### 20 · Higher-Order Ratio Cycles　让目标形状从复杂路网中显现

[![Higher-Order Ratio Cycles · 让目标形状从复杂路网中显现](../assets/tum/20-shape-path.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_roetzer_higher_order.png)

[P Roetzer 等，2025 · Higher-Order Ratio Cycles for Fast and Globally Optimal Shape Matching](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_roetzer_higher_order.png)

适用图型　`abstract` `spatial`

**先看**　左上给出吉他轮廓，左下给出路网。右侧保留完整街道，用更粗的橙色路径勾出目标形状。

1. 两个小输入分别回答要找什么、在哪里找。
2. 先读粗线形状，再顺着细线检查它如何嵌入路网。

**画法**　把轮廓与搜索范围缩成两个输入。结果占主要面积，底图采用较细的中性线条，路径同时加粗和着色。

**核对**　粗线可能盖住岔路口。若路径是否经过某个节点很重要，局部放大并标出节点。

<a id="evidence"></a>

## 多种证据

把总体数据与个例分开，明确每个小图能支持哪一项判断。

### 21 · Flow4R　一幅主结果配四个输出

[![Flow4R · 一幅主结果配四个输出](../assets/tum/21-flow4r.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4r.jpg)

[S Qian 等，2026 · Flow4R: Unifying 4D Reconstruction and Tracking with Scene Flow](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4r.jpg)

适用图型　`teaser` `overview` `field`

**先看**　中央摩托车点云占据最大面积。左上角放输入，右侧依次放点位置、场景流、位姿权重和置信度，轮廓可以互相对照。

1. 遮住右侧仍能辨认主体，说明主图可以独立成立。
2. 四幅小图共享轮廓，颜色的定义随输出而变。

**画法**　用一幅最有辨识度的结果确定视觉中心。再把同一帧的辅助输出裁到相同范围，沿空白边缘排齐。为每一项保留短名称。

**核对**　主图足以展示任务，辅助图用于区分输出。若要比较具体数值，拆出带单位和独立色条的图。

### 22 · CARLA Drone　在分布图旁给出真实视角

[![CARLA Drone · 在分布图旁给出真实视角](../assets/tum/22-carla-drone.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/meier2024cdrone.png)

[JM Meier 等，2024 · CARLA Drone: Monocular 3D Object Detection from a Different Perspective](https://www.vision.cs.tum.edu/_media/spezial/bib/meier2024cdrone.png)

适用图型　`distribution` `spatial`

**先看**　绿色、红色和蓝色相机符号分布在不同高度。每组用同色引线连接一幅街景或航拍样例，并在右侧附上分布。

1. 观察符号相对基线的位置，颜色区分数据来源。
2. 同色边框和引线使图像、相机和分布形成一组。

**画法**　先绘制有单位的坐标轴和数据点。在空白处为各组排等宽样例，选择有代表性的样本或类别，沿最近边连接。

**核对**　示例来自一组时不能暗示它恰好对应某个点。图例注明样例选择方式与轴的含义。

### 23 · Uncertainty Calibration　让总体统计与具体预测互相解释

[![Uncertainty Calibration · 让总体统计与具体预测互相解释](../assets/tum/23-calibration.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/tomani2021posthoc.png)

[C Tomani 等，2021 · Post-hoc Uncertainty Calibration for Domain Drift Scenarios](https://www.vision.cs.tum.edu/_media/spezial/bib/tomani2021posthoc.png)

适用图型　`distribution` `effect` `cases`

**先看**　左侧箱线图展示分布，右侧两张图片分别给出正确和错误预测。下方同一行列出每种方法在这两例上的置信度。

1. 先看分布和离散程度，读清纵轴。
2. 再沿一行比较两个样本，观察置信度与预测正误的关系。

**画法**　先把整体统计独立画好。挑一对能说明差异的例子，令图片中心与数值列中心对齐。统计图和行标签共用方法标记。

**核对**　样例帮助解释机制，不能代替总体指标。汇总统计和个例数值的口径需分别说明。

### 24 · Sublabel-Accurate Multilabeling　固定曲线，让更新的点自己说话

[![Sublabel-Accurate Multilabeling · 固定曲线，让更新的点自己说话](../assets/tum/24-sublabel.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021gcpr.png)

[Z. Ye 等，2021 · Sublabel-Accurate Multilabeling Meets Product Label Spaces](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021gcpr.png)

适用图型　`trend` `sequence` `mechanism`

**先看**　三幅图保留相同的蓝色曲线和坐标范围。点形、线条与小箭头标出每一步涉及的候选位置，下方只放一套图例。

1. 先记住左图的曲线低谷和红点。
2. 比较中右两图的点集和绿色折线，蓝色曲线是稳定参照。

**画法**　把不变的函数、坐标范围和刻度放在母版里。每一步只替换发生变化的点和线。给同一角色锁定标记形状。

**核对**　只在变量一致时共用坐标。若函数本身发生变化，应明示变化，避免读者以为只有采样点在移动。
