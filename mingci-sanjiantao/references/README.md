# 参考站拆解笔记

这些站点大多是 canvas / JavaScript 交互，AI 抓取网页时往往只能拿到文字。所以这里预先写好拆解笔记，agent 读笔记即可；需要时再打开链接核对。

只学版式、节奏和交互思路，不复制任何站点的代码、文字或图片。笔记基于 2026-12 的公开页面，版权归各站点作者。

| 参考站 | 链接 | 对应范式 / UI |
|---|---|---|
| Cameras and Lenses | https://ciechanow.ski/cameras-and-lenses/ | one-knob / quiet-longform |
| Mechanical Watch | https://ciechanow.ski/mechanical-watch/ | exploded-object / precise-cutaway |
| The Evolution of Trust | https://ncase.me/trust/ | play-a-game / hand-drawn-play |
| Seeing Theory | https://seeing-theory.brown.edu/ | intuition-to-formula, crowd-sim / flat-blocks |
| A Visual Introduction to Machine Learning | https://r2d3.us/visual-intro-to-machine-learning-part-1/ | scrolly / scroll-story |
| An Interactive Introduction to Fourier Transforms | https://www.jezzamon.com/fourier/ | intuition-to-formula |
| Red Blob Games | https://www.redblobgames.com/ | build-up / clean-tutorial |
| Mathigon | https://mathigon.org/ | textbook-guided, word-card / warm-textbook |
| Distill | https://distill.pub/ | 长文层级（通用） |
| The Pudding | https://pudding.cool/ | data-story / scroll-story |
| Josh W. Comeau | https://www.joshwcomeau.com/ | 小交互反馈（通用） |
| Load Balancing | https://samwho.dev/load-balancing/ | crowd-sim / flat-blocks |
| 3Blue1Brown | https://www.3blue1brown.com/ | intuition-to-formula |
| Explorable Explanations | https://explorabl.es/ | 合集，找更多参考 |
| Explained Visually | https://setosa.io/ev/ | one-knob |
| Circles Sines and Signals | https://jackschaedler.github.io/circles-sines-signals/ | 线稿图解感 |
| Visual Information Theory | https://colah.github.io/posts/2015-09-Visual-Information/ | textbook-guided（图示类比） |
| Up and Down the Ladder of Abstraction | https://worrydream.com/LadderOfAbstraction/ | one-knob |

---

## Cameras and Lenses（Bartosz Ciechanowski）
- **版式**：单栏长文，图嵌在段落之间，图比文字栏略宽。几乎没有装饰，只有文字和图。
- **交互**：每张图都可以拖动或带一个滑块，改一个量（光圈、焦距、物距），画面实时变化。文中直接讲到景深。
- **节奏**：一段文字只引出一个新想法，紧接一张让你亲手验证的图。
- **可学**：“一个想法一张可玩的图”；滑块两端含义清楚；全页克制只有一个强调色。
- **别学**：篇幅极长（上万字）。我们只取一张核心实验台。

## Mechanical Watch（Bartosz Ciechanowski）
- **版式**：同上，3D 模型是主角。
- **交互**：可旋转的 3D 部件，逐步增加零件，最后组合成整体。
- **可学**：先单个部件、再组合；部件高亮配一句作用说明。
- **别学**：零件数量太多，六年级只标 5 个以内。

## The Evolution of Trust（Nicky Case）
- **版式**：全屏手绘游戏场景，一屏一个环节，底部一个“继续”按钮。
- **交互**：玩家先亲自做选择（合作或欺骗），看到金币得失，再观看不同角色对战。
- **节奏**：先玩，后讲；每个新规则出现前都有一句俏皮旁白。
- **可学**：先体验后命名；简笔角色有性格；结尾总结清楚。
- **别学**：总时长约 30 分钟，我们压到 3–5 轮。

## Seeing Theory（Brown University）
- **版式**：大色块分章，每章一个可操作的概率实验。
- **交互**：掷硬币、抽样，图表实时累积。
- **可学**：色块分区；操作和图表并排；用多次试验让规律显现。
- **别学**：部分章节术语多，需要按六年级改写。

## A Visual Introduction to Machine Learning（R2D3）
- **版式**：滚动叙事，图固定在一侧，随段落变化。
- **交互**：只有滚动；数据点随滚动重新排列、分类。
- **可学**：sticky 图 + 分段文字；两种颜色贯穿全文代表两类。
- **别学**：数据点数量多，手机上要减少。

## An Interactive Introduction to Fourier Transforms（Jez Swanson）
- **版式**：长文，深色画布嵌入。
- **交互**：自己画一条线，看旋转圆圈把它重画出来。
- **可学**：让学生自己“输入”一个东西，看概念如何处理它。
- **别学**：深色画布在课本风格里显得突兀，按 UI 风格调色。

## Red Blob Games（Amit Patel）
- **版式**：干净的教程页，图在文字中间。
- **交互**：拖动起点终点、单步执行算法，看每一步的变化。
- **可学**：单步执行；新加的部分高亮；图和文字一一对应。

## Mathigon
- **版式**：课本式章节，暖色插画，内容分成很短的小块。
- **交互**：每读一小块就要回答或操作一下，才能继续往下。
- **可学**：“读一点、做一点”；题目就在正文里，不放在最后。
- **别学**：需要登录的部分不参考。

## Distill
- **版式**：学术期刊式长文，标题、作者、正文层级非常清楚，边注放在旁栏。
- **可学**：字号层级和留白；图注写法。

## The Pudding
- **版式**：每篇都是一个视觉专题，首屏大胆，配色因题而异。
- **交互**：滚动叙事 + 可筛选图表。
- **可学**：从一个具体的人或数字切入；大字首屏。

## Josh W. Comeau
- **版式**：博客，细腻的配色和插画。
- **交互**：按钮、开关的微动效（弹性、轻微位移）。
- **可学**：反馈动效的分寸：短、轻、有手感。

## Load Balancing（Sam Rose）
- **版式**：长文，嵌入小圆点模拟。
- **交互**：请求像小圆点一样流向服务器，换一种策略重跑。
- **可学**：用小圆点让抽象的“流量”看得见；一次只换一个策略。

## 3Blue1Brown
- **版式**：视频为主，配文字课。深蓝底数学动画。
- **可学**：先有图形直觉再有符号；颜色固定代表固定的量。

## Explorable Explanations
- 交互式讲解的合集站，用来找更多参考，不直接模仿。

## Explained Visually（Setosa）
- **版式**：一页讲一个概念，白底，交互图占主体。
- **可学**：一页一概念；滑块即说明。

## Circles Sines and Signals（Jack Schaedler）
- **版式**：黑白线稿，安静，每页一个小交互。
- **可学**：只用黑白和一个强调色也能讲清楚。

## Visual Information Theory（Chris Olah）
- **版式**：博客长文，手绘感图示。
- **可学**：用图示做类比，把抽象概念变成面积、形状。

## Up and Down the Ladder of Abstraction（Bret Victor）
- **版式**：交互论文，文字与可操作图交替。
- **可学**：先固定其他条件、只变一个；从具体到抽象一级级往上。
