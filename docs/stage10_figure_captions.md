# Stage 10｜研究圖說與使用方式

每圖附同名 320 dpi PNG 及向量 PDF。往南、往東、滯留、原省略依序 115、27、83、44 案。正值為降溫。所有區間皆為逐項 95% 區間，圖 10 的 p 值另依 Holm 校正。

## Figure 8 · [Distribution of Cooling Magnitude by Track Type](../figures/stage10/Fig8_distribution.png)

Each dot represents one high. Boxes span the interquartile range, with whiskers extending to the most extreme observations within 1.5 IQR of the quartiles. Lines show medians and diamonds show means of Method A anomaly differences.

研究問題 3、8。先看個案離散及負值，再介紹組平均。各型均有回暖個案，往東型右端高值已回查站溫。

## Figure 9 · [Mean Cooling Magnitude and 95% Confidence Intervals](../figures/stage10/Fig9_mean.png)

Points show event-weighted mean cooling in temperature anomalies. Bars are individual percentile intervals from 10,000 resamples of 42 complete winters, with the climatology held fixed.

研究問題 3、4、9。建議作主圖。往南及原省略組的整冬區間高於零。組間差異看圖 10，不從兩組誤差棒重疊程度判定。

### [Figure 9 補充版](../figures/stage10/Fig9_intervals.png)

Open markers denote conventional Student t intervals and filled markers denote winter block bootstrap intervals for the same means.

研究問題 9。並列課程與補充方法，解釋同冬群聚為何可能改變標準誤。

## Figure 10 · [Pairwise Differences in Mean Cooling Magnitude](../figures/stage10/Fig10_forest.png)

Each contrast subtracts the comparison group from Southward. Bars show unadjusted two-sided Welch 95% confidence intervals. The p-values are from two-sided Welch tests with Holm adjustment across the three primary contrasts.

研究問題 5–7。往南減往東、減滯留皆為正，往南減原省略區間跨零。建議先講 °C 差值再講校正後 p 值，避免將未拒絕解釋成等效。

## Figure 11 · [Cooling Occurrence and Cold Surge Occurrence](../figures/stage10/Fig11_occurrence.png)

Solid bars show the proportion of highs with lower observed post-peak mean temperature. Hatched bars show the proportion with at least one cold surge onset on local days −2 through +5. Labels give counts and denominators.

研究問題 1、2、8。往南 101 案原溫下降，其中 55 案無寒潮起日。兩根柱子代表可能交疊的條件，不能相減取得「只降溫」件數。此圖只比較描述比例。

## Figure 12 · [Cooling Magnitude under Different Definitions](../figures/stage10/Fig12_definitions.png)

Panels show mean anomaly differences for (a) two fixed 48-hour periods, (b) background minus the focus-window minimum and (c) −12 h minus +12 h. Bars show individual 95% winter block bootstrap intervals.

研究問題 9。三種平均排序相同，B 的幅度受取最低值影響，C 為探索。建議用於說明強度依定義而變。

## Figure S10-1 · [Distribution and Normal Q-Q Diagnostics](../figures/stage10/S10-1_diagnostics.png)

Histograms use common 2 °C bins. Normal Q-Q plots compare ordered event values with theoretical normal quantiles and fitted lines.

研究問題 4–7 的檢定前診斷。可說明往東型僅 27 案、尾部可能受極端值影響，圖形無法驗證個案獨立。

## Figure S10-2 · [Sensitivity to Background Period](../figures/stage10/S10-2_background.png)

Open points use the alternative background from −72 to −24 h, and filled points use −120 to −72 h. All means exclude the right endpoint. Bars are 95% winter block bootstrap intervals.

研究問題 9。改用較靠近峰值的背景使四型平均降幅均增加。建議用來解釋對零檢定的敏感性，不改主窗口。

## Figure S10-3 · [Raw Temperature vs Temperature Anomaly](../figures/stage10/S10-3_raw.png)

Mean cooling and the percentage of highs with a positive Method A difference are shown for observed temperatures and local-hour anomalies.

研究問題 1、8、9。兩種溫度的降幅平均排序相同，但原溫下降 200 案、距平下降 192 案。建議搭配圖 11 釐清「實際降溫」與「相對常年轉冷」。
