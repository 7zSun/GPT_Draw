# 计算机视觉与三维科研绘图 · TUM 图例

从 [TUM Computer Vision Group 论文列表](https://www.vision.cs.tum.edu/publications) 选取 60 张公开预览图。按读者要回答的问题选一组，查看缩略图，再沿图中的对应关系读解说。点击下表中的缩略图跳到对应解说。点击解说中的图片可查看源站文件。部分早期图例的源文件像素较少，适合学习版式，不能从中精读数值。

| 阅读任务 | 图例一 | 图例二 | 图例三 | 图例四 |
|---|---|---|---|---|
| [同一场景如何呈现多种信息](#scene)<br>01–04 | [<img src="../assets/tum/01-occufly.webp" width="155" alt="01 OccuFly"/>](#fig-01)<br>[01 · OccuFly](#fig-01) | [<img src="../assets/tum/02-semcityloc.webp" width="155" alt="02 SemCityLoc"/>](#fig-02)<br>[02 · SemCityLoc](#fig-02) | [<img src="../assets/tum/03-ortholoc.webp" width="155" alt="03 OrthoLoC"/>](#fig-03)<br>[03 · OrthoLoC](#fig-03) | [<img src="../assets/tum/04-groundiff.webp" width="155" alt="04 GrounDiff"/>](#fig-04)<br>[04 · GrounDiff](#fig-04) |
| [哪些步骤改变或共享数据](#method)<br>05–08 | [<img src="../assets/tum/05-segfly.webp" width="155" alt="05 SegFly"/>](#fig-05)<br>[05 · SegFly](#fig-05) | [<img src="../assets/tum/06-hi-slam2.webp" width="155" alt="06 HI-SLAM2"/>](#fig-06)<br>[06 · HI-SLAM2](#fig-06) | [<img src="../assets/tum/07-ets.webp" width="155" alt="07 Elastic Triangle Splatting"/>](#fig-07)<br>[07 · Elastic Triangle Splatting](#fig-07) | [<img src="../assets/tum/08-ipformer.webp" width="155" alt="08 IPFormer"/>](#fig-08)<br>[08 · IPFormer](#fig-08) |
| [差异出现在什么位置](#compare)<br>09–12 | [<img src="../assets/tum/09-nova3r.webp" width="155" alt="09 NOVA3R"/>](#fig-09)<br>[09 · NOVA3R](#fig-09) | [<img src="../assets/tum/10-gradient-sdf.webp" width="155" alt="10 Gradient-SDF"/>](#fig-10)<br>[10 · Gradient-SDF](#fig-10) | [<img src="../assets/tum/11-voxnerf.webp" width="155" alt="11 VoxNeRF"/>](#fig-11)<br>[11 · VoxNeRF](#fig-11) | [<img src="../assets/tum/12-semantic-adaptation.webp" width="155" alt="12 Semantic Self-adaptation"/>](#fig-12)<br>[12 · Semantic Self-adaptation](#fig-12) |
| [状态怎样随步骤或时间变化](#motion)<br>13–16 | [<img src="../assets/tum/13-ba-t.webp" width="155" alt="13 BA-T"/>](#fig-13)<br>[13 · BA-T](#fig-13) | [<img src="../assets/tum/14-dynatok.webp" width="155" alt="14 DynaTok"/>](#fig-14)<br>[14 · DynaTok](#fig-14) | [<img src="../assets/tum/15-twosquared.webp" width="155" alt="15 TwoSquared"/>](#fig-15)<br>[15 · TwoSquared](#fig-15) | [<img src="../assets/tum/16-flow4rt.webp" width="155" alt="16 Flow4RT"/>](#fig-16)<br>[16 · Flow4RT](#fig-16) |
| [位置与方向怎样对应](#space)<br>17–20 | [<img src="../assets/tum/17-camera-poses.webp" width="155" alt="17 Initialization-Free BA"/>](#fig-17)<br>[17 · Initialization-Free BA](#fig-17) | [<img src="../assets/tum/18-4seasons.webp" width="155" alt="18 4Seasons"/>](#fig-18)<br>[18 · 4Seasons](#fig-18) | [<img src="../assets/tum/19-echomatch.webp" width="155" alt="19 EchoMatch"/>](#fig-19)<br>[19 · EchoMatch](#fig-19) | [<img src="../assets/tum/20-shape-path.webp" width="155" alt="20 Higher-Order Ratio Cycles"/>](#fig-20)<br>[20 · Higher-Order Ratio Cycles](#fig-20) |
| [结论有哪几种证据](#evidence)<br>21–24 | [<img src="../assets/tum/21-flow4r.webp" width="155" alt="21 Flow4R"/>](#fig-21)<br>[21 · Flow4R](#fig-21) | [<img src="../assets/tum/22-carla-drone.webp" width="155" alt="22 CARLA Drone"/>](#fig-22)<br>[22 · CARLA Drone](#fig-22) | [<img src="../assets/tum/23-calibration.webp" width="155" alt="23 Uncertainty Calibration"/>](#fig-23)<br>[23 · Uncertainty Calibration](#fig-23) | [<img src="../assets/tum/24-sublabel.webp" width="155" alt="24 Sublabel-Accurate Multilabeling"/>](#fig-24)<br>[24 · Sublabel-Accurate Multilabeling](#fig-24) |
| [如何从表面找到剖面、采样点和局部方向](#geometry)<br>25–28 | [<img src="../assets/tum/25-diffcd.webp" width="155" alt="25 DiffCD"/>](#fig-25)<br>[25 · DiffCD](#fig-25) | [<img src="../assets/tum/26-gradient-grid.webp" width="155" alt="26 Gradient-SDF"/>](#fig-26)<br>[26 · Gradient-SDF](#fig-26) | [<img src="../assets/tum/27-sampling.webp" width="155" alt="27 Curvature-Guided Sampling"/>](#fig-27)<br>[27 · Curvature-Guided Sampling](#fig-27) | [<img src="../assets/tum/28-meshfeat.webp" width="155" alt="28 MeshFeat"/>](#fig-28)<br>[28 · MeshFeat](#fig-28) |
| [怎样把公式、图结构和离散操作画明白](#math)<br>29–32 | [<img src="../assets/tum/29-formula.webp" width="155" alt="29 Regularization Taxonomy"/>](#fig-29)<br>[29 · Regularization Taxonomy](#fig-29) | [<img src="../assets/tum/30-field-sum.webp" width="155" alt="30 Rotatable Data"/>](#fig-30)<br>[30 · Rotatable Data](#fig-30) | [<img src="../assets/tum/31-graph-matrix.webp" width="155" alt="31 Neural Path Finding"/>](#fig-31)<br>[31 · Neural Path Finding](#fig-31) | [<img src="../assets/tum/32-basis.webp" width="155" alt="32 Sublabel Discretization"/>](#fig-32)<br>[32 · Sublabel Discretization](#fig-32) |
| [如何追踪二维、三维与不同坐标系之间的对应](#registration)<br>33–36 | [<img src="../assets/tum/33-multigraph.webp" width="155" alt="33 Multi-Graph Matching"/>](#fig-33)<br>[33 · Multi-Graph Matching](#fig-33) | [<img src="../assets/tum/34-dh3d.webp" width="155" alt="34 DH3D"/>](#fig-34)<br>[34 · DH3D](#fig-34) | [<img src="../assets/tum/35-epipolar.webp" width="155" alt="35 Probabilistic Normal Epipolar Constraint"/>](#fig-35)<br>[35 · Probabilistic Normal Epipolar Constraint](#fig-35) | [<img src="../assets/tum/36-contour-map.webp" width="155" alt="36 2D-to-3D Shape Matching"/>](#fig-36)<br>[36 · 2D-to-3D Shape Matching](#fig-36) |
| [局部位置怎样对应曲线或分布](#signals)<br>37–40 | [<img src="../assets/tum/37-wave-signature.webp" width="155" alt="37 Wave Kernel Signature"/>](#fig-37)<br>[37 · Wave Kernel Signature](#fig-37) | [<img src="../assets/tum/38-profile.webp" width="155" alt="38 Variability Assessment"/>](#fig-38)<br>[38 · Variability Assessment](#fig-38) | [<img src="../assets/tum/39-map-histogram.webp" width="155" alt="39 Negative-Unlabeled Learning"/>](#fig-39)<br>[39 · Negative-Unlabeled Learning](#fig-39) | [<img src="../assets/tum/40-vector-field.webp" width="155" alt="40 Energy Dissipation"/>](#fig-40)<br>[40 · Energy Dissipation](#fig-40) |
| [如何展示条件变化、预算和失效原因](#conditions)<br>41–44 | [<img src="../assets/tum/41-stress-grid.webp" width="155" alt="41 Background Term"/>](#fig-41)<br>[41 · Background Term](#fig-41) | [<img src="../assets/tum/42-budget-grid.webp" width="155" alt="42 q-Space Deep Learning"/>](#fig-42)<br>[42 · q-Space Deep Learning](#fig-42) | [<img src="../assets/tum/43-time-cost.webp" width="155" alt="43 Variational Learning"/>](#fig-43)<br>[43 · Variational Learning](#fig-43) | [<img src="../assets/tum/44-failure-sketch.webp" width="155" alt="44 SparseAlign"/>](#fig-44)<br>[44 · SparseAlign](#fig-44) |
| [怎样区分外观成分、区域和边界差异](#layers)<br>45–48 | [<img src="../assets/tum/45-reflectance.webp" width="155" alt="45 HDR Reflectance"/>](#fig-45)<br>[45 · HDR Reflectance](#fig-45) | [<img src="../assets/tum/46-inside-labels.webp" width="155" alt="46 Semantic Image Decomposition"/>](#fig-46)<br>[46 · Semantic Image Decomposition](#fig-46) | [<img src="../assets/tum/47-contour-delta.webp" width="155" alt="47 Geo-Cuts"/>](#fig-47)<br>[47 · Geo-Cuts](#fig-47) | [<img src="../assets/tum/48-constraints.webp" width="155" alt="48 Beyond Connecting the Dots"/>](#fig-48)<br>[48 · Beyond Connecting the Dots](#fig-48) |
| [状态从哪里来，又如何传给下一步](#state)<br>49–52 | [<img src="../assets/tum/49-fusion.webp" width="155" alt="49 FuseNet"/>](#fig-49)<br>[49 · FuseNet](#fig-49) | [<img src="../assets/tum/50-match-matrix.webp" width="155" alt="50 Product Manifold Filter"/>](#fig-50)<br>[50 · Product Manifold Filter](#fig-50) | [<img src="../assets/tum/51-label-warp.webp" width="155" alt="51 Motion Cooperation"/>](#fig-51)<br>[51 · Motion Cooperation](#fig-51) | [<img src="../assets/tum/52-futures.webp" width="155" alt="52 Motion Prediction"/>](#fig-52)<br>[52 · Motion Prediction](#fig-52) |
| [坐标关系如何落到设备、曲线和影像上](#frames)<br>53–56 | [<img src="../assets/tum/53-sensor-frames.webp" width="155" alt="53 INS–Camera Calibration"/>](#fig-53)<br>[53 · INS–Camera Calibration](#fig-53) | [<img src="../assets/tum/54-pose-axes.webp" width="155" alt="54 Cumulative B-Splines"/>](#fig-54)<br>[54 · Cumulative B-Splines](#fig-54) | [<img src="../assets/tum/55-image-plane.webp" width="155" alt="55 Single View Reconstruction"/>](#fig-55)<br>[55 · Single View Reconstruction](#fig-55) | [<img src="../assets/tum/56-level-set.webp" width="155" alt="56 Shape Priors"/>](#fig-56)<br>[56 · Shape Priors](#fig-56) |
| [怎样把矩阵单元与实际对象对上](#index)<br>57–60 | [<img src="../assets/tum/57-shape-matrix.webp" width="155" alt="57 Geodesic Shape Matching"/>](#fig-57)<br>[57 · Geodesic Shape Matching](#fig-57) | [<img src="../assets/tum/58-joint-index.webp" width="155" alt="58 Product Label Spaces"/>](#fig-58)<br>[58 · Product Label Spaces](#fig-58) | [<img src="../assets/tum/59-cost-path.webp" width="155" alt="59 Integral Invariants"/>](#fig-59)<br>[59 · Integral Invariants](#fig-59) | [<img src="../assets/tum/60-symbol-pairs.webp" width="155" alt="60 Intrinsic Descriptors"/>](#fig-60)<br>[60 · Intrinsic Descriptors](#fig-60) |

**使用方法**　选定一张图后，指出一个应固定的条件和一个需要突出的变化。用手头材料重新构图。若现有材料无法支撑该关系，就换一种表达。可在仓库根目录运行 `python3 scripts/style.py comparison --examples` 查找适用图例，或用 `python3 scripts/style.py teaser --examples 01` 读取单例。若已有明确的问题，可用 `python3 scripts/style.py spatial --examples --topic registration` 只查该图型下的匹配与配准案例。主题名对应本页各组链接的锚点，运行 `python3 scripts/style.py --help` 可查看全部选项。

**容易混淆的选择**

- 展示多种外观表示可用 01 的分屏。核查同一位置的差异用 10 的双裁框。检查同一切面上的连续场用 25 的共面取样。
- 呈现视角和覆盖用 17 的视锥。检查匹配与配准用 34 的先分开再叠合。关心沿轨姿态变化用 54 的局部坐标架。
- 对照方法和观察量用 09。检查参数变化导致的失效用 41。展示相同预算下哪些方法无法输出用 42。
- 单个取样点对应曲线用 37。沿一条路径连续取值用 38。比较整片区域的分布用 39。

**来源与使用范围**　以下缩略图用于逐图讲解，原作归相应作者或权利人所有，不随仓库其他内容授权。年份沿用论文列表。图例分析和制作建议为独立归纳，不代表作者实际使用的软件、工程文件或参数。参考构图和标注方法，勿把图例作为新论文的素材或实验结果。

<a id="scene"></a>

## 场景主图

区分同一场景的几种表示。若读者要逐点比较，改看第 09、10 例。

<a id="fig-01"></a>

### 01 · OccuFly　在同一片街区里切换三种表示

[![OccuFly · 在同一片街区里切换三种表示](../assets/tum/01-occufly.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/occufly.png)

[M Gross 等，2026 · OccuFly: A 3D Vision Benchmark for Semantic Scene Completion from the Aerial Perspective](https://www.vision.cs.tum.edu/_media/spezial/bib/occufly.png)

适用图型　`teaser` `abstract` `spatial`

**先看**　沿着路缘看过两条白线。左段保留真实颜色，中段用类别着色，右段能看到体素的阶梯边缘。道路和楼体的走向把三段连成一幅图。

1. 盯住第一条分界线两侧的屋面与道路，检查轮廓能否接上。
2. 顺着右侧停车位看过去，类别色延续了，表面颗粒却变粗了。

**画法**　固定投影、相机和输出尺寸，分别渲染三层。用相邻的矩形蒙版揭示每一层，调节分界线，让它穿过连续结构。最后在各段下方标明表示方式。

**核对**　三段覆盖不同位置。若要证明某个屋角重建得更准，另排一组同位置的完整裁图。

<a id="fig-02"></a>

### 02 · SemCityLoc　让同一栋楼在两种视图里一眼可认

[![SemCityLoc · 让同一栋楼在两种视图里一眼可认](../assets/tum/02-semcityloc.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/semcityloc.jpg)

[J Mao 等，2026 · SemCityLoc: Aerial 6DoF Localization Using Semantic 3D City Models](https://www.vision.cs.tum.edu/_media/spezial/bib/semcityloc.jpg)

适用图型　`teaser` `spatial`

**先看**　左上斜放的航拍画面和右下模型都保留了围合的院落。屋顶红、墙面黄，周边楼群退成浅灰。

1. 先看小图的内院，再找大图中同形的空洞。
2. 屋顶和立面分色后，内院的空间关系在小尺寸下仍然可读。

**画法**　先选轮廓有辨识度的主体，再找两幅能同时看见这个轮廓的视图。只在对应部位复用强调色，其他建筑保留体量和阴影。

**核对**　这是项目封面。用于正文时应交代哪些颜色是人为标记，不能把视觉呼应当作已验证的配准。

<a id="fig-03"></a>

### 03 · OrthoLoC　把共用平面位置的图层拉开

[![OrthoLoC · 把共用平面位置的图层拉开](../assets/tum/03-ortholoc.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ortholoc.jpg)

[O Dhaouadi 等，2025 · OrthoLoC: UAV 6-DoF Localization and Calibration Using Orthographic Geodata](https://www.vision.cs.tum.edu/_media/spezial/bib/ortholoc.jpg)

适用图型　`teaser` `abstract` `spatial`

**先看**　上层显示街区外观，下层用蓝色表达另一种表面。两层沿竖向错开，视线从无人机落在上层标记点。

1. 上层四边限定了街区范围，留意两侧露出的下层。
2. 蓝色统一了下层的视觉角色，轮廓和明暗仍然给出体量。

**画法**　先将两层按同一地理范围裁出，复制相机和底板。沿同一轴平移上层，留出能看到下层建筑的距离。用一两个对应角点检查投影。

**核对**　画图时拉开的间距可能被当成真实高差。图注应写明分层仅用于展示，定量图还需标注实际单位。

<a id="fig-04"></a>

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

<a id="fig-05"></a>

### 05 · SegFly　先看空间关系，再追踪一个样本

[![SegFly · 先看空间关系，再追踪一个样本](../assets/tum/05-segfly.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/segfly.png)

[M Gross 等，2026 · SegFly: A Dataset and 2D-3D-2D Paradigm for Aerial RGB-Thermal Semantic Segmentation at Scale](https://www.vision.cs.tum.edu/_media/spezial/bib/segfly.png)

适用图型　`overview` `flow` `mechanism` `spatial`

**先看**　上半幅在三维场景中摆放多台相机。下半幅从一张图出发，经过三维表面，再投向可见光和热红外视图。

1. 黑色与蓝色相机重复出现，留意箭头在场景与相机之间的方向。
2. 沿下层找到三维表面，再顺着分支辨认两种图像。

**画法**　先选一个能贯穿两层的样本。上层只解释相机和场景的位置，下层画出该样本真实的中间结果。两层沿用同样的相机符号和类别颜色。

**核对**　若栏宽有限，优先保留投影方向和中间结果。右侧统计可以单列，避免缩小所有标签。

<a id="fig-06"></a>

### 06 · HI-SLAM2　把多个模块共用的状态放在中心

[![HI-SLAM2 · 把多个模块共用的状态放在中心](../assets/tum/06-hi-slam2.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/zhang2024hislam2.png)

[W Zhang 等，2025 · HI-SLAM2: Geometry-Aware Gaussian SLAM for Fast Monocular Scene Reconstruction](https://www.vision.cs.tum.edu/_media/spezial/bib/zhang2024hislam2.png)

适用图型　`architecture` `overview` `flow`

**先看**　关键帧缓冲区占据四个区域的交会处。沿不同颜色的短线，可以分别追踪跟踪、建图、闭环和离线优化。

1. 中心存放具体图像和相机，读者能判断共享的内容。
2. 沿右下方的蓝色路径反查，分清模型更新和关键帧更新。

**画法**　先写清每个模块向中心写入什么、从中心读出什么。按连接方向摆放模块，将频繁交互的端口移到相邻边。只给中心对象一次完整图示。

**核对**　这张图要表达共享关系。若工作只有单向先后顺序，直线排列会更容易读。

<a id="fig-07"></a>

### 07 · Elastic Triangle Splatting　两项任务共用一段计算

[![Elastic Triangle Splatting · 两项任务共用一段计算](../assets/tum/07-ets.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ets.jpg)

[T Shi 等，2026 · Elastic Triangle Splatting](https://www.vision.cs.tum.edu/_media/spezial/bib/ets.jpg)

适用图型　`architecture` `mechanism` `overview`

**先看**　上排从球面到兔子，下排从松散三角形到街景。参数、渲染和监督放在两排之间，读者能看到两项任务共用哪些操作。

1. 两种起点用真实形态区分，纵向读就能比较。
2. 中间只出现一组操作，实线和虚线的方向值得单独核对。

**画法**　先独立画出两条路径，核对操作和参数的含义。将确实共用的部分合并置中，把有区别的输入与输出留在上下两侧。

**核对**　同一种操作不一定共享权重。若两条路径只在结构上类似，明确标出参数是否独立。

<a id="fig-08"></a>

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

<a id="fig-09"></a>

### 09 · NOVA3R　用两个观察量区分两种失败

[![NOVA3R · 用两个观察量区分两种失败](../assets/tum/09-nova3r.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/nova3r.png)

[W Chen 等，2026 · NOVA3R: Non-pixel-aligned Visual Transformer for Amodal 3D Reconstruction](https://www.vision.cs.tum.edu/_media/spezial/bib/nova3r.png)

适用图型　`comparison` `field` `cases`

**先看**　上下两行从相同的桌面影像出发。右侧两列分别按深度和密度着色，读者可以分别检查缺失和重复。

1. 纵读深度列，检查椅子和桌下被遮挡的区域。
2. 再纵读密度列，看高密度区域和缺失区域是否相同。

**画法**　先写出两个要验证的判断，再给每个判断配一种能暴露问题的观察量。每行放一种方法，每列展示一个观察量。同列锁定相机、单位和色域。

**核对**　两个色条都出现 0 到 1，仍可能表示不同物理量。读数只在同一列内比较，归一化方式写在图注里。

<a id="fig-10"></a>

### 10 · Gradient-SDF　用两处纹理检验细节恢复

[![Gradient-SDF · 用两处纹理检验细节恢复](../assets/tum/10-gradient-sdf.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023high.png)

[L Sang 等，2023 · High-Quality RGB-D Reconstruction via Multi-View Uncalibrated Photometric Stereo and Gradient-SDF](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023high.png)

适用图型　`comparison` `cases`

**先看**　中列在相同部位画出绿框和红框。右列把两处纹理按固定顺序放大，上下两行分别给出初始与优化后的结果。

1. 中列两只小框承担定位任务，框内不放文字。
2. 比较右侧同色边框里的图案，尤其注意下方弧线能否分开。

**画法**　在一张母图上记录裁框坐标，再把坐标复制到已配准的结果图。导出等倍率细节，按原位置顺序摆放。可补 A、B 编号。

**核对**　避免单独锐化其中一幅。两处样本只能说明局部表现，整体提升还需要统计结果。

<a id="fig-11"></a>

### 11 · VoxNeRF　让参考图、方法结果和用时放在一起

[![VoxNeRF · 让参考图、方法结果和用时放在一起](../assets/tum/11-voxnerf.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/wang2024voxnerf.png)

[S Wang 等，2025 · VoxNeRF: Bridging Voxel Representation and Neural Radiance Fields for Enhanced Indoor View Synthesis](https://www.vision.cs.tum.edu/_media/spezial/bib/wang2024voxnerf.png)

适用图型　`comparison` `effect`

**先看**　上排交代几何先验与真实图像，下排并列三种方法。每格重复同一组取样位置，用时贴在方法名旁。

1. 参考图也应展示被比较的细节。
2. 横着看相同位置的放大块，再读下方的成本。

**画法**　先排参考图，选一个边缘和一个纹理区域。给每种方法复用相同的取样框、局部图尺寸和标签顺序。时间数值用相同单位。

**核对**　比较速度时需核对硬件、分辨率和计时口径。若条件不同，把耗时移到带说明的表中。

<a id="fig-12"></a>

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

<a id="fig-13"></a>

### 13 · BA-T　让每次迭代都有可检查的结果

[![BA-T · 让每次迭代都有可检查的结果](../assets/tum/13-ba-t.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ba-t.jpg)

[G Zhang 等，2026 · BA-T: An Iterative Transformer for Two-View Bundle Adjustment](https://www.vision.cs.tum.edu/_media/spezial/bib/ba-t.jpg)

适用图型　`sequence` `mechanism` `field`

**先看**　顶行是连续迭代状态，中行是重建，底行是两幅输入各自的误差图。上下按列对齐，横看变化，竖看依据。

1. 单看一列，问自己能否对上迭代编号、重建和两幅误差图。
2. 横向扫过底部，青色与粉色边线始终指向两张输入。

**画法**　先定状态数，给每一步分配一列。把模型状态、重建和误差依次放上去。输入图的边色延续到下方对应误差图。

**核对**　随轮次变化的框不能视作固定采样窗。若要比较数值，所有轮次共用同一误差定义和色域。

<a id="fig-14"></a>

### 14 · DynaTok　用上下两排分开运动与对齐

[![DynaTok · 用上下两排分开运动与对齐](../assets/tum/14-dynatok.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/dynatok.png)

[W Chen 等，2026 · DynaTok: Token-Based 4D Reconstruction from Partial Point Clouds](https://www.vision.cs.tum.edu/_media/spezial/bib/dynatok.png)

适用图型　`sequence` `comparison`

**先看**　上排点云边界明显转动，下排大致保持统一朝向。列下的符号标明各次取样，读者可以逐列核对。

1. 先看上排外轮廓，辨认旋转幅度。
2. 再看下排停车位的朝向和边界，沿同一列回查。

**画法**　选择能暴露方向变化的帧。上排保留原始变化，下排显示变换结果。两排共享列中心和取样标签，固定画布范围。

**核对**　逐帧自动缩放或手工旋正会掩盖漂移。若使用规范坐标，写明坐标变换来自哪里。

<a id="fig-15"></a>

### 15 · TwoSquared　把输入帧和生成帧放在一条时间线上

[![TwoSquared · 把输入帧和生成帧放在一条时间线上](../assets/tum/15-twosquared.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/teaser_elephant.png)

[L Sang 等，2026 · TwoSquared: 4D reconstruction from 2D image pairs](https://www.vision.cs.tum.edu/_media/spezial/bib/teaser_elephant.png)

适用图型　`sequence` `teaser`

**先看**　带边框的输入图夹住一串去背景的网格。底部大象序列在中间再次插入输入图，形成两个连续片段。

1. 上排两端是输入，中间以轮廓说明连续变化。
2. 中间输入成为相邻两段共同的参照。

**画法**　先确定观测时刻，把输入放在时间轴上的真实位置。统一生成结果的相机、尺度和基线。用边框或短标签区分观测与预测。

**核对**　若间距均匀却非等时间取样，应标出时间戳。预测帧不能让读者误认成实拍帧。

<a id="fig-16"></a>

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

<a id="fig-17"></a>

### 17 · Initialization-Free BA　把相机位置和朝向画进点云

[![Initialization-Free BA · 把相机位置和朝向画进点云](../assets/tum/17-camera-poses.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/weber2026initialization.png)

[S Weber 等，2026 · Initialization-Free Bundle Adjustment Revisited: A Controlled Experimental Study](https://www.vision.cs.tum.edu/_media/spezial/bib/weber2026initialization.png)

适用图型　`spatial`

**先看**　灰褐色点云勾出建筑，红色相机视锥沿外圈分布。视锥既表达位置，也表达朝向。

1. 先看点云轮廓，找出建筑长轴。
2. 在稀疏处检查一个视锥的尖端与底面朝向。

**画法**　把相机外参转到点云坐标系。用相机中心和成像面四角构造线框，统一示意尺寸。先核对几台已知相机，再按需要抽稀。

**核对**　位姿方向用反会让视锥朝外。若做了抽稀，明确告知读者，不能再用图中数量表示采集密度。

<a id="fig-18"></a>

### 18 · 4Seasons　让长路线的局部结构可读

[![4Seasons · 让长路线的局部结构可读](../assets/tum/18-4seasons.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/wenzel2020fourseasons.png)

[P. Wenzel 等，2020 · 4Seasons: A Cross-Season Dataset for Multi-Weather SLAM in Autonomous Driving](https://www.vision.cs.tum.edu/_media/spezial/bib/wenzel2020fourseasons.png)

适用图型　`spatial` `cases`

**先看**　大图保留整段路线，两个局部放大分别向上、下展开。底部用两排实景展示道路的外观差异。

1. 上方放大图占用路线外侧空白，不遮住整体结构。
2. 底部整齐的照片带提供外观语境，和点云承担不同任务。

**画法**　先把全图缩到栏宽，标记已经难以辨认的转角或交叉口。将放大图放入路线外的空白，从裁框邻近两角连接，不穿越其他证据。

**核对**　除非确实建立了对应关系，不要暗示底部照片与上方每个取样框逐一匹配。

<a id="fig-19"></a>

### 19 · EchoMatch　同时解释能匹配和不能匹配的位置

[![EchoMatch · 同时解释能匹配和不能匹配的位置](../assets/tum/19-echomatch.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_ehm_echo.png)

[Y Xie 等，2025 · EchoMatch: Partial-to-Partial Shape Matching via Correspondence Reflection](https://www.vision.cs.tum.edu/_media/spezial/bib/2025_ehm_echo.png)

适用图型　`mechanism` `spatial` `cases`

**先看**　两个人体的姿态不同。蓝色圈、点和虚线表达一类关系，粉色表达另一类关系，灰色表面保留形态。

1. 蓝圈贴着局部，文字放在身体轮廓外。
2. 顺着粉线检查两端的实际含义，避免仅凭颜色猜测方向。

**画法**　先摆好两个对象，给关键部位留空。每类关系只选一个容易核查的位置。标签、圈线和对应点同色，再用不同符号区分关系。

**核对**　不要为不存在的匹配画出确定的连线。可用空心点或终止符明确无对应，并在图例中说明。

<a id="fig-20"></a>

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

<a id="fig-21"></a>

### 21 · Flow4R　一幅主结果配四个输出

[![Flow4R · 一幅主结果配四个输出](../assets/tum/21-flow4r.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4r.jpg)

[S Qian 等，2026 · Flow4R: Unifying 4D Reconstruction and Tracking with Scene Flow](https://www.vision.cs.tum.edu/_media/spezial/bib/flow4r.jpg)

适用图型　`teaser` `overview` `field`

**先看**　中央摩托车点云占据最大面积。左上角放输入，右侧依次放点位置、场景流、位姿权重和置信度，轮廓可以互相对照。

1. 遮住右侧仍能辨认主体，说明主图可以独立成立。
2. 四幅小图共享轮廓，颜色的定义随输出而变。

**画法**　用一幅最有辨识度的结果确定视觉中心。再把同一帧的辅助输出裁到相同范围，沿空白边缘排齐。为每一项保留短名称。

**核对**　主图足以展示任务，辅助图用于区分输出。若要比较具体数值，拆出带单位和独立色条的图。

<a id="fig-22"></a>

### 22 · CARLA Drone　在分布图旁给出真实视角

[![CARLA Drone · 在分布图旁给出真实视角](../assets/tum/22-carla-drone.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/meier2024cdrone.png)

[JM Meier 等，2024 · CARLA Drone: Monocular 3D Object Detection from a Different Perspective](https://www.vision.cs.tum.edu/_media/spezial/bib/meier2024cdrone.png)

适用图型　`distribution` `spatial`

**先看**　绿色、红色和蓝色相机符号分布在不同高度。每组用同色引线连接一幅街景或航拍样例，并在右侧附上分布。

1. 观察符号相对基线的位置，颜色区分数据来源。
2. 同色边框和引线使图像、相机和分布形成一组。

**画法**　先绘制有单位的坐标轴和数据点。在空白处为各组排等宽样例，选择有代表性的样本或类别，沿最近边连接。

**核对**　示例来自一组时不能暗示它恰好对应某个点。图例注明样例选择方式与轴的含义。

<a id="fig-23"></a>

### 23 · Uncertainty Calibration　让总体统计与具体预测互相解释

[![Uncertainty Calibration · 让总体统计与具体预测互相解释](../assets/tum/23-calibration.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/tomani2021posthoc.png)

[C Tomani 等，2021 · Post-hoc Uncertainty Calibration for Domain Drift Scenarios](https://www.vision.cs.tum.edu/_media/spezial/bib/tomani2021posthoc.png)

适用图型　`distribution` `effect` `cases`

**先看**　左侧箱线图展示分布，右侧两张图片分别给出正确和错误预测。下方同一行列出每种方法在这两例上的置信度。

1. 先看分布和离散程度，读清纵轴。
2. 再沿一行比较两个样本，观察置信度与预测正误的关系。

**画法**　先把整体统计独立画好。挑一对能说明差异的例子，令图片中心与数值列中心对齐。统计图和行标签共用方法标记。

**核对**　样例帮助解释机制，不能代替总体指标。汇总统计和个例数值的口径需分别说明。

<a id="fig-24"></a>

### 24 · Sublabel-Accurate Multilabeling　固定曲线，让更新的点自己说话

[![Sublabel-Accurate Multilabeling · 固定曲线，让更新的点自己说话](../assets/tum/24-sublabel.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021gcpr.png)

[Z. Ye 等，2021 · Sublabel-Accurate Multilabeling Meets Product Label Spaces](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021gcpr.png)

适用图型　`trend` `sequence` `mechanism`

**先看**　三幅图保留相同的蓝色曲线和坐标范围。点形、线条与小箭头标出每一步涉及的候选位置，下方只放一套图例。

1. 先记住左图的曲线低谷和红点。
2. 比较中右两图的点集和绿色折线，蓝色曲线是稳定参照。

**画法**　把不变的函数、坐标范围和刻度放在母版里。每一步只替换发生变化的点和线。给同一角色锁定标记形状。

**核对**　只在变量一致时共用坐标。若函数本身发生变化，应明示变化，避免读者以为只有采样点在移动。

<a id="geometry"></a>

## 表面与采样

先固定相机和坐标系，决定读者需要检查的几何量。能从表面读出的信息留在表面，隐藏量引到切片或格网上。

<a id="fig-25"></a>

### 25 · DiffCD　在三维模型上标出二维场的切片位置

[![DiffCD · 在三维模型上标出二维场的切片位置](../assets/tum/25-diffcd.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/diffcd.png)

[L Härenstam-Nielsen 等，2024 · DiffCD: A Symmetric Differentiable Chamfer Distance for Neural Implicit Surface Fitting](https://www.vision.cs.tum.edu/_media/spezial/bib/diffcd.png)

适用图型　`spatial` `field` `comparison`

**先看**　斜穿兔耳的半透明平面标出取样位置。右侧两幅等值图让读者看见三维表面附近的变化。

1. 先找切面与耳部相交的位置。
2. 比较两幅图中两条细长轮廓的间隙。

**画法**　在同一平面上建立两个正交方向，按相同范围和步长对两种结果采样。将切片边色延续到二维图框，补上方向与共同色标。

**核对**　两张切片需共用位置、法向和面内方向。否则看似不同的轮廓可能来自翻转或偏移。

<a id="fig-26"></a>

### 26 · Gradient-SDF　逐层解释格网、梯度与表面

[![Gradient-SDF · 逐层解释格网、梯度与表面](../assets/tum/26-gradient-grid.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/sommer2022.png)

[C Sommer 等，2022 · Gradient-SDF: A Semi-Implicit Surface Representation for 3D Reconstruction](https://www.vision.cs.tum.edu/_media/spezial/bib/sommer2022.png)

适用图型　`mechanism` `spatial` `field`

**先看**　三列共用一条弯曲的绿色轮廓。先看到有颜色的格子，再看到格内的局部方向，最后只留下表面和方向标记。

1. 找出轮廓从格子哪一边穿过。
2. 挑一个格子，追踪它的方向标记如何出现在连续曲线上。

**画法**　先画一次轮廓并复制坐标。逐列增加采样值、方向和表面点，最后隐去格网。若只表达朝向，统一箭杆长度并标注归一化。

**核对**　采样点和投影点可能不同。需要解释位置变化时，用一两个样本画出移动方向。

<a id="fig-27"></a>

### 27 · Curvature-Guided Sampling　让采样策略在原表面上显现

[![Curvature-Guided Sampling · 让采样策略在原表面上显现](../assets/tum/27-sampling.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023.png)

[L Sang 等，2024 · Enhancing Surface Neural Implicits with Curvature-Guided Sampling and Uncertainty-Augmented Representations](https://www.vision.cs.tum.edu/_media/spezial/bib/sang2023.png)

适用图型　`comparison` `distribution` `spatial`

**先看**　浅色表面上覆盖红色点集。轮廓、褶皱和大片平坦区的疏密分布能在同一尺度下观察。

1. 先比较肩部与腰部的取样。
2. 再对照腹部平坦区域，判断点是否集中在少数结构附近。

**画法**　对两套点集使用相同相机、深度测试、点半径和透明度。底模保留低对比度阴影。需要比较预算时，列出各自的总点数。

**核对**　点投影到屏幕后会重叠。若声称单位面积采样更密，另给三维表面面积归一化统计。

<a id="fig-28"></a>

### 28 · MeshFeat　把多尺度结构与特征汇合画在一起

[![MeshFeat · 把多尺度结构与特征汇合画在一起](../assets/tum/28-meshfeat.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/mahajan2024meshfeat.jpg)

[M Mahajan 等，2024 · MeshFeat: Multi-Resolution Features for Neural Fields on Meshes](https://www.vision.cs.tum.edu/_media/spezial/bib/mahajan2024meshfeat.jpg)

适用图型　`architecture` `mechanism` `spatial`

**先看**　沿斜线排列的网格从细到粗，多个层级的输出指向同一组特征。形体的变化和特征的汇合可以分别追踪。

1. 从网格边长判断层级次序。
2. 沿黑色线条看各层在哪里汇合。

**画法**　复制同一视角下的主体，保留少量可辨别的网格级别。用一条轴表达简化顺序，用另一组短线画出各级特征的去向。

**核对**　注明省略的层级及真实聚合方式。外形变小容易被误读为空间缩放，应让三角形疏密承担分辨率表达。


<a id="math"></a>

## 公式与计算图解

选一个能由读者手工核对的局部操作。图形与公式共用变量名、顺序和索引。

<a id="fig-29"></a>

### 29 · Regularization Taxonomy　把术语直接接到公式的对应位置

[![Regularization Taxonomy · 把术语直接接到公式的对应位置](../assets/tum/29-formula.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/kukacka-et-al-2017.png)

[J. Kukačka 等，2017 · Regularization for Deep Learning: A Taxonomy](https://www.vision.cs.tum.edu/_media/spezial/bib/kukacka-et-al-2017.png)

适用图型　`mechanism` `abstract`

**先看**　一行目标函数保持完整。下方的短语通过竖线接回变量、函数和运算符，读者能按层次拆读。

1. 从公式最里层的变量开始。
2. 沿引线回看各术语指向单个符号还是一个整体。

**画法**　用数学排版生成公式，量出各项边界。短标注靠近公式，跨度大的整体说明放远一些。只在需要解释的项下画引线。

**核对**　别拆散上下标或把引线落在空格里。检查灰度打印后，单靠位置能否确定被解释的项。

<a id="fig-30"></a>

### 30 · Rotatable Data　把线性组合写成一条图像等式

[![Rotatable Data · 把线性组合写成一条图像等式](../assets/tum/30-field-sum.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/della-libera-et-al-2019.png)

[L. Della Libera 等，2019 · Deep Learning for 2D and 3D Rotatable Data: An Overview of Methods](https://www.vision.cs.tum.edu/_media/spezial/bib/della-libera-et-al-2019.png)

适用图型　`mechanism` `field` `abstract`

**先看**　两个方向不同的红蓝图样通过加号与等号连到斜向图样。图像本身承担了操作数的角色。

1. 先分辨两幅输入的正负分布。
2. 找出两者相消和同向叠加的区域。

**画法**　将各项放在同一采样格网上，按真实系数计算结果，再以共同零点和色标渲染。给各项留出相同的显示范围。

**核对**　只在确实满足等式时使用等号。不能把已经着色的 RGB 图直接相加来代替标量场运算。

<a id="fig-31"></a>

### 31 · Neural Path Finding　把节点变动和矩阵变化上下对齐

[![Neural Path Finding · 把节点变动和矩阵变化上下对齐](../assets/tum/31-graph-matrix.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/pathfinding_2022.png)

[L Hang 等，2022 · Biologically Inspired Neural Path Finding](https://www.vision.cs.tum.edu/_media/spezial/bib/pathfinding_2022.png)

适用图型　`mechanism` `architecture` `sequence`

**先看**　上排小图改变节点顺序并增加节点，下排显示对应矩阵。末列用浅蓝色标出新增行列。

1. 选一条边，在矩阵中找它的条目。
2. 区分重排行列与新增行列。

**画法**　用少数带编号的节点画出最小算例。每列在图下方排同一顺序的矩阵，给改变的整行或整列铺浅底。

**核对**　无向图要核查对称位置，有向图要标明行列分别代表起点还是终点。

<a id="fig-32"></a>

### 32 · Sublabel Discretization　共用横轴，解释区间和基函数的对应

[![Sublabel Discretization · 共用横轴，解释区间和基函数的对应](../assets/tum/32-basis.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/moellenhoff-iccv-2017.png)

[T. Möllenhoff 等，2017 · Sublabel-Accurate Discretization of Nonconvex Free-Discontinuity Problems](https://www.vision.cs.tum.edu/_media/spezial/bib/moellenhoff-iccv-2017.png)

适用图型　`mechanism` `trend`

**先看**　上层画分段区间，下层放折线基函数。相同横坐标的断点、峰值与支撑区间可直接上下核对。

1. 先看一个区间的端点。
2. 沿竖向对照下方相邻函数的交叠范围。

**画法**　先绘制共同的节点序列，复制横向坐标变换，再分别绘制区间条和基函数。关键位置加细虚线与下标。

**核对**　区间中点与节点容易混淆。避免用等宽排版替代实际非均匀采样间距。


<a id="registration"></a>

## 匹配与配准

先确定要表达的关系是匹配、坐标变换还是投影。分别核对同名点、变换方向和可见性。

<a id="fig-33"></a>

### 33 · Multi-Graph Matching　把多幅图的对应点接到一个三维参照上

[![Multi-Graph Matching · 把多幅图的对应点接到一个三维参照上](../assets/tum/33-multigraph.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021joint.png)

[Z Ye 等，2022 · Joint Deep Multi-Graph Matching and 3D Geometry Learning from Inhomogeneous 2D Image Collections](https://www.vision.cs.tum.edu/_media/spezial/bib/ye2021joint.png)

适用图型　`spatial` `mechanism` `overview`

**先看**　不同背景和视角的自行车围绕中央线框摆放。蓝线沿同一局部把图像和中间表示联系起来。

1. 选择容易认出的车轮中心。
2. 分别沿外围连线和内部连线回查对应关系。

**画法**　在统一坐标中画简化三维结构。围绕它排视图，让被标注点靠近中心。先完整画通一个点的多视图关系，其他点只保留编号。

**核对**　遮挡或不可见的点不要强行连接。虚线若另有含义，单独给出说明。

<a id="fig-34"></a>

### 34 · DH3D　拆开看匹配，叠起来看配准

[![DH3D · 拆开看匹配，叠起来看配准](../assets/tum/34-dh3d.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/du2020dh3d.png)

[J. Du 等，2020 · DH3D: Deep Hierarchical 3D Descriptors for Robust Large-Scale 6DoF Relocalization](https://www.vision.cs.tum.edu/_media/spezial/bib/du2020dh3d.png)

适用图型　`comparison` `spatial` `overview`

**先看**　上排两张街景交代观测条件。下排左侧并置两片点云和匹配线，右侧把点云变换到共同坐标中叠加。

1. 先看匹配线是否连接相同结构。
2. 再看叠合后边界有没有双影。

**画法**　为两组点云分配固定颜色。在左图仅为展示施加平移，在右图使用实际估计的刚体变换。保留能检查对齐的路缘或墙角。

**核对**　注明左侧示意偏移。若只选部分匹配线，交代筛选规则。视觉叠合不能单独证明误差大小。

<a id="fig-35"></a>

### 35 · Probabilistic Normal Epipolar Constraint　用透明平面解释空间约束

[![Probabilistic Normal Epipolar Constraint · 用透明平面解释空间约束](../assets/tum/35-epipolar.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/muhle2022pnec.png)

[D Muhle 等，2022 · The Probabilistic Normal Epipolar Constraint for Frame-To-Frame Rotation Optimization under Uncertain Feature Positions](https://www.vision.cs.tum.edu/_media/spezial/bib/muhle2022pnec.png)

适用图型　`spatial` `mechanism`

**先看**　两个相机中心和成像平面用黑线画出，彩色半透明面展示多条有关联的视线。左侧方向标记与平面的颜色呼应。

1. 先找两相机中心间的基线。
2. 沿一组同色平面和方向标记看它们共享哪些几何元素。

**画法**　先计算中心、投影面和观测射线，再挑能看见基线且平面不过度重合的视角。填色保持透明，关键交线最后绘制。

**核对**　示意扇面的张角不能直接当作置信区间。若面积或角度表示不确定性，应交代其定义和尺度。

<a id="fig-36"></a>

### 36 · 2D-to-3D Shape Matching　沿轮廓分段着色，追踪不同视角的对应

[![2D-to-3D Shape Matching · 沿轮廓分段着色，追踪不同视角的对应](../assets/tum/36-contour-map.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/lrsbc16.png)

[Z. Lähner 等，2016 · Efficient Globally Optimal 2D-to-3D Deformable Shape Matching](https://www.vision.cs.tum.edu/_media/spezial/bib/lrsbc16.png)

适用图型　`spatial` `comparison` `mechanism`

**先看**　左侧平面轮廓分成若干色段，右侧在三维人体的两个视角上沿表面画出对应曲线。

1. 从单条腿的红色曲线开始。
2. 检查旋转视角后颜色是否仍指向同一侧肢体。

**画法**　按弧段或已知对应编号分色，将曲线投到表面后再渲染两个角度。给接近或交叉的端点加方向符号。

**核对**　轮廓随视角改变。区分固定表面曲线与每个视角重新提取的可见外轮廓。


<a id="signals"></a>

## 空间位置与数值

让读者既能从几何位置找到数值，也能从数值回到原图。同一物理量采用一致的单位和范围。

<a id="fig-37"></a>

### 37 · Wave Kernel Signature　在主体四周放置取样点的曲线

[![Wave Kernel Signature · 在主体四周放置取样点的曲线](../assets/tum/37-wave-signature.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/aubry-et-al-4dmod11.png)

[M. Aubry 等，2011 · The Wave Kernel Signature: A Quantum Mechanical Approach To Shape Analysis](https://www.vision.cs.tum.edu/_media/spezial/bib/aubry-et-al-4dmod11.png)

适用图型　`spatial` `trend` `cases`

**先看**　动物模型居中，四条引线从局部点位连到四周的曲线。每条曲线都保留了空间来源。

1. 先找形态相似的两个取样点。
2. 顺着引线比较峰位和峰形。

**画法**　按取样点在屏幕上的方位分配小图，用邻近角连线。统一曲线坐标和单位，给点和小图配同一编号。

**核对**　若只比较形状，可标明归一化并保持相同处理。若比较幅值，禁止逐图自动缩放。

<a id="fig-38"></a>

### 38 · Variability Assessment　把一条空间路径展开为一维剖面

[![Variability Assessment · 把一条空间路径展开为一维剖面](../assets/tum/38-profile.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/veraart2022.png)

[J. Veraart 等，2022 · A data-driven variability assessment of brain diffusion MRI preprocessing pipelines](https://www.vision.cs.tum.edu/_media/spezial/bib/veraart2022.png)

适用图型　`trend` `spatial` `distribution`

**先看**　右侧参考图中一串蓝点定义取样路线。左侧三组曲线沿同一横轴展开，分别观察不同来源的变异。

1. 先辨认取样路径和节点顺序。
2. 沿同一横坐标纵向比较三组曲线。

**画法**　把起点、终点和一个转折点标在母图上。按累计距离或样点编号作横轴，将同一位置的统计量上下对齐。

**核对**　采样不均匀时，编号与距离不可混读。跨对象比较前需要确定可对应的采样位置。

<a id="fig-39"></a>

### 39 · Negative-Unlabeled Learning　一列同时展示响应位置和数值分布

[![Negative-Unlabeled Learning · 一列同时展示响应位置和数值分布](../assets/tum/39-map-histogram.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/swazinna-et-al-ismrm2019.png)

[P. Swazinna 等，2019 · Negative-Unlabeled Learning for Diffusion MRI](https://www.vision.cs.tum.edu/_media/spezial/bib/swazinna-et-al-ismrm2019.png)

适用图型　`field` `distribution` `comparison`

**先看**　每列上方是空间响应图，下方是分组直方图。上排显示高响应出现在哪里，下排显示不同组的数值是否分开。

1. 先沿列检查区域轮廓和高响应位置。
2. 再横向比较直方图重叠范围。

**画法**　固定母图、色标和统计掩膜。各列复用分箱边界，标明高度表示计数、频率还是密度。把区域标记和统计组名对应起来。

**核对**　个例图与多样本统计可能来自不同范围。分别写明汇总对象，不能默认下图只统计上面一幅图。

<a id="fig-40"></a>

### 40 · Energy Dissipation　在向量场上区分方向、路径和样本

[![Energy Dissipation · 在向量场上区分方向、路径和样本](../assets/tum/40-vector-field.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/moeller-et-al-19.png)

[M. Moeller 等，2019 · Controlling Neural Networks via Energy Dissipation](https://www.vision.cs.tum.edu/_media/spezial/bib/moeller-et-al-19.png)

适用图型　`field` `mechanism` `sequence`

**先看**　浅蓝箭头铺出局部方向，深蓝路径串起状态，橙色叉号与红色直线给出两种参照。

1. 先区分密集短箭头和实际路径。
2. 沿路径核对它与样本、参照线的相对位置。

**画法**　在规则格网上稀疏采样向量，压低箭头对比度。将真实迭代点和约束线放在最上层，使用不同点形和线型。

**核对**　箭头若归一化，只能比较方向。核对横纵轴比例和坐标正方向，避免视觉上改变夹角。


<a id="conditions"></a>

## 实验条件与失效

明确每一行和每一列改变的变量。区分未测、不可求解、零值和有输出但质量不佳。

<a id="fig-41"></a>

### 41 · Background Term　用双因素矩阵暴露方法失效的条件

[![Background Term · 用双因素矩阵暴露方法失效的条件](../assets/tum/41-stress-grid.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/jaimez2017cvpr.png)

[M. Jaimez 等，2017 · An Efficient Background Term for 3D Reconstruction and Tracking with Smooth Subdivision Surface Models](https://www.vision.cs.tum.edu/_media/spezial/bib/jaimez2017cvpr.png)

适用图型　`effect` `comparison` `cases`

**先看**　左侧小图标出不同范围，右侧的行分别改变处理方式，列改变参数。沿一行能看到形状从何处开始偏离。

1. 先固定一行，追踪参数变化导致的轮廓差异。
2. 在同一列比较哪一种处理仍保留目标结构。

**画法**　先画一个参数定义小图，随后让不同方法共享同一组设置、相机和光照。保留明显失效的格子，避免删去不利结果。

**核对**　两因素同时变化的对角线不能用于单因素归因。未控制的其他参数应在图注中说明。

<a id="fig-42"></a>

### 42 · q-Space Deep Learning　在预算表头写明采样量与代价

[![q-Space Deep Learning · 在预算表头写明采样量与代价](../assets/tum/42-budget-grid.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/golkov-et-al-miccai2015-qdl.png)

[V. Golkov 等，2015 · q-Space Deep Learning for Twelve-Fold Shorter and Model-Free Diffusion MRI Scans](https://www.vision.cs.tum.edu/_media/spezial/bib/golkov-et-al-miccai2015-qdl.png)

适用图型　`comparison` `effect` `cases`

**先看**　每列表头同时给出采样量与每张切片耗时。右上角保留原位置并写明欠定，读者能区别没有解与结果偏暗。

1. 先读表头中样本量和耗时两项。
2. 再查看右上角与同列下方的差异。

**画法**　将预算从高到低或从低到高固定排序。不能得到有效结果时保留格子，使用中性底色和明确原因，必要时加符号。

**核对**　不要用黑图、零分或相邻结果填补缺测。区分未运行、失败和数学上欠定。

<a id="fig-43"></a>

### 43 · Variational Learning　在训练步数曲线上标出等时刻

[![Variational Learning · 在训练步数曲线上标出等时刻](../assets/tum/43-time-cost.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/shen2024variational.png)

[Y Shen 等，2024 · Variational Learning is Effective for Large Deep Networks](https://www.vision.cs.tum.edu/_media/spezial/bib/shen2024variational.png)

适用图型　`trend` `effect` `comparison`

**先看**　曲线按训练步数展开，颜色区分优化方法，末端文字区分模型规模。图中另标训练时长，提供第二种比较依据。

1. 先读一对同规模的曲线。
2. 再找同一时长标记落在各自的哪个步数。

**画法**　从日志提取累计时间与步数，给共同预算加点和短标签。步数仍用统一横轴，只有少量时间点时直接标在曲线上。

**核对**　等步数和等耗时的排序可能不同。跨设备对比要说明硬件和计时范围，不能套用同一条时间换算轴。

<a id="fig-44"></a>

### 44 · SparseAlign　把相似的失败结果拆成不同几何原因

[![SparseAlign · 把相似的失败结果拆成不同几何原因](../assets/tum/44-failure-sketch.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/cvpr25_xia_2.png)

[Y Yuan 等，2025 · SparseAlign: A Fully Sparse Framework for Cooperative Object Detection](https://www.vision.cs.tum.edu/_media/spezial/bib/cvpr25_xia_2.png)

适用图型　`cases` `mechanism` `comparison`

**先看**　上方两幅图描述通信关系。下方用俯视格网分别展示中心缺失、采样间断和遮挡，读者能检查观测条件。

1. 在每幅小图里找出观测原点和可见边界。
2. 辨认哪些位置有点，哪些地方只有目标轮廓。

**画法**　先还原一个可核实的失败案例，再抽取最少元素画平面示意。固定传感器符号、可见点、目标边界和遮挡线的含义。

**核对**　明确区分示意与观测。只有最终误差图时，不足以断定是遮挡或采样造成的。


<a id="layers"></a>

## 外观分解与边界

先决定要比较像素值、区域覆盖还是轮廓位置。为这三类信息分配独立的视觉标记。

<a id="fig-45"></a>

### 45 · HDR Reflectance　把完整结果与外观分量分成两排

[![HDR Reflectance · 把完整结果与外观分量分成两排](../assets/tum/45-reflectance.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/haefner20213dv.png)

[B. Haefner 等，2021 · Recovering Real-world Reflectance Properties and Shading from HDR Imagery](https://www.vision.cs.tum.edu/_media/spezial/bib/haefner20213dv.png)

适用图型　`comparison` `mechanism` `field`

**先看**　上排并列基线、重建和参照，下排分开展示明暗、反照率和镜面反射。各格钟面位置一致，便于定位。

1. 先看钟面和桌面亮斑在上排的差异。
2. 回到下排，检查这些现象落在哪个分量中。

**画法**　先固定同机位裁切区域，再输出各个物理分量。用行标题区分结果与解释，给不同动态范围标明映射方式。

**核对**　若下排是同一结果的多种分量，写清共同来源，避免让读者误以为逐列对应上排方法。不能随意用加号表示合成。

<a id="fig-46"></a>

### 46 · Semantic Image Decomposition　把类别名直接放进可辨认的区域

[![Semantic Image Decomposition · 把类别名直接放进可辨认的区域](../assets/tum/46-inside-labels.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/cremers_ivc12.png)

[D. Cremers，2012 · Optimal Solutions for Semantic Image Decomposition](https://www.vision.cs.tum.edu/_media/spezial/bib/cremers_ivc12.png)

适用图型　`field` `spatial` `cases`

**先看**　街道、天空及两侧立面分别覆盖半透明色，底图的窗格和轮廓仍能辨认。大区域直接写入类名。

1. 留意透视收窄后仍有空间容纳文字的位置。
2. 观察颜色叠加后是否还能辨认底图边缘。

**画法**　对每个连通区计算离边界最远的内部点，检查文字矩形是否完全落在区内。窄长区移到图外用引线连接，过小区域改为编号。

**核对**　凹多边形的质心可能位于外部。半透明色会受底图影响，需精确辨类时另给纯色图例。

<a id="fig-47"></a>

### 47 · Geo-Cuts　只填充两条轮廓不重合的区域

[![Geo-Cuts · 只填充两条轮廓不重合的区域](../assets/tum/47-contour-delta.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/boykov_et_al_eccv06.jpg)

[Y. Boykov 等，2006 · An integral solution to surface evolution PDEs via Geo-Cuts](https://www.vision.cs.tum.edu/_media/spezial/bib/boykov_et_al_eccv06.jpg)

适用图型　`comparison` `field` `mechanism`

**先看**　红蓝两条闭合轮廓有多处交点。绿色填充集中在两条线之间，共同覆盖区留白，差异出现在哪一侧很直观。

1. 先看两条线在哪些位置相交。
2. 沿轮廓寻找宽度最大的差异带。

**画法**　对齐两幅二值掩膜，绘制两条边界并对异或区域着色。要区别新增与缺失时，将两个有向差集分色并分别标注。

**核对**　异或面积与边界距离含义不同。未配准时不能将差异带直接解释为真实变化。

<a id="fig-48"></a>

### 48 · Beyond Connecting the Dots　分开标记给定点和求得的轮廓

[![Beyond Connecting the Dots · 分开标记给定点和求得的轮廓](../assets/tum/48-constraints.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/windheuser_et_al_iccv09.jpg)

[T. Windheuser 等，2009 · Beyond Connecting the Dots: A Polynomial-time Algorithm for Segmentation and Boundary Estimation with Imprecise User Input](https://www.vision.cs.tum.edu/_media/spezial/bib/windheuser_et_al_iccv09.jpg)

适用图型　`mechanism` `cases` `spatial`

**先看**　绿色方点稀疏分布在指尖和指缝附近，黄色线沿边缘连续延伸。点与线让输入提示和曲线结果各自可辨。

1. 观察相邻点之间有多长的边界没有直接提示。
2. 检查曲线在细长凹口处如何转向。

**画法**　先绘制结果线，再把输入提示放在上层。用形状区分给定点与算法补出的点。若同时画真值，分配独立线型。

**核对**　软约束不保证曲线穿过提示点。不可为追求整齐移动提示或修正预测边界。


<a id="state"></a>

## 信息传递与预测

沿一份输入追到输出。分清模型连接、时间顺序、数据关联和假设分支，给各类关系明确的画法。

<a id="fig-49"></a>

### 49 · FuseNet　主图保留重复连接，只放大一个融合操作

[![FuseNet · 主图保留重复连接，只放大一个融合操作](../assets/tum/49-fusion.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/hazirbasma2016fusenet.png)

[C. Hazirbas 等，2016 · FuseNet: Incorporating Depth into Semantic Segmentation via Fusion-based CNN Architecture](https://www.vision.cs.tum.edu/_media/spezial/bib/hazirbasma2016fusenet.png)

适用图型　`architecture` `overview` `mechanism`

**先看**　上下两排编码器由多处红色虚线相连。右下角只展开一次局部算子，主图仍能看见整体分辨率变化。

1. 先数哪些层有跨分支连接。
2. 再看小图中两路信号怎样汇入一个操作。

**画法**　将同尺度特征沿竖轴对齐，用一致符号标记重复位置。在主体旁的空白处展开一例，明确相加、拼接或门控。

**核对**　只有操作确实相同的层才能共用这一幅放大图。特征块的尺寸如果只是示意，避免暗示真实通道数。

<a id="fig-50"></a>

### 50 · Product Manifold Filter　把匹配矩阵与对应后的形状逐列对照

[![Product Manifold Filter · 把匹配矩阵与对应后的形状逐列对照](../assets/tum/50-match-matrix.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/2017_productmanifoldfilter.png)

[M. Vestner 等，2017 · Product Manifold Filter: Non-Rigid Shape Correspondence via Kernel Density Estimation in the Product Space](https://www.vision.cs.tum.edu/_media/spezial/bib/2017_productmanifoldfilter.png)

适用图型　`sequence` `field` `mechanism`

**先看**　上排是不同轮次的矩阵及红色匹配路径，下排以相同颜色顺序标出形状对应。读者可以回查矩阵异常段影响了哪个部位。

1. 从左侧参考轮廓选一段颜色。
2. 在每列对照矩阵路径和下方颜色是否连续。

**画法**　确定源和目标的点序，一次性锁定各轮次的行列顺序及色带。矩阵下方放同一轮得到的几何结果。

**核对**　只有点序具备可比性时，才可解释对角结构。不可单独重排每一轮来制造收敛印象。

<a id="fig-51"></a>

### 51 · Motion Cooperation　并排展示相邻帧和随运动传播的标签

[![Motion Cooperation · 并排展示相邻帧和随运动传播的标签](../assets/tum/51-label-warp.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/jaimez_et_al_3dv15.png)

[M. Jaimez 等，2015 · Motion Cooperation: Smooth Piece-Wise Rigid Scene Flow from RGB-D Images](https://www.vision.cs.tum.edu/_media/spezial/bib/jaimez_et_al_3dv15.png)

适用图型　`sequence` `flow` `comparison`

**先看**　上排是相邻画面，下排是原始运动分区和变换后的标签。白色箭头从源区域内部指向下一帧的对应位置。

1. 在上排确定发生位移的对象。
2. 沿下排同色区域检查传播方向。

**画法**　将两帧上下对应到各自的标签图。对少数对象选内部锚点，按实测变换确定终点。给新出现、遮挡和无效区预留独立标记。

**核对**　变换标签不等于下一帧独立真值。箭头只表示对象对应时，不应按其屏幕长度解释位移大小。

<a id="fig-52"></a>

### 52 · Motion Prediction　共享一段历史，分行展开多种未来

[![Motion Prediction · 共享一段历史，分行展开多种未来](../assets/tum/52-futures.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/curreli2025nonisotropic.png)

[C Curreli 等，2025 · Nonisotropic Gaussian Diffusion for Realistic 3D Human Motion Prediction](https://www.vision.cs.tum.edu/_media/spezial/bib/curreli2025nonisotropic.png)

适用图型　`sequence` `cases` `distribution`

**先看**　绿色历史只显示一次。后续灰色真实轨迹与多行蓝色预测按时刻对齐，读者可以纵向比较同一时刻的不同姿态。

1. 定位最后一个共同观测时刻。
2. 向下看相同预测时刻，比较不同轨迹从哪里开始分开。

**画法**　将历史段放在左上方。真实后续和每条预测从同一列开始，保持相机、尺度、时间步长和基线一致。

**核对**　说明候选选择方式。事后挑出的最近预测不能写成默认输出，等间距的候选行也不表示等概率。


<a id="frames"></a>

## 相机与坐标系

先标定义坐标的实体，再画变换、投影或截交关系。核对各坐标系方向、单位及示意缩放。

<a id="fig-53"></a>

### 53 · INS–Camera Calibration　在设备照片上解释待估计的坐标变换

[![INS–Camera Calibration · 在设备照片上解释待估计的坐标变换](../assets/tum/53-sensor-frames.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/bender_sdf2014.png)

[D. Bender 等，2014 · INS-Camera Calibration without Ground Control Points](https://www.vision.cs.tum.edu/_media/spezial/bib/bender_sdf2014.png)

适用图型　`spatial` `mechanism` `overview`

**先看**　图片下沿画出两组局部坐标轴，短引线指向设备区域。虚线弧把两个坐标系间的待求关系与实物位置分开。

1. 从轴原点找到各自代表的传感器。
2. 辨认哪一条线表达待估计的相对关系。

**画法**　先在照片里定位安装位置。把坐标系平移到空白区，用引线接回安装点。标明变换方向和未知量，保持同一套轴符号。

**核对**　照片不能直接给出精确外参。坐标轴若未按真实姿态投影，应明确写作示意。

<a id="fig-54"></a>

### 54 · Cumulative B-Splines　沿一条轨迹画稀疏的局部坐标架

[![Cumulative B-Splines · 沿一条轨迹画稀疏的局部坐标架](../assets/tum/54-pose-axes.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/sommer19spline.png)

[C. Sommer 等，2020 · Efficient Derivative Computation for Cumulative B-Splines on Lie Groups](https://www.vision.cs.tum.edu/_media/spezial/bib/sommer19spline.png)

适用图型　`spatial` `sequence`

**先看**　右侧多条曲线上出现成组的彩色短轴。曲线说明位置，短轴补充相机朝向的变化。

1. 沿轨迹先看位置转折。
2. 选同一轴色，追踪转弯前后的姿态。

**画法**　从每个位姿取平移和旋转矩阵，沿三个局部基向量画等长短轴。固定采样间隔，拥挤处只保留关键姿态并注明抽样规则。

**核对**　核对位姿是从相机到世界还是反向。按弧长采样不能直接用间距体现速度。

<a id="fig-55"></a>

### 55 · Single View Reconstruction　让模型从源影像平面伸出

[![Single View Reconstruction · 让模型从源影像平面伸出](../assets/tum/55-image-plane.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/oswald_toeppe_cremers_cvpr12.jpg)

[M. R. Oswald 等，2012 · Fast and Globally Optimal Single View Reconstruction of Curved Objects](https://www.vision.cs.tum.edu/_media/spezial/bib/oswald_toeppe_cremers_cvpr12.jpg)

适用图型　`teaser` `spatial` `abstract`

**先看**　主体是一架停在地面的飞机。保留倾斜的原始照片作为平面，机翼超出图像边缘，空间延伸很直观。

1. 先找照片四角及原画幅。
2. 沿机翼观察模型如何从图像平面延伸出来。

**画法**　把照片映射到由相机参数确定的图像平面，叠加同一坐标系的三维结果。用侧视角表现深度，处理遮挡并保留一小段平面边缘。

**核对**　这种图适合解释二维与三维的关系。若要检查重投影误差，还需从原机位展示对齐结果。

<a id="fig-56"></a>

### 56 · Shape Priors　把隐式函数的等值线投回原平面

[![Shape Priors · 把隐式函数的等值线投回原平面](../assets/tum/56-level-set.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/cremers_handbook2011.png)

[D. Cremers，2011 · Image Segmentation with Shape Priors: Explicit Versus Implicit Representations](https://www.vision.cs.tum.edu/_media/spezial/bib/cremers_handbook2011.png)

适用图型　`mechanism` `field` `spatial`

**先看**　半透明水平面与起伏曲面相交形成红色轮廓。正下方的蓝线给出同一条轮廓在二维域中的位置。

1. 先看水平面切过曲面的部位。
2. 对照下方投影轮廓，检查凹口朝向。

**画法**　给函数曲面选择一个明确阈值，求出等值线后复制其平面坐标到下层。用不同颜色和少量投影辅助线表示两种视图。

**核对**　高度可能代表函数值而非物理高程。给出阈值含义，正负方向和垂直缩放要清楚。


<a id="index"></a>

## 矩阵与索引

先选定对象顺序和索引规则。让读者能从任意一个格子、路径点或符号找回对应对象。

<a id="fig-57"></a>

### 57 · Geodesic Shape Matching　用缩略轮廓替代矩阵边缘的长名称

[![Geodesic Shape Matching · 用缩略轮廓替代矩阵边缘的长名称](../assets/tum/57-shape-matrix.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/frs-et-al-06.jpg)

[F. R. Schmidt 等，2006 · Shape Matching by Variational Computation of Geodesics on a Manifold](https://www.vision.cs.tum.edu/_media/spezial/bib/frs-et-al-06.jpg)

适用图型　`field` `distribution` `comparison`

**先看**　上方和左侧按同样顺序放置轮廓。主对角线和深浅块的对象组合可直接沿行列读出。

1. 选取一个深色的非对角格。
2. 向左和向上找到该格比较的两个形状。

**画法**　把缩略图中心对准行列中心。若是对称距离矩阵，两轴使用同一排列。另补色标和单位，缩小仍难分辨时加短编号。

**核对**　深色究竟是距离小还是相似度低要明确。聚类排序需要说明规则，避免从排列本身推断真实类别。

<a id="fig-58"></a>

### 58 · Product Label Spaces　用行列边栏说明两个选择怎样组合

[![Product Label Spaces · 用行列边栏说明两个选择怎样组合](../assets/tum/58-joint-index.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/gc10_ml.png)

[B. Goldluecke 等，2010 · Convex Relaxation for Multilabel Problems with Product Label Spaces](https://www.vision.cs.tum.edu/_media/spezial/bib/gc10_ml.png)

适用图型　`mechanism` `field`

**先看**　矩阵左边和下边各有一条索引向量。两个标红的分量在矩阵内交于同样标红的单元。

1. 先分别读取两条向量中被选中的索引。
2. 检查它们与矩阵交点是否严格对齐。

**画法**　从一个具体标签组合开始，按同一格宽排向量和矩阵，底色只强调当前行标、列标和对应项。

**核对**　单一亮格适合确定性选择。展示软分配时保留其余权重，不要只展示最大项却称为完整分布。

<a id="fig-59"></a>

### 59 · Integral Invariants　把求解路径直接叠到代价矩阵上

[![Integral Invariants · 把求解路径直接叠到代价矩阵上](../assets/tum/59-cost-path.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/manay_et_al_pami06.jpg)

[S. Manay 等，2006 · Integral invariants for shape matching](https://www.vision.cs.tum.edu/_media/spezial/bib/manay_et_al_pami06.jpg)

适用图型　`field` `mechanism` `sequence`

**先看**　灰度底图保留全部候选的局部结构，浅色折线跨越矩阵。路径的突变位置和背景模式可以一起读。

1. 沿路径寻找明显的横向或纵向偏移。
2. 检查偏移处的底图是否有多个相邻候选区。

**画法**　用横纵轴分别标明两组有序样本。按实际矩阵索引连接路径，使用窄描边保持明暗背景上的可见性，标出起终点。

**核对**　确认行列顺序、图像原点和坐标轴方向。路径能否反向或跳步取决于算法，不要为美观做无依据的平滑。

<a id="fig-60"></a>

### 60 · Intrinsic Descriptors　用形状标对应部位，用颜色标对象

[![Intrinsic Descriptors · 用形状标对应部位，用颜色标对象](../assets/tum/60-symbol-pairs.webp)](https://www.vision.cs.tum.edu/_media/spezial/bib/windheus-bmvc14.png)

[T. Windheuser 等，2014 · Optimal Intrinsic Descriptors for Non-Rigid Shape Analysis](https://www.vision.cs.tum.edu/_media/spezial/bib/windheus-bmvc14.png)

适用图型　`spatial` `comparison` `cases`

**先看**　三个姿态中，叉号、圆点和方块标在对应部位。同一姿态内颜色一致，即使不画长连线也能追踪同名点。

1. 只追踪方块，检查它在不同姿态中的位置。
2. 再看同一幅图的各个符号，分清对象身份与部位身份。

**画法**　为一类变量固定符号，为另一类变量固定颜色。优先标少量代表点，重复视图沿用相同的图例。

**核对**　符号数量过多时改用编号。灰度下仍需能凭视图标题判断对象，并凭符号找到对应点。
