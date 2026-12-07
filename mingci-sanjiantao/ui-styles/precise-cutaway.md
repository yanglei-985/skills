# UI 风格 precise-cutaway · 精密剖面

用于：exploded-object。参考：Mechanical Watch、Cameras and Lenses。

## 一句话主题
工程图纸般精确的白底页面，主角是一个可以拆开的模型，细线标注像技术手册。

## 色值
```
--paper:  #F7F8FA
--ink:    #16191D
--line:   #9AA3AE   标注引线
--steel:  #4A5563   部件次色
--accent: #1F6FEB   当前选中部件
--film:   #0E1116
```

## 字体与字号
- 标题与正文：黑体栈；标注用等宽数字 `font-variant-numeric: tabular-nums`。
- 字号 4 档：60 / 26 / 18 / 14。

## 骨架
- 拆解视图占满宽（最宽 1120px），文字单栏 680px。
- 标注引线 1px，端点小圆点，标注文字 14px。

## 招牌组件
- **拆解视图**：一个“拆开 / 合上”切换；点部件，部件变 accent，右侧（手机在下方）出现名字和一句话作用。
- 播放器同 quiet-longform，但章节条用 steel，当前幕 accent。

## 这个风格特有的禁止
- 不用暖色。
- 标注最多 5 个。
