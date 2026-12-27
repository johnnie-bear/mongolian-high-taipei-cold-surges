# 冬季蒙古高壓移動路徑型態與臺北降溫及寒潮事件之關聯

## 逐圖閱讀指南

先看圖 S19 的時間演變，再讀圖 S29 的降幅差與圖 S35 的發生率，最後比較圖 S45 和 S46。這條閱讀順序從個案內的變化走到跨冬統計，可避免把四種不同的問題混在一起。下文數據檔名以專案根目錄為準。

全期為 1979/80 至 2020/21 共 42 冬，以十二月年份命名。四類數列固定按南移、東移、滯留、遺漏排列，三個組間對照則以南移對東移、滯留、遺漏排列。遺漏型是原分類未納入三大類的比較樣本，保留這 44 例並不表示已確認第四種獨立機制。

臺北站 466920 於 1992 年 2 月至 1997 年 8 月由師院站 466921 接續。兩種資料各 516 份，未做插值或均一化。三個日低溫缺值均在 1979 年夏季，冬季不受影響。高壓採既有索引，211 個舊表頭未作為日期依據。

除特別說明外，區間為 95%。信賴區間反映重複抽樣程序的涵蓋能力。p 值是假設虛無假設及模型成立時，得到至少同樣極端統計量的機率，不能當成虛無假設成立的機率。Holm 法將同一檢定家族的 p 值從小排到大，依剩餘項數調整並保持單調。個別區間與多重校正後的決策可能不同。

# Figure S1 — Winter tracks over East Asia

![Figure S1 — Winter tracks over East Asia](figures/S01.png)

## 1. 這張圖想回答什麼問題？

高壓分布變化為何值得接著看臺北？

## 2. 使用哪些研究資料？

原研究 269 個中心路徑，前期 149 例、後期 120 例。

資料來源為 `data/processed/mongolian_high_events.csv`、`results/stage12_interdecadal_summary.csv`。

## 3. 使用什麼統計方法？

$$
\bar N_j=\frac{\sum_{w\in j}N_w}{n_j},\quad \Delta=\bar N_2-\bar N_1
$$

先計算冬季 w 的指標 N，再除以該期冬數 n（23 或 19）。相對改變另以差值除以前期平均。若指標為氣溫則解讀攝氏度差。

## 4. 這張圖怎麼看？

左右兩幅看經緯度，紅往南、藍往東、橙滯留、綠為省略組。先找北緯四十度，再看南下後的終點。

## 5. 主要研究結果

南移型前期 48/23＝2.09 次／冬，後期 67/19＝3.53 次／冬，增加 68.97%。

## 6. 統計意義

前期較長，線條多寡必須換算每冬率。

## 7. 大氣科學上的物理意義

氣壓中心西偏時，東側仍可能有向南的氣流。

## 8. Discussion

原研究用東亞經向風平方序列的氣候遷移指數辨識轉折。臺北分析沿用分界，不是看過臺北資料再選分期。

## 9. 研究限制

地圖只記錄可追蹤中心，無法辨認氣團軌跡。

## 10. 一句話結論

南移型變得常見，是否伴隨寒潮仍要查臺北觀測。

## 11. English figure caption

Figure S1. Tracks of 269 high centers in (a) 1979–2001 and (b) 2002–2020, in degrees longitude and latitude. Red shows Southward, blue Eastward, orange Stationary and green omitted paths. Chang and Ko (2026), Fig. 7, reproduced in two panels.

# Figure S2 — Winter temperature distributions

![Figure S2 — Winter temperature distributions](figures/S02.png)

## 1. 這張圖想回答什麼問題？

雙側變化都要保留嗎？

## 2. 使用哪些研究資料？

CODiS 官方日最低氣溫與逐時觀測分開使用。參考季為每年十一月至隔年三月，共 6,353 日。

資料來源為 `data/processed/taipei_winter_temperature.csv`、`results/cold_surge_thresholds.csv`、`results/fig01_density_check.csv`。

## 3. 使用什麼統計方法？

$$
h=(n-1)p,\quad Q_p=x_k+(h-k)(x_{k+1}-x_k),\quad k=\lfloor h\rfloor
$$

各變數分別由小到大排序，從零編號。n 為有效日數，p 為分位比例。取 h 的整數部分 k，再按小數部分內插。遇同值不打散。

## 4. 這張圖怎麼看？

橫軸皆為度，縱軸密度須乘組距才能讀成比例。由左至右是最低溫、降幅與回升。

## 5. 主要研究結果

日低溫第十、二十分位為 11.5、13.0°C，降溫與回升第九十分位為 3.6、2.2°C。

## 6. 統計意義

兩個第九十百分位來自不同分布，不能互換。

## 7. 大氣科學上的物理意義

夜間低溫與兩日冷空氣變化屬不同訊號。

## 8. Discussion

先把前兩天最低溫接回來再取十一月，因此十一月一日有完整歷史。保留零與反向變化，才是原定的整體分位數。

## 9. 研究限制

離散至十分之一度會在分位點形成同值群。

## 10. 一句話結論

兩年代採同一把低溫與溫變尺度。

## 11. English figure caption

Figure S2. Taipei, 1979/80–2020/21 reference winters. November–March density histograms for 6,353 dates. Blue 0.5°C bins show (a) daily minimum, (b) two-day drop and (c) one-day rise. Colored dashes identify the 10th and 20th percentiles in (a) and 90th percentiles in (b,c). Gray zero lines separate signs.

# Figure S3 — Days below the cold threshold

![Figure S3 — Days below the cold threshold](figures/S03.png)

## 1. 這張圖想回答什麼問題？

低溫日為何不到一成？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/cold_surge_thresholds.csv`、`data/processed/taipei_daily_tmin.csv`。

## 3. 使用什麼統計方法？

$$
h=(n-1)p,\quad Q_p=x_k+(h-k)(x_{k+1}-x_k),\quad k=\lfloor h\rfloor
$$

各變數分別由小到大排序，從零編號。n 為有效日數，p 為分位比例。取 h 的整數部分 k，再按小數部分內插。遇同值不打散。

## 4. 這張圖怎麼看？

橫軸日最低溫、縱軸日數。紅色虛線左側才合格，綠線是解除條件之一。

## 5. 主要研究結果

6,353 日中有 618 日低於 11.5°C，占 9.73%，另有 31 日恰等於門檻。

## 6. 統計意義

剛好等於門檻的三十一日不能用小於等於納入。

## 7. 大氣科學上的物理意義

同一冷氣團停留會在左尾貢獻好幾天。

## 8. Discussion

低溫判定用嚴格小於，回升護欄卻容許等於 11.5°C。相同門檻用在進入和退出時，邊界不同。

## 9. 研究限制

不能把直方圖左尾面積解讀為獨立寒潮率。

## 10. 一句話結論

離散觀測的嚴格小於條件會改變尾端日數。

## 11. English figure caption

Figure S3. Taipei, 1979/80–2020/21 reference winters. Counts per temperature bin for 6,353 November–March daily minima (°C). Red and green dashes mark P10 and P20. Blue heights count days, including consecutive observations.

# Figure S4 — Effect of requiring extreme cold

![Figure S4 — Effect of requiring extreme cold](figures/S04.png)

## 1. 這張圖想回答什麼問題？

加上事件內必須極冷，影響多大？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/cold_surge_definition_comparison.csv`。

## 3. 使用什麼統計方法？

$$
D_{48}=T_{t-2}-T_t,\quad g=\min\{t:T_t<11.5\ \lor\ D_{48}\ge3.6\},\quad s=g-1
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

藍橘兩柱都沿用舊結束規則，縱軸是跨冬累計場數。

## 5. 主要研究結果

317 場降為 189 場，少 128 場（40.38%）。

## 6. 統計意義

分母用三百一十七場，保留率為 59.62%。

## 7. 大氣科學上的物理意義

從暖背景出發，即使迅速降溫，終點仍可能偏暖。

## 8. Discussion

若同時改起始和退場就無法追溯原因。先固定結束規則再比較，才能確認這 128 場是因始終未進入極端低溫而移除。

## 9. 研究限制

這一步尚未修正持續低溫分割，不可把橘柱當正式結果。

## 10. 一句話結論

加入低溫要求會排除四成原候選事件。

## 11. English figure caption

Figure S4. Taipei, 1979/80–2020/21 reference winters. Prior rules only. DJF onset totals under original Rule B for the broad OR trigger (blue) and the subset ever below 11.5°C (orange). Labels count events over 42 winters.

# Figure S5 — Yearly sensitivity to the cold requirement

![Figure S5 — Yearly sensitivity to the cold requirement](figures/S05.png)

## 1. 這張圖想回答什麼問題？

篩選會等比例改變每年次數嗎？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/cold_surge_annual_counts.csv`、`results/cold_surge_definition_comparison.csv`。

## 3. 使用什麼統計方法？

$$
D_{48}=T_{t-2}-T_t,\quad g=\min\{t:T_t<11.5\ \lor\ D_{48}\ge3.6\},\quad s=g-1
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

沿同一年垂直比較藍圓與橘方，兩線相接代表那一年未刪除。

## 5. 主要研究結果

逐冬原有 5–12 場，加入低溫要求後為 0–9 場，2018/19 冬為零。

## 6. 統計意義

這是同一批日期的巢狀比較，不宜當兩個獨立樣本。

## 7. 大氣科學上的物理意義

偏暖冬季即使有幾次快速降溫，也可能沒有跨過低溫門檻。

## 8. Discussion

冬季年份按十二月標記。二〇一八冬含二〇一九年一、二月，與曆年統計不同。

## 9. 研究限制

零場冬季仍是有效觀測，不是缺測。

## 10. 一句話結論

冬季有快速降溫，仍可能沒有達標的低溫事件。

## 11. English figure caption

Figure S5. Taipei, 1979/80–2020/21 reference winters. Prior DJF counts by December year under original Rule B. Blue circles show all OR events and orange squares require a sub-P10 minimum. Lines connect consecutive winters.

# Figure S6 — Event properties under the prior rules

![Figure S6 — Event properties under the prior rules](figures/S06.png)

## 1. 這張圖想回答什麼問題？

越冷的事件是否一定降得越快？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/cold_surge_definition_comparison.csv`。

## 3. 使用什麼統計方法？

$$
D_{48}=T_{t-2}-T_t,\quad g=\min\{t:T_t<11.5\ \lor\ D_{48}\ge3.6\},\quad s=g-1
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

從左到右看冷度、強度與天數。箱內白線是中位數，散點仍保留。

## 5. 主要研究結果

平均最低溫由 11.09 降為 9.44°C，降幅由 4.05 降為 3.77°C，長度由 4.79 增為 5.67 日。

## 6. 統計意義

平均冷度數值下降表示更冷，強度則是正值越大降得越多。

## 7. 大氣科學上的物理意義

低溫已建立時，起始日前後反而可能回暖。

## 8. Discussion

冷度用一個區間的最小值，強度只用兩個時刻。這個差別解釋了為何兩項平均不必同方向移動。

## 9. 研究限制

舊規則會在持續冷期內再次開案，影響負強度尾端。

## 10. 一句話結論

保留下來的寒潮更冷、更長，起始降幅卻較小。

## 11. English figure caption

Figure S6. Taipei, 1979/80–2020/21 reference winters. Prior DJF distributions for 317 broad (blue) and 189 screened (orange) events. Panels show (a) minimum and (b) onset-centered drop in °C and (c) inclusive duration in days. Boxes show quartiles, white lines medians and isolated points extremes beyond the whiskers.

# Figure S7 — Minimum temperatures of discarded events

![Figure S7 — Minimum temperatures of discarded events](figures/S07.png)

## 1. 這張圖想回答什麼問題？

被排除的都只是差一點達標嗎？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/cold_surge_removed_events.csv`、`results/cold_surge_removed_summary.csv`。

## 3. 使用什麼統計方法？

$$
D_{48}=T_{t-2}-T_t,\quad g=\min\{t:T_t<11.5\ \lor\ D_{48}\ge3.6\},\quad s=g-1
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

依事件最低溫而非觸發日溫度分箱。綠橘線只幫助定位。

## 5. 主要研究結果

剔除的 128 場全部僅由急降觸發。最低溫平均 13.54°C，範圍 11.5–17.8°C，其中 41 場高於 14°C。

## 6. 統計意義

有四場恰為 11.5°C，另有五場高於 17°C，兩種情形都不合格。

## 7. 大氣科學上的物理意義

快速變冷對人體仍可能有感，但與持續極冷的意義不同。

## 8. Discussion

按降幅觸發的日期和事件最低溫常是不同天。即使觸發日頗暖，也要等到事件完整結束才能決定是否刪除。

## 9. 研究限制

排除只反映定義選擇，不能反推沒有冷空氣影響。

## 10. 一句話結論

偏暖環境也可能出現急降。

## 11. English figure caption

Figure S7. Taipei, 1979/80–2020/21 reference winters. Blue bars count the 128 DJF events removed from the prior OR set by minimum temperature (°C). Dashed lines mark 11.5°C (red), 14°C (green) and 17°C (orange). Only the first is a selection boundary.

# Figure S8 — Five trigger and retreat examples

![Figure S8 — Five trigger and retreat examples](figures/S08.png)

## 1. 這張圖想回答什麼問題？

第一次符合條件時要不要直接計入？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `data/processed/cold_surges_original_or_rule_B.csv`、`data/processed/taipei_daily_tmin.csv`。

## 3. 使用什麼統計方法？

$$
D_{48}=T_{t-2}-T_t,\quad g=\min\{t:T_t<11.5\ \lor\ D_{48}\ge3.6\},\quad s=g-1
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

逐列沿日期看折線和陰影。第一列直接低溫，第二列先降後冷，第三列未達冷標，第四列兩者兼具，第五列觸發和結束訊號同日成立。

## 5. 主要研究結果

只有 (c) 未通過低溫要求。(e) 於 1990 年 2 月 24 日觸發，起算日回推到 23 日。

## 6. 統計意義

回推一天會改變跨月個案的歸屬。

## 7. 大氣科學上的物理意義

先快速降溫再達低溫的過程可能跨兩個夜晚。

## 8. Discussion

第五例在二月二十四日符合觸發也符合舊退場訊號，原 B 規則等隔天才檢查結束。若採 A，事件邊界會不同。

## 9. 研究限制

這是依類型選的五個例子，不能用四比五推算保留率。

## 10. 一句話結論

先定位觸發，再檢查完整事件的最低溫。

## 11. English figure caption

Figure S8. Taipei, 1979/80–2020/21 reference winters. Five prior-rule examples. Daily minima (°C) follow the blue points, shaded dates span each event and dashes mark 11.5 and 13°C. From top to bottom, (a) cold alone, (b) rapid drop then cold, (c) rapid drop without cold, (d) both and (e) coincident trigger and retreat criteria. Labels locate milestones.

# Figure S9 — Winter counts after revising retreat

![Figure S9 — Winter counts after revising retreat](figures/S09.png)

## 1. 這張圖想回答什麼問題？

延後結束會低估低溫暴露嗎？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/stage7_modified_rule_b_annual_counts.csv`、`results/stage7_rule_b_comparison.csv`。

## 3. 使用什麼統計方法？

$$
e=\min_{t>g}\{t:T_t>13\ \lor\ (T_t-T_{t-1}\ge2.2\ \land\ T_t\ge11.5)\}
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

藍實線是原結束日，橘虛線是正式結果。重合時代表兩版場數一樣。

## 5. 主要研究結果

修訂後由 189 降至 179 場，每冬 4.50 降至 4.26 場，DJF 不重複涵蓋日卻由 1,031 增至 1,047 日。

## 6. 統計意義

相差十場，涵蓋的不同日期卻增加十六天。

## 7. 大氣科學上的物理意義

短暫回升未離開冷環境，仍可能是同一段寒冷過程。

## 8. Discussion

新舊規則涵蓋率由 27.20% 升至 27.62%。這個增量不能直接由事件平均天數乘場數推估，因為邊界可能共用。

## 9. 研究限制

場數相等也可能改變事件尾端，不能只比總次數。

## 10. 一句話結論

持續低溫較少被拆開，場次減少仍可涵蓋更多日子。

## 11. English figure caption

Figure S9. Taipei, 1979/80–2020/21 reference winters. DJF cold-qualified counts by winter year. Blue solid and orange dashed lines show original and modified Rule B. Points mark onset totals, including zero winters.

# Figure S10 — Duration and intensity after revising retreat

![Figure S10 — Duration and intensity after revising retreat](figures/S10.png)

## 1. 這張圖想回答什麼問題？

為什麼只改結束規則也改變強度？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/stage7_rule_b_comparison.csv`、`data/processed/cold_surges_modified_rule_b.csv`。

## 3. 使用什麼統計方法？

$$
e=\min_{t>g}\{t:T_t>13\ \lor\ (T_t-T_{t-1}\ge2.2\ \land\ T_t\ge11.5)\}
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

左圖先看持續時間，中圖看最低溫，右圖特別注意零以下的點。

## 5. 主要研究結果

平均長度 5.67→6.04 日，最低溫 9.44→9.42°C，降幅 3.77→4.15°C，負降幅場數 20→10。

## 6. 統計意義

中位持續時間兩版皆五天，平均數較能反映長事件變化。

## 7. 大氣科學上的物理意義

回暖中的再觸發可能使第二段看似負降溫。

## 8. Discussion

這不是把原本兩場的強度取平均，而是保留較早起日重算事件特徵。合併後最低溫也取完整區間最小值。

## 9. 研究限制

兩版事件無法全部一一對應，不能直接做配對平均檢定。

## 10. 一句話結論

解除規則改變事件切分，也改變起始溫變的樣本組成。

## 11. English figure caption

Figure S10. Taipei, 1979/80–2020/21 reference winters. Blue and orange boxes compare 189 prior and 179 final DJF events. Left to right, inclusive duration (days), minimum (°C) and signed onset drop (°C). Center lines show medians, boxes the middle half and dots outlying values.

# Figure S11 — Persistent cold in January 1981

![Figure S11 — Persistent cold in January 1981](figures/S11.png)

## 1. 這張圖想回答什麼問題？

一月十四日算回暖還是結束？

## 2. 使用哪些研究資料？

官方日最低溫以連續日曆計算差分，使用 6,353 個參考日。逐冬場數按開始日落在十二月至二月計，正式目錄 179 場。

資料來源為 `results/stage7_modified_rule_b_special_cases.csv`、`data/processed/taipei_daily_tmin.csv`。

## 3. 使用什麼統計方法？

$$
e=\min_{t>g}\{t:T_t>13\ \lor\ (T_t-T_{t-1}\ge2.2\ \land\ T_t\ge11.5)\}
$$

T 為官方日低溫（°C）。未在事件中時，低溫或急降任一成立即觸發，觸發日 g 往前一天為開始日 s。B 規則從隔天找解除日 e。舊版升溫 2.2°C 即可解除，定稿另要求此時至少 11.5°C，或直接高於 13°C。低溫篩選需整段最低值低於 11.5°C。長度為 e−s+1，起始降幅取 s 前一日減後一日。

## 4. 這張圖怎麼看？

兩列用同一條氣溫線。對照紅線與上下陰影，十四日同屬舊版兩場。

## 5. 主要研究結果

1 月 13 日 5.8°C，14 日 9.0°C，升幅 3.2°C。舊規則分成 6、7 日兩段，修訂後共 12 個相異日期。

## 6. 統計意義

六加七要扣掉共享的一天，不能當十三日暴露。

## 7. 大氣科學上的物理意義

回暖達標仍只有九度，絕對低溫尚未解除。

## 8. Discussion

十日到十九日是冷日連續段，九日和二十日為定義納入的起訖日。寒潮十二天不等於連續十二天低於門檻。

## 9. 研究限制

連續低溫不保證只有一個天氣系統，這是觀測事件的切法。

## 10. 一句話結論

低溫期內短暫回升不一定代表冷空氣影響結束。

## 11. English figure caption

Figure S11. Taipei, 1979/80–2020/21 reference winters. Daily minima (black points, °C) around 10–19 January 1981. The red dashed threshold is 11.5°C. Upper blue spans show two prior events sharing 14 January. Lower orange shading shows the final 9–20 January event.

# Figure S12 — Time coordinates for temperature and onset

![Figure S12 — Time coordinates for temperature and onset](figures/S12.png)

## 1. 這張圖想回答什麼問題？

同一條時間軸上有幾種單位？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `data/processed/high_relative_temperature_anomaly.csv`、`data/processed/high_cold_surge_matching.csv`。

## 3. 使用什麼統計方法？

$$
M_i=I\{\exists s:-2\le s-H_i\le5\}
$$

H 是峰值的臺北日期，s 是寒潮開始日。A 窗內有任一起日就記 1。B 再與實際追蹤日期相交，C 限峰值當日至後五日。端點都包含。比較不同分母時要重算各自比例。

## 4. 這張圖怎麼看？

上三列相對實際峰值，末列相對臺北日期。空心點不算入，實心點算入。

## 5. 主要研究結果

每個高壓有 57 個六小時觀測點，兩個均溫窗各 8 點，寒潮可配對的起始日共 8 日。

## 6. 統計意義

八個六小時點與八個日曆日只是數字相同。

## 7. 方法意義與解讀界線

站溫可在高壓峰前變冷，保留峰前日期有物理合理性。

## 8. Discussion

峰後窗最後一筆是加四十二小時，非加四十八小時。主合成完整曲線則含正負一百六十八小時。

## 9. 研究限制

峰值當天的起日無法辨識是在峰值之前或之後。

## 10. 一句話結論

逐時刻的溫變與逐日事件必須分別對齊。

## 11. English figure caption

Figure S12. Taipei, 1979/80–2020/21. For each of 269 highs, the dashed vertical line marks the regional peak. Rows show the full ±7-day composite, background [−120, −72) h, post-peak [0, 48) h and inclusive local onset days −2 to +5. Open endpoints are excluded.

# Figure S13 — Observed duration of tracks

![Figure S13 — Observed duration of tracks](figures/S13.png)

## 1. 這張圖想回答什麼問題？

每組都有同樣長的追蹤機會嗎？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `results/stage8_track_duration_summary.csv`、`data/processed/mongolian_high_track_duration.csv`。

## 3. 使用什麼統計方法？

$$
L_i=t_{i,\mathrm{last}}-t_{i,\mathrm{first}},\quad n(h)=\sum_i I(t_{i,\mathrm{first}}\le t_{i,0}+h\le t_{i,\mathrm{last}})
$$

高壓 i 的最後與最早時刻相減得到小時長度。將峰值時刻加上時距 h，仍在追蹤範圍內的指示值 I 記 1，再加總。

## 4. 這張圖怎麼看？

橫軸是首末兩筆間隔。每個點代表一案，箱內直線是中位時數。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

四類平均歷時依序 100.96、131.56、69.83、106.09 小時，全部範圍 24–246 小時。

## 6. 統計意義

平均和中位數可因長尾而不同。若無斷點，記錄筆數等於時長除六再加一。

## 7. 大氣科學上的物理意義

中心在原地減弱可能較快失去辨識特徵。

## 8. Discussion

往東型平均時長比滯留型多約兩天半。若只在可見期間配對，往東型天生有更多日期可以命中。

## 9. 研究限制

停止追蹤原因未知，不能把時長叫作高壓實際壽命。

## 10. 一句話結論

東移型平均追蹤最久，滯留型最短。

## 11. English figure caption

Figure S13. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Horizontal distributions of elapsed hours from first to last recorded center. Dots are highs, boxes span quartiles and black lines mark medians. Four uncertain endpoints use the six-hour index.

# Figure S14 — Time of the final recorded center

![Figure S14 — Time of the final recorded center](figures/S14.png)

## 1. 這張圖想回答什麼問題？

到第五天還看得到高壓中心嗎？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `results/stage8_track_duration_summary.csv`、`data/processed/mongolian_high_track_duration.csv`。

## 3. 使用什麼統計方法？

$$
L_i=t_{i,\mathrm{last}}-t_{i,\mathrm{first}},\quad n(h)=\sum_i I(t_{i,\mathrm{first}}\le t_{i,0}+h\le t_{i,\mathrm{last}})
$$

高壓 i 的最後與最早時刻相減得到小時長度。將峰值時刻加上時距 h，仍在追蹤範圍內的指示值 I 記 1，再加總。

## 4. 這張圖怎麼看？

看虛線右側及線上的點。起點以峰值歸零，不能和上一張的全程時數互換。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

259/269 在 +120 小時之前已結束。達到該時距的四類各有 3、6、0、1 例。

## 6. 統計意義

共有二百五十九案未延伸到第五天，四案時間標籤有歧義。

## 7. 大氣科學上的物理意義

中心不再可辨認後，殘留冷空氣仍可能影響地面。

## 8. Discussion

跨越第五天的門檻與有沒有完整涵蓋峰前兩天是兩回事。後者更嚴格，完整網格覆蓋只剩六案。

## 9. 研究限制

曲線終止不代表冷空氣當時消失。

## 10. 一句話結論

晚期仍有測站資料，通常已無高壓中心紀錄。

## 11. English figure caption

Figure S14. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Each point is the final six-hour index relative to peak. Horizontal boxes show quartiles and median bars. The dashed reference is +120 h. Four endpoint labels disagree with their indices.

# Figure S15 — Highs sharing a window with a surge onset

![Figure S15 — Highs sharing a window with a surge onset](figures/S15.png)

## 1. 這張圖想回答什麼問題？

哪一組配到寒潮的比例最高？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `results/stage8_matching_summary.csv`、`data/processed/high_cold_surge_matching.csv`。

## 3. 使用什麼統計方法？

$$
M_i=I\{\exists s:-2\le s-H_i\le5\}
$$

H 是峰值的臺北日期，s 是寒潮開始日。A 窗內有任一起日就記 1。B 再與實際追蹤日期相交，C 限峰值當日至後五日。端點都包含。比較不同分母時要重算各自比例。

## 4. 這張圖怎麼看？

各柱的分子是命中高壓，分母是該組全部高壓。先讀分數再看柱高。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

依序為 48/115、10/27、36/83、17/44，合計 111/269（41.26%）。

## 6. 統計意義

滯留型 43.37%，往南型 41.74%，差距遠小於降溫比例差。

## 7. 大氣科學上的物理意義

滯留期間的其他擾動可能剛好使臺北出現低溫。

## 8. Discussion

如果改問冬季寒潮有多少能配到高壓，應使用 112 除以 179，不能用 111 或 114 當分子。

## 9. 研究限制

一場寒潮可以同時配給不同高壓，不能反向當寒潮來源百分比。

## 10. 一句話結論

四類高壓都有約四成在窗內遇到寒潮開始。

## 11. English figure caption

Figure S15. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Colored bars give the percentage of each group with at least one local onset on days −2 through +5. Labels give positive highs over all highs. Multiple starts count once per high.

# Figure S16 — Equal-sample comparison of matching windows

![Figure S16 — Equal-sample comparison of matching windows](figures/S16.png)

## 1. 這張圖想回答什麼問題？

改窗口是否只是改了分母？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `results/stage8_matching_sensitivity.csv`。

## 3. 使用什麼統計方法？

$$
M_i=I\{\exists s:-2\le s-H_i\le5\}
$$

H 是峰值的臺北日期，s 是寒潮開始日。A 窗內有任一起日就記 1。B 再與實際追蹤日期相交，C 限峰值當日至後五日。端點都包含。比較不同分母時要重算各自比例。

## 4. 這張圖怎麼看？

每組三柱依次為固定、限追蹤、排除峰前。四案在三種方法全數剔除。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

共同樣本下 A、B、C 各配到 110、81、74 例，南移型 114 例中各有 47、40、25 例。

## 6. 統計意義

比較這張圖時不要代入前圖的 111，固定法也少了一個命中。

## 7. 方法意義與解讀界線

峰前就冷或中心消失後才冷，都可能改變命中。

## 8. Discussion

同樣限於二百六十五案，B 法少二十九個命中，C 法少三十六個。差距是日期條件直接造成的。

## 9. 研究限制

不同窗口長短不一，不能把下降幅度當成誤配率。

## 10. 一句話結論

縮短可配對時間會降低對應場數。

## 11. English figure caption

Figure S16. Taipei, 1979/80–2020/21. Red, blue, gold and green identify Southward, Eastward, Stationary and Omission. Among 265 highs with reliable endpoints, solid, striped and dotted bars show fixed (A), track-intersection (B) and days 0–5 (C) matches. Labels give counts and percentages. Four uncertain endpoints are excluded from all three.

# Figure S17 — Examples of nonexclusive matches

![Figure S17 — Examples of nonexclusive matches](figures/S17.png)

## 1. 這張圖想回答什麼問題？

為何三個配對總數都正確？

## 2. 使用哪些研究資料？

高壓以臺北峰值日定錨，與獨立日低溫事件目錄比對。主窗 269 例，共同樣本剔除 4 個端點不明者。

資料來源為 `data/processed/high_cold_surge_pairs.csv`、`data/processed/high_cold_surge_matching.csv`、`data/processed/taipei_daily_tmin.csv`。

## 3. 使用什麼統計方法？

$$
M_i=I\{\exists s:-2\le s-H_i\le5\}
$$

H 是峰值的臺北日期，s 是寒潮開始日。A 窗內有任一起日就記 1。B 再與實際追蹤日期相交，C 限峰值當日至後五日。端點都包含。比較不同分母時要重算各自比例。

## 4. 這張圖怎麼看？

由左到右、由上到下讀。先對照淺色八日窗與下方追蹤線段，再找紫色起日，末排是兩個高壓共用一場。

## 5. 主要研究結果

122 組配對連到 111 個高壓與 114 個不同起始日。11 個高壓各遇兩場，8 個起始日各對應兩個高壓。

## 6. 統計意義

一對多從高壓端多十一對，從寒潮端多八對，皆回到一百二十二對。

## 7. 方法意義與解讀界線

先後高壓可能維持同一冷環境。

## 8. Discussion

末兩格是 1993-7 和 1993-8，共同命中的起日對兩筆高壓資料都有貢獻，對冬季寒潮總數只貢獻一次。

## 9. 研究限制

兩場三月起日合計三對，不能加回冬季獨立事件數。

## 10. 一句話結論

配對筆數不能直接當作獨立高壓數或寒潮數。

## 11. English figure caption

Figure S17. Taipei, 1979/80–2020/21. Eight examples in reading order show an in-track onset, no onset, a pre-peak onset, early track termination, a later onset, two onsets and two highs sharing one onset. Black points trace daily minima (°C). Pale shading marks eligible days, dashes the peak, purple marks surge dates and colored segments tracking.

# Figure S18 — Observed temperature around the high peak

![Figure S18 — Observed temperature around the high peak](figures/S18.png)

## 1. 這張圖想回答什麼問題？

臺北實際氣溫何時最低？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_temperature_composite.csv`、`results/stage9_composite_characteristics.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

以虛線定位高壓峰值，沿各色曲線找最低縱座標。橫軸一天內仍有四個點。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。

## 5. 主要研究結果

四類合成最低溫依序為 13.42、15.24、15.04、13.78°C，出現在 +36、+12、+36、+36 小時。

## 6. 統計意義

每個相對時刻先對所有個案平均，因此低谷不是各案最低溫平均。

## 7. 大氣科學上的物理意義

紅綠兩線在峰後仍降，符合冷空氣抵達與上游高壓發展有時差的可能。

## 8. Discussion

不同峰值時次並未等量抽樣。因此每日四個時點仍可能看到週期起伏，不應逐一解釋為高壓造成。

## 9. 研究限制

原溫仍含日夜與月份差異，不能直接當異常強度。

## 10. 一句話結論

南移型的合成實溫最低。

## 11. English figure caption

Figure S18. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Colored lines give equally weighted Taipei station temperatures in °C every six hours. The dashed vertical marks the high peak. Days run from −7 to +7. No smoothing or uncertainty shading is applied.

# Figure S19 — Mean departures from local climatology

![Figure S19 — Mean departures from local climatology](figures/S19.png)

## 1. 這張圖想回答什麼問題？

扣掉正常的夜間變冷後還有差別嗎？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_anomaly_composite.csv`、`results/stage9_composite_characteristics.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

縱軸零是當地同時刻氣候值。從正距平往下走就是降溫，不必等到跨過零。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。

## 5. 主要研究結果

南移型於 +30 小時達 −3.48°C，遺漏型於 +36 小時達 −3.07°C，峰值前已開始轉冷。

## 6. 統計意義

陰影代表平均曲線逐點不確定性，不能涵蓋百分之九十五的個案。

## 7. 大氣科學上的物理意義

原溫和距平低谷都深，正常夜間變化不足以描述兩組的共同訊號。

## 8. Discussion

六小時距平使用同月日和同地方時，不是拿大臺北冬季整體平均去減。這能同時降低季節和日夜差異。

## 9. 研究限制

氣候值取自同一研究期，未另行去除長期趨勢。

## 10. 一句話結論

扣除正常季節和日變化後仍看得到明顯冷偏差。

## 11. English figure caption

Figure S19. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Lines are mean six-hourly anomalies (°C) against a centered 15-day same-hour normal. Horizontal zero denotes normal temperature, vertical zero peak time. Shading gives pointwise 95% winter bootstrap intervals.

# Figure S20 — Timing and uncertainty of anomaly minima

![Figure S20 — Timing and uncertainty of anomaly minima](figures/S20.png)

## 1. 這張圖想回答什麼問題？

各組最低距平是否同步？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_anomaly_composite.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

四格共用刻度，點標示低谷。先比橫向位置，再讀偏冷多少。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。

## 5. 主要研究結果

低點依序 −3.48、−1.60、−1.89、−3.07°C，時距 +30、+6、+42、+36 小時。南移、東移各自低點的逐點區間為 [−3.97, −2.98]、[−2.50, −0.50]°C。

## 6. 統計意義

兩個低點各有逐點區間，但區間不是兩組差值檢定。

## 7. 大氣科學上的物理意義

東移系統與臺北冷空氣最接近的時間可能較早。

## 8. Discussion

先讀估計最低點和時間，再看附近的曲線平坦程度。一段接近最低值的平台可能使格點極小時刻對少數個案敏感。

## 9. 研究限制

六小時格點不能解析兩點之間的最低時刻。

## 10. 一句話結論

各組最冷時刻不同，不能把不同時距的區間當作組間檢定。

## 11. English figure caption

Figure S20. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Panels (a)–(d) follow group order on identical axes. Dots mark each lowest six-hourly mean anomaly (°C). Dashes mark the peak and normal temperature. Bands show pointwise 95% winter bootstrap intervals.

# Figure S21 — Variation across individual highs

![Figure S21 — Variation across individual highs](figures/S21.png)

## 1. 這張圖想回答什麼問題？

平均曲線會掩蓋什麼？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `data/processed/high_relative_temperature_anomaly.csv`、`results/stage9_composite_characteristics.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

每條橫列是一案，同色直帶代表不同個案在相似時差出現同方向距平。紅暖藍冷。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。

## 5. 主要研究結果

南移型逐例最低距平平均 −6.20°C，合成曲線最低 −3.48°C。全體相應為 −6.13、−2.60°C。

## 6. 統計意義

先最小再平均不大於先平均再最小。負值差距可來自不同步。

## 7. 大氣科學上的物理意義

冷空氣最強時刻分散，即使每案都曾偏冷，平均也可能接近正常。

## 8. Discussion

色階是度數，藍色不是已判定寒潮的標記。部分個案較早轉冷、部分稍晚，會削弱直接對齊後的平均深度。

## 9. 研究限制

每格並非獨立樣本，相鄰個案甚至可能使用同一次觀測。

## 10. 一句話結論

先取極值再平均，會保留不同步的冷峰。

## 11. English figure caption

Figure S21. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). Each row is one high, earliest first within four blocks in group order. Columns are six-hour offsets in days. Blue and red encode negative and positive departures in °C on one scale. The dashed line marks peak time.

# Figure S22 — Anomalies by matched onset status

![Figure S22 — Anomalies by matched onset status](figures/S22.png)

## 1. 這張圖想回答什麼問題？

配到起日就一定比未配到冷嗎？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_cold_surge_comparison.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

各格藍實線代表有新起日，棕虛線代表沒有。此處顏色不再標示路徑。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。

## 5. 主要研究結果

配對成功 111 例、未配對 158 例。配對的 10 個東移型在 +132 小時才達全窗最低，超出 +120 小時。

## 6. 統計意義

往東型命中組僅十案，平均容易被單次低溫牽動。

## 7. 大氣科學上的物理意義

冷環境可能在窗前便已建立，未出現新起日仍可持續低溫。

## 8. Discussion

比較兩條曲線時，要把條件選擇與可能的物理差異分開。兩組都可能有低溫，只有一組在指定日期出現新起日。

## 9. 研究限制

以低溫結果分組會放大冷暖差，不可作獨立預報驗證。

## 10. 一句話結論

事後按寒潮分組的低點可能落在配對窗以外。

## 11. English figure caption

Figure S22. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). In (a)–(d) by group, solid blue denotes a start on days −2 to +5 and dashed brown no start. Matched/unmatched counts are 48/67, 10/17, 36/47 and 17/27. Vertical dashes locate peak time, horizontal zero the normal. Bands are pointwise 95% winter bootstrap intervals for anomalies (°C).

# Figure S23 — Fastest cooling over a day

![Figure S23 — Fastest cooling over a day](figures/S23.png)

## 1. 這張圖想回答什麼問題？

降溫最快與最冷是同一刻嗎？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_temperature_change_composite.csv`、`results/stage9_composite_characteristics.csv`。

## 3. 使用什麼統計方法？

$$
\Delta_{24}T(h)=T(h)-T(h-24)
$$

h 是相對高壓峰值的小時數。每例以同地方時的前一天為基準，再按組平均。負值越小代表降溫越快，圖上時間是區間終點。

## 4. 這張圖怎麼看？

橫軸標的是終點。紅線加十二小時的點要往前追到負十二小時。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。

## 5. 主要研究結果

最大負變化依序 −3.36、−1.74、−1.61、−2.83°C，所對應的 24 小時結束於 +12、+6、+18、+24 小時。

## 6. 統計意義

此圖用後減前，負數代表降溫，與下一章正降幅的符號相反。

## 7. 大氣科學上的物理意義

最快輸送過後，若冷平流仍在，氣溫可繼續降低。

## 8. Discussion

圖最左端的日差還用到窗外前一天，不能把窗內第一點當成沒有歷史，更不能用零補上。

## 9. 研究限制

二十四小時淨差掩蓋期間的回暖，不能當瞬時變化率。

## 10. 一句話結論

南移型降溫最快的時段早於合成低點。

## 11. English figure caption

Figure S23. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Each curve averages observed temperature minus its value 24 h earlier (°C) at the same local hour. Horizontal zero means no change. The x coordinate is the ending time in days from the dashed peak line.

# Figure S24 — Southward highs by onset timing

![Figure S24 — Southward highs by onset timing](figures/S24.png)

## 1. 這張圖想回答什麼問題？

峰值前的二十三案提供什麼證據？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。本圖只取其中 115 個南移個案。

資料來源為 `results/stage9_southward_timing_comparison.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

先看上格負十二小時，再比較下格的下降時段。藍組只要第零至五天有起日即可，可能另有更早的一場。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。酒紅實線為僅峰前起始 23 例，藍虛線為峰值日至第五日有起始 25 例，綠點畫線為未配對 67 例。

## 5. 主要研究結果

−12 小時三組距平為 −0.92、+1.10、+1.71°C，最低為 −5.68、−4.92、−2.36°C，出現在 +24、+36、+30 小時。

## 6. 統計意義

分組本身使用溫度和回推日期，先冷是部分由規則選出的特徵。

## 7. 大氣科學上的物理意義

不同冷空氣抵達時間可能改變峰前訊號，需以全部一百一十五案為主要依據。

## 8. Discussion

提前組在峰值時已經偏冷 3.17°C，另兩組為偏暖 0.09 與 0.50°C。這不能推成所有南下高壓都有同樣提前量。

## 9. 研究限制

同一當地日內的先後不明，這二十三案不能當獨立提前預警樣本。

## 10. 一句話結論

較早遇到寒潮的南移型在高壓峰值前已較冷。

## 11. English figure caption

Figure S24. Taipei, 1979/80–2020/21. For 115 Southward highs, burgundy solid marks pre-peak dates only (23), blue dashed any onset on days 0–5 (25), green dash-dot no onset (67). Panels give (a) anomaly and (b) preceding 24 h change in °C. Shading shows pointwise 95% winter bootstrap intervals. Vertical zero marks peak.

# Figure S25 — Sensitivity to the climatology window

![Figure S25 — Sensitivity to the climatology window](figures/S25.png)

## 1. 這張圖想回答什麼問題？

改氣候平均長度會改變低谷嗎？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_sensitivity_summary.csv`、`results/stage9_climatology_sensitivity.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

比較同色實線和虛線。重合表示改變的是基準平滑，不是重新平滑事件。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。

## 5. 主要研究結果

四類最大絕對差僅 0.087、0.094、0.100、0.099°C，最低時距均不變。

## 6. 統計意義

最大絕對差逐點計算，不等於兩個最低點之差。

## 7. 方法意義與解讀界線

持續數天的冷訊號對這兩種季節基準相對穩定。

## 8. Discussion

若先平均帶正負號的差再取絕對值，會讓正負抵銷，和這裡的平均絕對差不同。

## 9. 研究限制

兩種基準共享原始資料，不能排除共同偏差。

## 10. 一句話結論

本次比較的氣候平均窗對冷峰時間影響很小。

## 11. English figure caption

Figure S25. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Within panels (a)–(d) in group order, solid and dashed curves subtract 15- and 31-day centered normals at the same hour. Axes show relative days and anomaly in °C. Zero guides mark peak and climatology.

# Figure S26 — Track coverage at each offset

![Figure S26 — Track coverage at each offset](figures/S26.png)

## 1. 這張圖想回答什麼問題？

兩端資料變少會影響合成嗎？

## 2. 使用哪些研究資料？

以 269 個高壓為中心，取前後各 168 小時，每 6 小時一筆。15,333 個對齊位置來自 12,285 個相異時刻。

資料來源為 `results/stage9_tracking_availability.csv`、`results/stage8_track_duration_summary.csv`。

## 3. 使用什麼統計方法？

$$
L_i=t_{i,\mathrm{last}}-t_{i,\mathrm{first}},\quad n(h)=\sum_i I(t_{i,\mathrm{first}}\le t_{i,0}+h\le t_{i,\mathrm{last}})
$$

高壓 i 的最後與最早時刻相減得到小時長度。將峰值時刻加上時距 h，仍在追蹤範圍內的指示值 I 記 1，再加總。

## 4. 這張圖怎麼看？

縱軸是路徑可見率而非溫度有效率。比較第五天藍線和其他線。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。

## 5. 主要研究結果

+120 小時仍有 10/269 條路徑。測站每個時距都有 269 例，共 15,333 筆。

## 6. 統計意義

固定樣本可避免不同時刻只剩特定長壽命系統。

## 7. 方法意義與解讀界線

後期回暖可包含其他天氣，不能直接當成同一高壓的衰退。

## 8. Discussion

以共同樣本計算比率，讓讀者區分追蹤資料截斷與臺北氣溫缺測。第五天後的氣溫仍是真實觀測。

## 9. 研究限制

四案採時間索引估計端點，追蹤停止機制未知。

## 10. 一句話結論

測站合成完整，不代表全程追蹤到同一高壓。

## 11. English figure caption

Figure S26. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Lines show the percentage of each group with a center record at each six-hour offset from the vertical peak line. The index includes four uncertain endpoints. Station temperature coverage is 100% throughout.

# Figure S27 — Event-level cooling distributions

![Figure S27 — Event-level cooling distributions](figures/S27.png)

## 1. 這張圖想回答什麼問題？

知道路徑能否斷言單次降溫？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `data/processed/high_cooling_metrics.csv`、`results/stage10_cooling_summary.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

每一個點都是兩窗之差，菱形才是平均。零線以下表示峰後比背景暖。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

平均±標準差依序 3.09±3.25、0.52±3.54、0.66±3.08、2.62±3.17°C。

## 6. 統計意義

標準差描述個案分散，標準誤才描述平均的不確定性。

## 7. 大氣科學上的物理意義

即使路徑相近，初始氣團及水氣條件仍可能不同。

## 8. Discussion

此圖不是只挑降溫個案。零以下的個案也進入平均與標準差，故能回答一般高壓伴隨的平均變化。

## 9. 研究限制

點的水平散開只為閱讀，沒有額外物理維度。

## 10. 一句話結論

組平均有差異，個別事件的降幅仍廣泛重疊。

## 11. English figure caption

Figure S27. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Dots give Method A anomaly drops (°C) by group. Boxes show quartiles, bars medians, diamonds means and whiskers the last values within 1.5 interquartile ranges. Zero separates cooling from warming.

# Figure S28 — Uncertainty in mean cooling

![Figure S28 — Uncertainty in mean cooling](figures/S28.png)

## 1. 這張圖想回答什麼問題？

把同冬高壓一起抽會改變判斷嗎？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_bootstrap_ci.csv`、`results/stage10_one_sample_ttest.csv`。

## 3. 使用什麼統計方法？

$$
\Delta=\bar X_1-\bar X_2,\quad SE=\sqrt{s_1^2/n_1+s_2^2/n_2},\quad t=\Delta/SE
$$

X 為圖中個案指標。樣本變異數 s² 各除以該組例數 n，加總開根號後將平均差標準化。Welch 法不要求等變異。單組與零比較時只取第一組的項。方向依序為南移減對照、後期減前期，或有配對減未配對。按冬重抽區間另由重抽分布取分位數。

## 4. 這張圖怎麼看？

空心為傳統 t，實心為整冬重抽。兩個點估計相同，差在誤差棒。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

按冬重抽區間為 [2.49, 3.70]、[−0.79, 1.75]、[−0.06, 1.37]、[1.69, 3.64]°C。滯留型單尾 Holm 校正 p＝0.0538。

## 6. 統計意義

滯留型的單尾校正值仍高於零點零五，不能挑另一個未校正結果替代。

## 7. 大氣科學上的物理意義

往南和原省略兩組均有正平均降幅，可能共享南向輸送特徵。

## 8. Discussion

單尾檢定問平均是否大於零，雙尾區間評估可能的平均值範圍。兩者再加上多重校正，不能一一互換。

## 9. 研究限制

冬季重抽保留同冬相依，但不會修正跨冬持續性。

## 10. 一句話結論

南移與遺漏型的平均降幅有較穩定的正向證據。

## 11. English figure caption

Figure S28. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Open and filled points share the Method A mean anomaly drop (°C). Whiskers compare individual 95% Student t and winter bootstrap intervals, respectively. Horizontal zero denotes no change.

# Figure S29 — Mean differences from Southward highs

![Figure S29 — Mean differences from Southward highs](figures/S29.png)

## 1. 這張圖想回答什麼問題？

往南型和哪兩組有差？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_welch_ttest.csv`。

## 3. 使用什麼統計方法？

$$
\Delta=\bar X_1-\bar X_2,\quad SE=\sqrt{s_1^2/n_1+s_2^2/n_2},\quad t=\Delta/SE
$$

X 為圖中個案指標。樣本變異數 s² 各除以該組例數 n，加總開根號後將平均差標準化。Welch 法不要求等變異。單組與零比較時只取第一組的項。方向依序為南移減對照、後期減前期，或有配對減未配對。按冬重抽區間另由重抽分布取分位數。

## 4. 這張圖怎麼看？

以零為無差異，右側表示往南型較強。先讀差值方向，再看區間與校正後機率。

## 5. 主要研究結果

南移減另三組的差為 2.57 [1.06, 4.08]、2.43 [1.53, 3.32]、0.47 [−0.66, 1.59]°C。Hedges’ g＝0.77、0.76、0.14。

## 6. 統計意義

第三組 p = 0.4123 代表樣本不足以排除零差，並沒有證明相同。

## 7. 大氣科學上的物理意義

僅用終點經度切分可能無法區別臺北附近低層風場。

## 8. Discussion

以未四捨五入值計算差值，例如往南減滯留為 2.4281°C，整冬重抽差值區間約 1.48 至 3.41°C。

## 9. 研究限制

圖示個別區間沒有做同時涵蓋校正，顯著性以三項 Holm 為準。

## 10. 一句話結論

南移型平均降幅大於東移和滯留型，與遺漏型的差仍不明確。

## 11. English figure caption

Figure S29. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Points show Southward minus Eastward, Stationary or Omission mean anomaly drops (°C). Lines are individual 95% Welch intervals. The dashed reference marks equality. Labels report two-sided Holm p across three comparisons.

# Figure S30 — Two outcomes for the same highs

![Figure S30 — Two outcomes for the same highs](figures/S30.png)

## 1. 這張圖想回答什麼問題？

有寒潮就必然有正降幅嗎？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_cooling_occurrence.csv`、`results/stage10_cooling_cold_surge_table.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

實柱與斜線柱共用分母，兩柱不是互斥類別，不能加總。

## 5. 主要研究結果

269 例中 200 例降溫、111 例配到寒潮、93 例兩者皆有，107 例只降溫，18 例只配到寒潮。

## 6. 統計意義

交集九十三案，兩邊各自另有個案，不能將機率相減當成僅降溫比例。

## 7. 大氣科學上的物理意義

已經很冷的背景可能使新事件符合低溫條件卻沒有更低的峰後均溫。

## 8. Discussion

前者 46.5%，後者約 26.1%。這和各組是否常降溫是另一個條件機率，不可直接改寫為因果效果。

## 9. 研究限制

起日窗比平均窗寬，不能直接按時間因果排序。

## 10. 一句話結論

降溫與配到寒潮只部分重疊。

## 11. English figure caption

Figure S30. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). Solid bars count positive raw mean drops. Hatched bars count highs with a new surge onset on local days −2 through +5. Heights show percentages within group and labels give numerators and denominators.

# Figure S31 — Cooling under three definitions

![Figure S31 — Cooling under three definitions](figures/S31.png)

## 1. 這張圖想回答什麼問題？

為何取最低點後降幅變大？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_sensitivity.csv`、`results/stage10_bootstrap_ci.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

三欄依次為固定平均、搜尋最低、固定兩點。每欄比較相同顏色。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

A、B、C 下南移型平均 3.09、6.08、3.35°C，遺漏型 2.62、6.06、2.20°C。

## 6. 統計意義

最小值是從二十九點挑出的次序統計量，即使波動純屬隨機也會偏低。

## 7. 大氣科學上的物理意義

快速冷鋒和緩慢持續變冷在兩點法的表現可能不同。

## 8. Discussion

往南型 B 比 A 大近三度。B 放大快速且短暫的低谷，A 要求冷訊號在兩天平均仍看得見。

## 9. 研究限制

不能依哪個數字最大才決定主方法。

## 10. 一句話結論

取最低點可見較大幅度，不能等同時段平均降溫。

## 11. English figure caption

Figure S31. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Points show mean anomaly drops (°C) with individual 95% winter bootstrap intervals. Panels compare (a) two fixed means, (b) background minus the minimum from −48 to +120 h, and (c) −12 h minus +12 h. The dashed baseline denotes zero.

# Figure S32 — Distribution and quantile diagnostics

![Figure S32 — Distribution and quantile diagnostics](figures/S32.png)

## 1. 這張圖想回答什麼問題？

分布形狀會不會讓平均推論失真？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_distribution_diagnostics.csv`、`data/processed/high_cooling_metrics.csv`。

## 3. 使用什麼統計方法？

$$
IQR=Q_3-Q_1,\quad [Q_1-1.5IQR,\ Q_3+1.5IQR]
$$

以上下四分位差設定參考界線。另把排序後的樣本分位對照常態理論分位，觀察哪一端偏離直線。

## 4. 這張圖怎麼看？

上排看左右尾和零線，下排看理論分位與觀測值是否偏離直線。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

偏態依序 −0.098、0.237、0.144、−0.094，超出 1.5 倍四分位距界線的筆數為 2、1、0、0。

## 6. 統計意義

小偏態不能證明常態，樣本少時尾端本來就不穩。

## 7. 方法意義與解讀界線

極端降溫可能正是有意義的冷空氣過程，應先看資料品質。

## 8. Discussion

二〇〇四冬第七案是全樣本最大值，保留它和將極端值當成必須刪除的錯誤資料會得到不同的推論母群。

## 9. 研究限制

箱形圖界外只是一種提示，正式樣本未刪除。

## 10. 一句話結論

尾端個案值得檢視，沒有僅憑箱形圖刪除的理由。

## 11. English figure caption

Figure S32. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Columns follow group order. Upper panels count highs per 2°C bin of Method A anomaly drop, with dashed zero lines. Lower panels plot ordered drops against standard normal quantiles and fitted reference lines.

# Figure S33 — Sensitivity to the background period

![Figure S33 — Sensitivity to the background period](figures/S33.png)

## 1. 這張圖想回答什麼問題？

背景期靠近峰值會怎樣？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_sensitivity.csv`、`results/stage10_sensitivity_tests.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

實心是主方法，空心向峰值靠近兩天。兩者右端點都不納入。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

改用較晚背景後依序為 3.66、1.36、1.48、3.22°C，原為 3.09、0.52、0.66、2.62°C。

## 6. 統計意義

四組均上移，代表絕對大小依賴基準，排序在此比較仍維持。

## 7. 大氣科學上的物理意義

高壓前方暖區若恰落在替代背景，前後反差會放大。

## 8. Discussion

由於同一個案的峰後均值完全共用，兩種降幅相減後峰後項正好抵銷，反映的就是兩段背景之差。

## 9. 研究限制

無法單用兩支誤差棒重疊判斷同案差值顯著性。

## 10. 一句話結論

背景窗影響降幅大小，南移與遺漏兩組仍較大。

## 11. English figure caption

Figure S33. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Filled points use [−120, −72) h and open points [−72, −24) h, each minus [0, 48) h. Bars give 95% winter bootstrap intervals for mean anomaly drops (°C).

# Figure S34 — Raw and anomaly-based drops

![Figure S34 — Raw and anomaly-based drops](figures/S34.png)

## 1. 這張圖想回答什麼問題？

兩種氣溫指標能否直接替換？

## 2. 使用哪些研究資料？

每個高壓以同一測站的背景與峰後成對觀測計算一個降幅。四組各 115、27、83、44 例，含升溫與零變化。

資料來源為 `results/stage10_sensitivity.csv`、`results/stage10_cooling_occurrence.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

左側比均值，右側比過零比例。斜線柱已扣除同時刻氣候值。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

南移實溫與距平平均降幅為 3.21、3.09°C，降溫比例 87.8%、85.2%，遺漏型比例 84.1%、77.3%。

## 6. 統計意義

小幅平移就可能改變接近零的分類，比例差不代表平均強度差。

## 7. 大氣科學上的物理意義

季節背景可能在短短幾天內改變，影響實際體感。

## 8. Discussion

兩者總數差八案只表示淨差，若有正轉負也有負轉正，不能推成只有八案換類。

## 9. 研究限制

下一章須固定使用原溫判斷有無降溫，避免混用分母與指標。

## 10. 一句話結論

距平校正可改變接近零的降溫分類。

## 11. English figure caption

Figure S34. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Solid bars use measured temperatures and striped bars local-hour anomalies. Panels show (a) mean Method A drop in °C and (b) percent above zero. Colors identify tracks.

# Figure S35 — Cooling and onset probabilities

![Figure S35 — Cooling and onset probabilities](figures/S35.png)

## 1. 這張圖想回答什麼問題？

路徑對哪一種結果的區分較清楚？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_probability_summary.csv`。

## 3. 使用什麼統計方法？

$$
\hat p_j=x_j/n_j,\quad RD=\hat p_1-\hat p_2,\quad RR=\hat p_1/\hat p_2
$$

分子 x 是組 j 內符合條件的高壓數，分母 n 是該組全部高壓。差乘 100 得百分點，比值則看幾倍。無差異對應 RD 為零或 RR 為一。Wilson 區間按二項抽樣，冬季重抽則容許同冬相依。

## 4. 這張圖怎麼看？

圓點是原溫下降，空方是起日命中。同色兩點採同一批高壓，線段為整冬重抽區間。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

降溫率依序 87.83%、55.56%、56.63%、84.09%，寒潮起始配對率 41.74%、37.04%、43.37%、38.64%。

## 6. 統計意義

降溫最高最低相差三十二個百分點以上，寒潮約六個百分點。

## 7. 大氣科學上的物理意義

跨過絕對低溫門檻需要適當的起始溫度與冷空氣維持。

## 8. Discussion

往南型有五十五案只降溫、兩案只配到起日、十二案兩者都沒有，連同交集剛好回到一百一十五。

## 9. 研究限制

兩個比例相關，不能把同組的兩支區間當成獨立樣本。

## 10. 一句話結論

降溫比例的組間差距明顯大於寒潮配對率的差距。

## 11. English figure caption

Figure S35. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Filled circles indicate positive observed drops and open squares at least one onset on days −2 to +5. Vertical bars are individual 95% winter bootstrap intervals using the same resamples for both outcomes. Labels show percentages and counts.

# Figure S36 — Observed counts and residuals

![Figure S36 — Observed counts and residuals](figures/S36.png)

## 1. 這張圖想回答什麼問題？

哪些格子偏離獨立假設最明顯？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_cell_residuals.csv`、`results/stage11_expected_frequencies.csv`。

## 3. 使用什麼統計方法？

$$
E_{ij}=\frac{n_{i+}n_{+j}}{N},\quad \chi^2=\sum_{ij}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\quad V=\sqrt{\chi^2/N}
$$

先將路徑列合計乘結果欄合計，再除以高壓數 N，得到獨立假設下的期望 E。觀測 O 相對期望的偏差逐格平方加權相加。四列兩欄有三個自由度，V 反映強度，方向要看原比例。

## 4. 這張圖怎麼看？

斜線前是觀測次數，後是期望次數，並非成功率。紅超額、藍不足。

## 5. 主要研究結果

南移降溫觀測與期望為 101、85.50，殘差 +4.37，滯留為 47、61.71，殘差 −4.45。寒潮殘差絕對值皆低於 0.48。

## 6. 統計意義

總數固定使同列兩格相依，不能把紅藍視為兩次獨立證據。

## 7. 大氣科學上的物理意義

往南型降溫比全體基準常見，滯留型則少見。

## 8. Discussion

若用原始差值直接上色，大樣本組常會佔優勢。此圖把列欄比例對變異的影響一併納入。

## 9. 研究限制

顏色是調整標準化殘差，並非各格經多重校正的顯著性。

## 10. 一句話結論

整體降溫關聯主要反映南移偏多、滯留偏少。

## 11. English figure caption

Figure S36. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Rows are track groups and columns occurrence and absence. Cells show observed / expected highs for (a) cooling and (b) onset. Red indicates excess and blue deficit on a shared adjusted standardized residual scale.

# Figure S37 — Absolute probability contrasts

![Figure S37 — Absolute probability contrasts](figures/S37.png)

## 1. 這張圖想回答什麼問題？

機率差多大才有意義？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_pairwise_proportions.csv`。

## 3. 使用什麼統計方法？

$$
\hat p_j=x_j/n_j,\quad RD=\hat p_1-\hat p_2,\quad RR=\hat p_1/\hat p_2
$$

分子 x 是組 j 內符合條件的高壓數，分母 n 是該組全部高壓。差乘 100 得百分點，比值則看幾倍。無差異對應 RD 為零或 RR 為一。Wilson 區間按二項抽樣，冬季重抽則容許同冬相依。

## 4. 這張圖怎麼看？

橫軸單位是百分點，左格有兩支區間完全在零右側。右格方點都靠近零。

## 5. 主要研究結果

降溫率差 +32.27、+31.20、+3.74 個百分點，前兩項校正 p＜0.001。寒潮率差 +4.70、−1.63、+3.10 個百分點，校正 p 均為 1。

## 6. 統計意義

校正值達一是多重比較程序的上限，不能讀成虛無假設百分之百正確。

## 7. 大氣科學上的物理意義

一般降溫有一致的方向差異，低溫事件還受起始氣團制約。

## 8. Discussion

第一組比較的最小期望數約 4.94，和四乘二總表的最小期望數不同。小格另用精確檢定檢查。

## 9. 研究限制

東移樣本小，區間寬，檢定力有限。

## 10. 一句話結論

南移型比東移和滯留型常降溫，寒潮配對未呈現相同證據。

## 11. English figure caption

Figure S37. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). Southward minus each comparison group in percentage points for (a) cooling, filled circles, and (b) onset, open squares. Lines show individual 95% Newcombe–Wilson intervals. Pooled two-sided z tests use Holm correction within each panel. Zero is equality.

# Figure S38 — Strength of association with track group

![Figure S38 — Strength of association with track group](figures/S38.png)

## 1. 這張圖想回答什麼問題？

兩個關聯強度可如何比較？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_cramers_v.csv`、`results/stage11_chi_square.csv`。

## 3. 使用什麼統計方法？

$$
E_{ij}=\frac{n_{i+}n_{+j}}{N},\quad \chi^2=\sum_{ij}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\quad V=\sqrt{\chi^2/N}
$$

先將路徑列合計乘結果欄合計，再除以高壓數 N，得到獨立假設下的期望 E。觀測 O 相對期望的偏差逐格平方加權相加。四列兩欄有三個自由度，V 反映強度，方向要看原比例。

## 4. 這張圖怎麼看？

柱長是無單位的 V，圖內註明原始 p，正式決策另看校正值。

## 5. 主要研究結果

兩項 V 為 0.3439、0.0426。探索性差值 0.3013，按冬重抽百分位區間 [0.0966, 0.3932]。

## 6. 統計意義

差值保留同冬配對重抽，不能由一顯著一不顯著就宣告差異顯著。

## 7. 方法意義與解讀界線

路徑較能描述降溫方向，仍不足以決定極端低溫事件。

## 8. Discussion

原始冷卻卡方的機率約為百萬分之零點五七，校正後約百萬分之一點一五，數量級不改變結論。

## 9. 研究限制

非負效果量近零時抽樣分布不對稱，差值定位在探索層次。

## 10. 一句話結論

路徑與一般降溫的關聯較強。

## 11. English figure caption

Figure S38. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). Solid and striped horizontal bars show Cramér’s V for cooling and onset. Annotations are Pearson chi-square statistics with 3 df and raw p for each separate test. Both tables contain 269 highs.

# Figure S39 — Window-specific onset probabilities

![Figure S39 — Window-specific onset probabilities](figures/S39.png)

## 1. 這張圖想回答什麼問題？

更換配對方法會翻轉主結論嗎？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_matching_sensitivity.csv`、`results/stage11_window_tests.csv`。

## 3. 使用什麼統計方法？

$$
M_i=I\{\exists s:-2\le s-H_i\le5\}
$$

H 是峰值的臺北日期，s 是寒潮開始日。A 窗內有任一起日就記 1。B 再與實際追蹤日期相交，C 限峰值當日至後五日。端點都包含。比較不同分母時要重算各自比例。

## 4. 這張圖怎麼看？

圓方三角依序為 A、B、C，分母標在點旁。只有 B 缺少四案。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

三窗卡方值 0.4875、4.4160、3.8467，自由度皆 3，原始 p＝0.9216、0.2199、0.2785。

## 6. 統計意義

三個檢定都未達顯著，不能據較小的機率值改選主窗口。

## 7. 大氣科學上的物理意義

移除峰前起日會忽略提早到達的冷空氣。

## 8. Discussion

例如往南型從四十八次降到二十五次，這二十三個差額正好對應只有峰前起日的高壓。

## 9. 研究限制

同一批高壓的多種設定不能當成三次獨立重現。

## 10. 一句話結論

三窗均未檢出明確的路徑與寒潮關聯。

## 11. English figure caption

Figure S39. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Circles mark fixed A (269), squares track-limited B (265) and triangles C (269, days 0–5). Points show within-group percentages, counts and individual Wilson 95% intervals. Four uncertain tracks drop only from B.

# Figure S40 — Relative occurrence ratios

![Figure S40 — Relative occurrence ratios](figures/S40.png)

## 1. 這張圖想回答什麼問題？

改用倍數表達是否改變排序？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_relative_risk.csv`、`results/stage11_pairwise_proportions.csv`。

## 3. 使用什麼統計方法？

$$
\hat p_j=x_j/n_j,\quad RD=\hat p_1-\hat p_2,\quad RR=\hat p_1/\hat p_2
$$

分子 x 是組 j 內符合條件的高壓數，分母 n 是該組全部高壓。差乘 100 得百分點，比值則看幾倍。無差異對應 RD 為零或 RR 為一。Wilson 區間按二項抽樣，冬季重抽則容許同冬相依。

## 4. 這張圖怎麼看？

等比例基準是一，橫軸對數刻度，相同距離代表相同倍數。

## 5. 主要研究結果

降溫機率比 1.58、1.55、1.04，寒潮機率比 1.13、0.96、1.08。第一個降溫比區間 [1.12, 2.23]。

## 6. 統計意義

一點五八倍是相對增加約五成八，並非增加五十八個百分點。

## 7. 大氣科學上的物理意義

兩種尺度都支持往南型較常伴隨氣溫下降。

## 8. Discussion

相同兩組也可用百分點比較，適合傳達每百次高壓的額外降溫次數。比值適合看相對變化。

## 9. 研究限制

基準比例越小，倍數對少數事件越敏感。

## 10. 一句話結論

南移降溫率約為東移的 1.58 倍。

## 11. English figure caption

Figure S40. Taipei, 1979/80–2020/21. Group order is Southward (115), Eastward (27), Stationary (83) and Omission (44). Log-scale Southward-to-comparison ratios for (a) cooling and (b) onset. Circles and squares show estimates, horizontal lines individual 95% log-scale intervals and vertical dashes unity.

# Figure S41 — Three interval estimators

![Figure S41 — Three interval estimators](figures/S41.png)

## 1. 這張圖想回答什麼問題？

誤差棒差異來自何處？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_probability_summary.csv`。

## 3. 使用什麼統計方法？

$$
\hat p_j=x_j/n_j,\quad RD=\hat p_1-\hat p_2,\quad RR=\hat p_1/\hat p_2
$$

分子 x 是組 j 內符合條件的高壓數，分母 n 是該組全部高壓。差乘 100 得百分點，比值則看幾倍。無差異對應 RD 為零或 RR 為一。Wilson 區間按二項抽樣，冬季重抽則容許同冬相依。

## 4. 這張圖怎麼看？

同組三種記號的中心是一樣的。先讀區間寬度，再看距離零和一多遠。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。圓、方、三角依次代表常態近似、Wilson 與按冬重抽。

## 5. 主要研究結果

東移降溫率 55.56%，Wilson 區間 [37.31, 72.41]%，按冬重抽為 [34.62, 76.92]%。南移按冬重抽為 [80.80, 94.06]%。

## 6. 統計意義

常態近似依賴大樣本，Wilson 反轉分數檢定，整冬法改變重抽單位。

## 7. 方法意義與解讀界線

方法診斷的重點是同冬共享環境可能影響精度。

## 8. Discussion

一般區間採常態近似，Wilson 不需要讓範圍超過百分之百。區塊抽樣則另外改變獨立單位。

## 9. 研究限制

冬季數只有四十二，稀少路徑在部分重抽中的權重不穩。

## 10. 一句話結論

東移樣本較少，估計範圍較寬。

## 11. English figure caption

Figure S41. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Panels compare (a) cooling and (b) onset proportions by group. Circles, squares and triangles mark normal, Wilson and winter bootstrap estimates with individual 95% limits. Horizontal offsets separate identical estimates.

# Figure S42 — Group contributions to the independence statistic

![Figure S42 — Group contributions to the independence statistic](figures/S42.png)

## 1. 這張圖想回答什麼問題？

占比高是否代表作用最大？

## 2. 使用哪些研究資料？

每個高壓各記一次是否實溫降溫、是否遇到新寒潮。四組分母 115、27、83、44，事件重複配對不增加分母。

資料來源為 `results/stage11_cell_residuals.csv`。

## 3. 使用什麼統計方法？

$$
E_{ij}=\frac{n_{i+}n_{+j}}{N},\quad \chi^2=\sum_{ij}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\quad V=\sqrt{\chi^2/N}
$$

先將路徑列合計乘結果欄合計，再除以高壓數 N，得到獨立假設下的期望 E。觀測 O 相對期望的偏差逐格平方加權相加。四列兩欄有三個自由度，V 反映強度，方向要看原比例。

## 4. 這張圖怎麼看？

左右各自以整張表的卡方值當分母。記得回去看殘差顏色判斷正負。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

滯留及南移分占 31.8120 的 43.0%、34.4%。東移占寒潮統計量的 40.8%，但總量只有 0.4875。

## 6. 統計意義

往東型約四成的基數不到零點五，絕對貢獻仍低。

## 7. 方法意義與解讀界線

這是統計差異的分配，不是冷空氣輸送量分配。

## 8. Discussion

滯留型未降溫實際三十六案，預期只有二十一點二九案。殘差相反不代表卡方貢獻一樣大。

## 9. 研究限制

比例無法跨兩張分母懸殊的圖直接比較。

## 10. 一句話結論

貢獻占比要配合卡方總量判讀。

## 11. English figure caption

Figure S42. Taipei, 1979/80–2020/21. Southward (red, 115), Eastward (blue, 27), Stationary (gold, 83) and Omission (green, 44). Each bar combines event and non-event Pearson contributions for a group as a percentage of (a) the cooling statistic or (b) the onset statistic. Each panel sums to 100% before rounding.

# Figure S43 — Winter counts by track group

![Figure S43 — Winter counts by track group](figures/S43.png)

## 1. 這張圖想回答什麼問題？

往南型增加是否就是全部高壓都增加？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `data/processed/annual_winter_statistics.csv`、`results/stage12_welch_ttest.csv`。

## 3. 使用什麼統計方法？

$$
\bar N_j=\frac{\sum_{w\in j}N_w}{n_j},\quad \Delta=\bar N_2-\bar N_1
$$

先計算冬季 w 的指標 N，再除以該期冬數 n（23 或 19）。相對改變另以差值除以前期平均。若指標為氣溫則解讀攝氏度差。

## 4. 這張圖怎麼看？

四格縱軸不同，先讀虛線左右平均，再比較逐年起伏。紅、藍、黃橙、綠分別代表南移、東移、滯留與遺漏型。

## 5. 主要研究結果

四類每冬平均依序 2.09→3.53、0.78→0.47、2.61→1.21、1.00→1.11，全體 6.48→6.32。

## 6. 統計意義

總量略降與往南型上升可同時成立。組成比例和每冬頻率須分開。

## 7. 大氣科學上的物理意義

冬季環流可能改變有利路徑的相對機會。

## 8. Discussion

前期滯留型六十案，後期只剩二十三案。若把兩期總數直接相比，會混入冬季數不同的影響。

## 9. 研究限制

分界沿用原研究，無法由此確定環流轉折的原因。

## 10. 一句話結論

南移增加同時伴隨滯留減少，高壓總數變動小。

## 11. English figure caption

Figure S43. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Panels (a)–(d) trace Southward, Eastward, Stationary and Omission counts by December year in red, blue, gold and green. Dots show yearly totals, dotted segments period means and vertical dashes the 2002 split. Scales vary.

# Figure S44 — High counts and independent onsets

![Figure S44 — High counts and independent onsets](figures/S44.png)

## 1. 這張圖想回答什麼問題？

為什麼第三列和前兩列方向不一樣？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `data/processed/annual_winter_statistics.csv`、`results/stage12_table_A.csv`。

## 3. 使用什麼統計方法？

$$
\bar N_j=\frac{\sum_{w\in j}N_w}{n_j},\quad \Delta=\bar N_2-\bar N_1
$$

先計算冬季 w 的指標 N，再除以該期冬數 n（23 或 19）。相對改變另以差值除以前期平均。若指標為氣溫則解讀攝氏度差。

## 4. 這張圖怎麼看？

紅線與綠線使用高壓，紫線使用臺北獨立起日。先確認分母再對齊年份。

## 5. 主要研究結果

南移且降溫從 43/23 增至 58/19 次／冬，獨立寒潮從 116/23 降至 63/19 場／冬，兩者全期共 101、179 例。

## 6. 統計意義

第二列是第一列子集，有數學上的共同變動。第三列含未配對寒潮。

## 7. 大氣科學上的物理意義

同一波寒冷期間可能接續多個高壓，降溫機會多於新事件。

## 8. Discussion

第一格與第二格的差代表沒有降溫的往南型，第三格不能與前兩者相減解讀成沒有高壓的寒潮。

## 9. 研究限制

三列皆有冬間波動，不能只比起終兩年。

## 10. 一句話結論

南移降溫增多與寒潮減少可以同時成立。

## 11. English figure caption

Figure S44. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Connected annual counts show (a) Southward highs in red, (b) those with observed cooling in teal and (c) independent Taipei DJF starts in purple. Dotted segments mark period means and vertical dashes separate periods.

# Figure S45 — Four changes in mean winter frequency

![Figure S45 — Four changes in mean winter frequency](figures/S45.png)

## 1. 這張圖想回答什麼問題？

四項變化哪些超過抽樣不確定性？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_interdecadal_summary.csv`、`results/stage12_welch_ttest.csv`。

## 3. 使用什麼統計方法？

$$
\bar N_j=\frac{\sum_{w\in j}N_w}{n_j},\quad \Delta=\bar N_2-\bar N_1
$$

先計算冬季 w 的指標 N，再除以該期冬數 n（23 或 19）。相對改變另以差值除以前期平均。若指標為氣溫則解讀攝氏度差。

## 4. 這張圖怎麼看？

左側藍圓橘三角各有自己的平均區間，右側才是兩期差值的區間。藍色為前期，橘色為後期。

## 5. 主要研究結果

南移、南移且降溫、全類降溫、獨立寒潮場數分別改變 +68.97%、+63.28%、+16.31%、−34.26%，校正 p 依序 0.0188、0.0307、0.2199、0.0252。

## 6. 統計意義

四項一起校正，第三項不能拒絕平均相同。相對百分比由未四捨五入的平均計算。

## 7. 大氣科學上的物理意義

路徑組成改變能抵銷部分往南型增幅，尚無法單獨解釋寒潮減少。

## 8. Discussion

前期和後期的抽樣精度不同。期間差檢定用兩期各自的變異數，並保留非整數自由度。

## 9. 研究限制

未涵蓋跨冬相依的影響，須對照時間穩健標準誤。

## 10. 一句話結論

校正後有三項達顯著，所有路徑合計的降溫次數例外。

## 11. English figure caption

Figure S45. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Blue circles and orange triangles show early and late means with individual 95% t intervals in events per winter. Rows give Southward, Southward cooling, all cooling highs and independent onsets. Right columns report late minus early Welch intervals and Holm p.

# Figure S46 — Winter-to-winter linear relationship

![Figure S46 — Winter-to-winter linear relationship](figures/S46.png)

## 1. 這張圖想回答什麼問題？

往南型多的冬季，寒潮就比較少嗎？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_pearson_correlation.csv`、`results/stage12_linear_regression.csv`、`data/processed/annual_winter_statistics.csv`。

## 3. 使用什麼統計方法？

$$
r=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}},\quad b=r\,s_y/s_x
$$

每冬有一對 x、y。各減去平均後計算交乘和，再以兩組離差長度標準化。斜率 b 是相關乘標準差比。去趨勢時先各自對年份迴歸，再對兩列殘差算相關。

## 4. 這張圖怎麼看？

每個點是一冬，左右小偏移只為拆開重疊，迴歸使用原始整數。藍色為前期，橘色為後期。

## 5. 主要研究結果

r＝−0.1796 [−0.4585, 0.1315]，p＝0.2552。擬合寒潮數＝4.9114−0.2372×南移數，R²＝0.0322。

## 6. 統計意義

陰影是平均反應區間，不是下一冬預測區間。解釋變異約百分之三。

## 7. 大氣科學上的物理意義

冷空氣能否持續和抵達時的熱力狀態可能逐冬不同。

## 8. Discussion

斜率解讀為往南型多一案時平均擬合場數的差，並非實際刪增一個系統就會少掉固定場數。

## 9. 研究限制

四十二冬的樣本無法排除較弱或非線性的關係。

## 10. 一句話結論

逐冬南移次數的線性模型只解釋約 3.2% 的寒潮場數變異。

## 11. English figure caption

Figure S46. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Southward counts on x and independent DJF starts on y. Blue circles and orange triangles distinguish periods. The OLS line and 95% pointwise band estimate mean response. Horizontal offsets reveal ties only. The inset gives the pooled fit.

# Figure S47 — Winter temperature and cold exposure

![Figure S47 — Winter temperature and cold exposure](figures/S47.png)

## 1. 這張圖想回答什麼問題？

冬季平均變暖是否代表最冷一天同步暖化？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_welch_ttest.csv`、`data/processed/annual_winter_statistics.csv`。

## 3. 使用什麼統計方法？

$$
\bar N_j=\frac{\sum_{w\in j}N_w}{n_j},\quad \Delta=\bar N_2-\bar N_1
$$

先計算冬季 w 的指標 N，再除以該期冬數 n（23 或 19）。相對改變另以差值除以前期平均。若指標為氣溫則解讀攝氏度差。

## 4. 這張圖怎麼看？

第一格把每日最低溫平均，第二格只取一日極小值，第三格累計嚴格低於門檻的日期。

## 5. 主要研究結果

冬均日低溫 14.36→15.01°C，極低溫 7.82→7.89°C，低溫日 14.83→10.16 日，校正 p＝0.0506、0.8763、0.0578。

## 6. 統計意義

校正後 0.0506 仍大於 0.05，不能先四捨五入再做決策。

## 7. 大氣科學上的物理意義

冷夜次數、持續性和最極端強度並不等價。

## 8. Discussion

季內極端日以每日門檻判斷，即使前一個月已經起始，也會把落在當季的低溫日算入。

## 9. 研究限制

極小值容易被單日主導，暫遷也可能影響跨期水準。

## 10. 一句話結論

三者經校正均未達 0.05，需保留估計的不確定性。

## 11. English figure caption

Figure S47. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Panels give (a) average daily minimum in green and (b) lowest daily minimum in blue, both °C, and (c) days below 11.5°C in purple. Connected winter values, dotted period means and the vertical split use the same calendar.

# Figure S48 — Conditional probabilities in each period

![Figure S48 — Conditional probabilities in each period](figures/S48.png)

## 1. 這張圖想回答什麼問題？

分母變大能否讓比例下降？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。四類前後期例數分別為 48／67、18／9、60／23、23／21。

資料來源為 `results/stage12_conditional_probability.csv`。

## 3. 使用什麼統計方法？

$$
\hat p_j=x_j/n_j,\quad RD=\hat p_1-\hat p_2,\quad RR=\hat p_1/\hat p_2
$$

分子 x 是組 j 內符合條件的高壓數，分母 n 是該組全部高壓。差乘 100 得百分點，比值則看幾倍。無差異對應 RD 為零或 RR 為一。Wilson 區間按二項抽樣，冬季重抽則容許同冬相依。

## 4. 這張圖怎麼看？

同一組先讀下方兩期案數，再比較藍橘兩個符號的垂直差距。藍色為前期，橘色為後期。

## 5. 主要研究結果

南移降溫率 43/48→58/67（−3.02 個百分點），配對率 24/48→24/67（−14.18 個百分點，校正 p＝0.2568）。

## 6. 統計意義

兩期都配到二十四個往南型高壓，但分母從四十八增加到六十七。

## 7. 大氣科學上的物理意義

降溫率近似並不保證跨越低溫門檻的機會固定。

## 8. Discussion

後期雖然多十五個伴隨降溫的往南型，比例卻略低。多出來的降溫次數主要伴隨更多往南型機會。

## 9. 研究限制

這是以高壓為條件，不能拿來估算全部未配對寒潮。

## 10. 一句話結論

兩期各 24 個南移高壓配到寒潮，後期分母較大。

## 11. English figure caption

Figure S48. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Panels show (a) observed cooling and (b) a matched onset as percentages of highs. Early blue circles and late orange triangles carry individual Wilson 95% intervals. Denominators in group order are 48/67, 18/9, 60/23 and 23/21 (early/late).

# Figure S49 — Southward cooling across periods

![Figure S49 — Southward cooling across periods](figures/S49.png)

## 1. 這張圖想回答什麼問題？

往南型本身是否變得比較不冷？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12_southward_cooling_change.csv`、`results/stage12_southward_cooling_summary.csv`。

## 3. 使用什麼統計方法？

$$
\Delta=\bar X_1-\bar X_2,\quad SE=\sqrt{s_1^2/n_1+s_2^2/n_2},\quad t=\Delta/SE
$$

X 為圖中個案指標。樣本變異數 s² 各除以該組例數 n，加總開根號後將平均差標準化。Welch 法不要求等變異。單組與零比較時只取第一組的項。方向依序為南移減對照、後期減前期，或有配對減未配對。按冬重抽區間另由重抽分布取分位數。

## 4. 這張圖怎麼看？

每點是降幅，和氣溫值的冷暖方向相反。黑菱形是平均，箱內線是中位數。藍色為前期，橘色為後期。

## 5. 主要研究結果

平均距平降幅 3.01→3.15°C，差 +0.136°C，Welch 區間 [−1.058, 1.330]，p＝0.8221，g＝0.041。

## 6. 統計意義

差值約零點一四度，標準化效果很小，但區間容許正負一度以上。

## 7. 大氣科學上的物理意義

相同降幅可發生於不同背景溫度，因此需要下一章分解。

## 8. Discussion

原溫降幅也只由 3.16 升至 3.24°C，顯示這裡的結論不完全由距平基準造成。

## 9. 研究限制

未達顯著不等於已證明降幅沒有改變。

## 10. 一句話結論

沒有足夠證據判定單次南移降幅改變。

## 11. English figure caption

Figure S49. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Blue and orange points represent 48 early and 67 late Southward anomaly drops in °C. Quartile boxes contain median lines. Black diamonds and whiskers show means and individual 95% winter bootstrap intervals.

# Figure S50 — Counts before and after detrending

![Figure S50 — Counts before and after detrending](figures/S50.png)

## 1. 這張圖想回答什麼問題？

扣除長期變化後是否有同年同步訊號？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_detrended_correlation.csv`、`results/stage12_detrended_series.csv`。

## 3. 使用什麼統計方法？

$$
r=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}},\quad b=r\,s_y/s_x
$$

每冬有一對 x、y。各減去平均後計算交乘和，再以兩組離差長度標準化。斜率 b 是相關乘標準差比。去趨勢時先各自對年份迴歸，再對兩列殘差算相關。

## 4. 這張圖怎麼看？

上圖看原始計數與兩條趨勢，下圖看同一年偏離各自趨勢多少。

## 5. 主要研究結果

原始 r＝−0.1796（p＝0.2552），去線性趨勢後 r＝0.0429（自由度 39，p＝0.7899）。

## 6. 統計意義

控制一項時間變數後剩三十九個自由度，小正值不代表顯著反轉。

## 7. 大氣科學上的物理意義

同冬的其他環流背景可能主導剩餘變異。

## 8. Discussion

控制時序和控制二〇〇二年分段不是同一模型，兩者都顯示移除較慢背景後的線性共變很小。

## 9. 研究限制

去線性趨勢與扣除兩年代平均是不同處理。

## 10. 一句話結論

去趨勢後的年際同步性接近零。

## 11. English figure caption

Figure S50. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Red denotes Southward counts and purple independent starts. Panel (a) gives counts and dotted linear trends. Panel (b) shows residuals from separate regressions on winter year around zero. Annotations give Pearson and partial tests.

# Figure S51 — Diagnostics for annual regression

![Figure S51 — Diagnostics for annual regression](figures/S51.png)

## 1. 這張圖想回答什麼問題？

哪些冬季會牽動迴歸線？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_regression_diagnostics.csv`、`results/stage12_diagnostic_tests.csv`。

## 3. 使用什麼統計方法？

$$
e_i=y_i-\hat y_i,\quad DW=\frac{\sum_{i=2}^n(e_i-e_{i-1})^2}{\sum_{i=1}^ne_i^2}
$$

依冬季排序，觀測場數 y 減去擬合值為殘差 e，相鄰差的平方和除以殘差平方和。再用 Cook 距離檢查刪一冬後整體擬合改變程度。

## 4. 這張圖怎麼看？

左上找曲線或漏斗，右上看尾部，左下看連續同號，右下找超過紅線的年份。

## 5. 主要研究結果

1982 與 2012 冬 Cook 距離為 0.1129、0.1037，超過參考線。殘差一階相關 0.2369，Durbin–Watson＝1.446。

## 6. 統計意義

一九八二冬殘差約五場，二〇一二冬自變數位置較遠，影響來源不同。

## 7. 方法意義與解讀界線

此圖檢查模型可信度，無法將大殘差直接解釋成特殊環流。

## 8. Discussion

殘差常態性與函數形式都未顯示強烈違反，仍要另外看時間相依，不能用常態檢查取代自相關診斷。

## 9. 研究限制

超過經驗門檻只表示值得檢查，兩冬都保留。

## 10. 一句話結論

需檢視影響較大的冬季及殘差相依。

## 11. English figure caption

Figure S51. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Teal points show (a) residuals versus fitted starts, (b) normal quantiles with reference line and (c) residuals in time order. Panel (d) shows winter Cook distances and the red 4/42 guide. Residuals are in events per winter.

# Figure S52 — Correlations among seasonal indicators

![Figure S52 — Correlations among seasonal indicators](figures/S52.png)

## 1. 這張圖想回答什麼問題？

為何低溫日與寒潮比路徑更相關？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_correlation_matrix.csv`。

## 3. 使用什麼統計方法？

$$
r=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}},\quad b=r\,s_y/s_x
$$

每冬有一對 x、y。各減去平均後計算交乘和，再以兩組離差長度標準化。斜率 b 是相關乘標準差比。去趨勢時先各自對年份迴歸，再對兩列殘差算相關。

## 4. 這張圖怎麼看？

沿寒潮列找低溫日與冬均最低溫。矩陣上下對稱，只需讀一半。

## 5. 主要研究結果

南移與滯留次數 r＝−0.58，寒潮數與低溫日數 r＝0.74，與平均日低溫 r＝−0.80。

## 6. 統計意義

數值是相關係數，不是顯著性。對角線為同一變量自相關於零時差。

## 7. 大氣科學上的物理意義

極端低溫是正式定義必要條件，兩指標共享物理與數學來源。

## 8. Discussion

四組次數受到全年高壓總數制約。兩組負相關可來自組成替代，不必然表示兩種環流互相排斥。

## 9. 研究限制

不能拿共同定義產生的高相關當作獨立驗證。

## 10. 一句話結論

寒潮數與同站低溫指標的共同變動較強，部分來自定義重疊。

## 11. English figure caption

Figure S52. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Each square gives Pearson r across winters. The first five axes count four track groups and onsets, followed by days below 11.5°C and mean daily minimum (°C). Red is positive, blue negative and diagonal entries are unity.

# Figure S53 — Deleting one winter at a time

![Figure S53 — Deleting one winter at a time](figures/S53.png)

## 1. 這張圖想回答什麼問題？

單一異常冬季能否改寫結論？

## 2. 使用哪些研究資料？

1979–2001 年 23 冬與 2002–2020 年 19 冬。每冬統計獨立起始數，並另計南移高壓與其中降溫的次數。

資料來源為 `results/stage12_leave_one_out.csv`。

## 3. 使用什麼統計方法？

$$
r=\frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum(x_i-\bar x)^2\sum(y_i-\bar y)^2}},\quad b=r\,s_y/s_x
$$

每冬有一對 x、y。各減去平均後計算交乘和，再以兩組離差長度標準化。斜率 b 是相關乘標準差比。去趨勢時先各自對年份迴歸，再對兩列殘差算相關。

## 4. 這張圖怎麼看？

橫軸是被拿掉的年份，不是該年的相關。虛線是全樣本估計。

## 5. 主要研究結果

刪 1982 冬時 r＝−0.2380，刪 2012 冬時 r＝−0.1135，斜率範圍 −0.2983 至 −0.1534，最小 p＝0.1339。

## 6. 統計意義

最負的斜率出現在移除一九九〇冬，未必和最負相關的年份一致。

## 7. 方法意義與解讀界線

結果不由某一冬單獨決定，但可能受整段年代共同影響。

## 8. Discussion

逐冬移除是影響度評估，不能照最有利的年份刪除後改報主分析。

## 9. 研究限制

逐一刪除不能檢驗成串極端冬季的影響。

## 10. 一句話結論

逐次刪去一冬都未使年際關聯達顯著。

## 11. English figure caption

Figure S53. Taipei, 42 winters, 1979–2001 (23) and 2002–2020 (19) by start year. Each teal point indexes the omitted winter, leaving 41 observations. Dashed lines show the full-sample (a) Pearson correlation and (b) OLS slope in starts per additional Southward high.

# Figure S54 — Southward temperature evolution in two periods

![Figure S54 — Southward temperature evolution in two periods](figures/S54.png)

## 1. 這張圖想回答什麼問題？

後期最冷時刻有沒有明顯提前？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_composite.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

上格是實際氣溫，下格是距平，綠紫底是固定時窗，曲線周圍的帶狀區才是區間。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。藍色為前期，橘色為後期。

## 5. 主要研究結果

前期實溫最低 13.23°C（+36 小時），後期 13.50°C（+30 小時），同時距距平最低分別 −3.66、−3.46°C。

## 6. 統計意義

兩個最低點只差一個六小時格距，沒有低谷時間的正式檢定。

## 7. 大氣科學上的物理意義

冷空氣抵達的同步程度會影響峰值附近的曲線。

## 8. Discussion

兩期分開重抽但各自保留整冬，讓同一冬季的所有相對時點一起出現，並維持早晚期冬數不同。

## 9. 研究限制

比較一組各自最冷的時刻與比較同一時刻不同，下一圖另看分布。

## 10. 一句話結論

兩期南移後都有冷偏差，低點相隔一個取樣步長。

## 11. English figure caption

Figure S54. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Curves show (a) observed temperature and (b) anomaly in °C every six hours. Blue and orange bands are pointwise 95% period-stratified winter bootstrap intervals. Vertical dashes mark peak time. Green and lavender spans show background and post-peak windows.

# Figure S55 — Background and post-peak distributions

![Figure S55 — Background and post-peak distributions](figures/S55.png)

## 1. 這張圖想回答什麼問題？

兩段一起升高，降幅會怎麼變？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_main_table.csv`、`data/processed/southward_background_temperature.csv`。

## 3. 使用什麼統計方法？

$$
\Delta=\bar X_1-\bar X_2,\quad SE=\sqrt{s_1^2/n_1+s_2^2/n_2},\quad t=\Delta/SE
$$

X 為圖中個案指標。樣本變異數 s² 各除以該組例數 n，加總開根號後將平均差標準化。Welch 法不要求等變異。單組與零比較時只取第一組的項。方向依序為南移減對照、後期減前期，或有配對減未配對。按冬重抽區間另由重抽分布取分位數。

## 4. 這張圖怎麼看？

上下兩排分開看原溫與距平，左右對比峰前和峰後，菱形標均值。藍色為前期，橘色為後期。

## 5. 主要研究結果

背景、峰後實溫為 17.29→17.69、14.13→14.45°C，距平 +0.27→+0.72、−2.74→−2.42°C，四項 Holm p 均為 1。

## 6. 統計意義

背景原溫差的 Welch 區間約 −0.62 至 1.41°C，包含零。

## 7. 大氣科學上的物理意義

起點與終點同向抬升可以保留相近降幅，低溫門檻卻固定。

## 8. Discussion

背景距平前期約正 0.27、後期正 0.72°C，與實際溫度的改變量不同，原因見月份分解。

## 9. 研究限制

兩年代樣本內變異大，不能把平均上移解釋成氣候歸因。

## 10. 一句話結論

兩期平均起點與終點均略升，差異仍不明確。

## 11. English figure caption

Figure S55. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Dots represent highs. Boxes show quartiles and medians, diamonds means in °C. Panels (a,b) show background and post-peak temperatures and (c,d) their anomalies. Horizontal jitter separates observations.

# Figure S56 — Starting temperature, cooling and onset

![Figure S56 — Starting temperature, cooling and onset](figures/S56.png)

## 1. 這張圖想回答什麼問題？

較暖起點假說符合資料嗎？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_main_table.csv`、`results/stage12s_bootstrap_ci.csv`。

## 3. 使用什麼統計方法？

$$
D_A=\bar X_{[-120,-78]}-\bar X_{[0,42]},\quad D_B=\bar X_{[-120,-78]}-\min_{[-48,120]}X,\quad D_C=X_{-12}-X_{12}
$$

X 是實溫或距平，下標是相對小時。每六小時取值，A 比較各含八點的兩窗，B 尋找最低點，C 對照前後十二小時。正值表示降溫，只有實溫 A 大於零才記為一般降溫。

## 4. 這張圖怎麼看？

三格縱軸單位和範圍不同，只能在格內比較年代。藍色為前期，橘色為後期。

## 5. 主要研究結果

背景 +0.398°C，距平降幅 +0.136°C，配對率 50.00%→35.82%，率差 Newcombe 區間 −31.32 至 +3.94 個百分點。

## 6. 統計意義

配對差的個別區間跨零，按冬重抽也包含零。

## 7. 大氣科學上的物理意義

同樣降幅若從較暖處出發，抵達極端低溫的機會可能降低。

## 8. Discussion

不能把圖上的兩個分組區間端點直接相減當成差值區間。區塊法與分數區間回答的統計近似也不同。

## 9. 研究限制

三項的共同方向沒有構成中介效果檢定，假說尚未證實。

## 10. 一句話結論

較暖起點與較低配對率同時出現，尚無法建立因果。

## 11. English figure caption

Figure S56. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Blue circles and orange triangles give (a) mean background temperature, (b) mean anomaly drop in °C and (c) matched-onset percentage. Bars give individual 95% intervals from 10,000 winter resamples within periods. Panel scales differ.

# Figure S57 — Time-resolved differences between periods

![Figure S57 — Time-resolved differences between periods](figures/S57.png)

## 1. 這張圖想回答什麼問題？

後期差異集中在哪段？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_composite_difference.csv`。

## 3. 使用什麼統計方法？

$$
A_i(h)=T_i(h)-C_i(h),\quad \bar X_g(h)=\frac{1}{n_g}\sum_{i\in g}X_i(h)
$$

先按固定 UTC+8 對齊。第 24 時記在次日零時，四時次為 08、14、20、翌日 02 時。X 依圖取實溫 T 或距平 A，C 是該曆日同時刻前後各七天的跨冬平均。每個時距 h 對組 g 的個案平均。重抽時整冬抽取 10,000 次，保留同冬的所有曲線。

## 4. 這張圖怎麼看？

縱軸是後期減前期。陰影若跨水平零線，該點的區間容許沒有差。橫軸為相對天數，零點指區域高度峰值。每格一天含四個六小時取樣點，結果段以小時標出時距。曲線周圍的色帶為逐點 95% 按冬重抽區間。

## 5. 主要研究結果

+102 小時實溫差 +1.59°C [0.30, 2.81]，兩圖只有 +102、+108、+120 小時區間不含零。

## 6. 統計意義

三個時刻都在兩天主窗口外，不能據此重選較有利的時窗。

## 7. 大氣科學上的物理意義

可能是冷空氣離開後回暖速度不同，也可能是後續其他天氣介入。

## 8. Discussion

一百零二小時原溫差的下界仍高於零，但這不是預先指定的主要時段。可保留為後續研究線索。

## 9. 研究限制

逐點區間未控制整條曲線的同時錯誤率。

## 10. 一句話結論

少數較晚時點分離，未證實整段曲線改變。

## 11. English figure caption

Figure S57. Taipei, 115 Southward highs over 1979/80–2020/21. Lines show late minus early (a) temperature and (b) anomaly in °C versus relative days. Shading is a direct 95% pointwise winter bootstrap interval for each contrast. Green and purple indicate the two fixed means. Dashed vertical marks peak time.

# Figure S58 — Background conditions by onset status

![Figure S58 — Background conditions by onset status](figures/S58.png)

## 1. 這張圖想回答什麼問題？

原本就冷是否更容易配到寒潮？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_cold_surge_background.csv`、`results/stage12s_background_overlap.csv`。

## 3. 使用什麼統計方法？

$$
\Delta=\bar X_1-\bar X_2,\quad SE=\sqrt{s_1^2/n_1+s_2^2/n_2},\quad t=\Delta/SE
$$

X 為圖中個案指標。樣本變異數 s² 各除以該組例數 n，加總開根號後將平均差標準化。Welch 法不要求等變異。單組與零比較時只取第一組的項。方向依序為南移減對照、後期減前期，或有配對減未配對。按冬重抽區間另由重抽分布取分位數。

## 4. 這張圖怎麼看？

此圖顏色改成無起日與有起日，背景溫度看左格，距平看右格。灰色 67 例未配對，青綠色 48 例有配對。

## 5. 主要研究結果

未配對背景 17.79°C，配對為 17.14°C，後者減前者 −0.655°C [−1.66, 0.35]，Holm p＝0.3999。

## 6. 統計意義

此處四十八案為跨年代命中數，恰好與前期總案數相同，兩者不是同一群。

## 7. 大氣科學上的物理意義

前波冷空氣殘留可讓測站更接近門檻，也可能仍在舊事件中。

## 8. Discussion

背景原溫的方向符合較冷較容易配到的假設，兩種區間仍允許零和小幅相反方向。

## 9. 研究限制

依結果分組不能隔離前次寒潮的干擾。

## 10. 一句話結論

同類高壓內，配到寒潮者起點略冷，區間仍跨零。

## 11. English figure caption

Figure S58. Taipei, 115 Southward highs over 1979/80–2020/21. Gray points represent 67 highs without a new onset and teal points 48 with one on days −2 to +5. Boxes show quartiles and medians and diamonds means for (a) background temperature and (b) anomaly in °C. Both periods are pooled.

# Figure S59 — Model-based onset probability

![Figure S59 — Model-based onset probability](figures/S59.png)

## 1. 這張圖想回答什麼問題？

控制年代後還有多少證據？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_logistic_regression.csv`、`results/stage12s_estimated_probability.csv`、`results/stage12s_logistic_diagnostics.csv`。

## 3. 使用什麼統計方法？

$$
\log\frac{p}{1-p}=\alpha+\beta B+\gamma I_{\mathrm{late}},\quad OR=\exp(\beta)
$$

p 是配到新寒潮的機率，B 為背景溫度，後期指示值為 1。固定年代，把每升高一度的對數勝算差取指數，得到勝算比。同冬誤差以冬季群聚處理。

## 4. 這張圖怎麼看？

上圖看估計機率和帶狀區，下圖先確認該溫度有多少案支撐。兩條線只畫在實際範圍。藍色為前期，橘色為後期。

## 5. 主要研究結果

控制年代後，背景每暖 1°C 的勝算比 0.9218 [0.8118, 1.0467]，p＝0.2027。

## 6. 統計意義

勝算比不能解讀成機率下降七點八二個百分點。區間包含一。

## 7. 大氣科學上的物理意義

暖背景抑制極端低溫只是一種可能，模式沒有直接估算冷平流。

## 8. Discussion

逐冬移除所得點估計都低於一，卻不能據此忽略完整模型區間包含一。兩者處理的是不同問題。

## 9. 研究限制

只有四十一個有案冬季，兩年代共用斜率且尾端資料稀少。

## 10. 一句話結論

較暖背景對應較低勝算的估計方向仍有不確定性。

## 11. English figure caption

Figure S59. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Upper curves give logistic fitted onset percentages by background °C within each period’s observed range. Shading gives 95% pointwise winter-cluster limits. Lower bars count highs in 1°C bins. Model 2 uses a common log-odds slope and 41 occupied winters.

# Figure S60 — Peak months and calendar composition

![Figure S60 — Peak months and calendar composition](figures/S60.png)

## 1. 這張圖想回答什麼問題？

十二月比例提高就能解釋背景較暖嗎？

## 2. 使用哪些研究資料？

115 個南移高壓分成前期 48 例、後期 67 例，出現在 41 個冬季。兩期都用同一日曆、時刻常態。

資料來源為 `results/stage12s_monthly_distribution.csv`、`results/stage12s_climatology_decomposition.csv`。

## 3. 使用什麼統計方法？

$$
\Delta\bar T=\Delta\bar C+\Delta\bar A
$$

按 UTC 峰值月份計數。先把背景實溫 T 分為同日同時常態 C 和距平 A，再分別求後期減前期的平均差。

## 4. 這張圖怎麼看？

左格用世界時，右格按臺北時間。柱高是比例，上方數字是個案數，不能混讀。藍色為前期，橘色為後期。

## 5. 主要研究結果

UTC 十二、一、二月前期各 13、20、15 次，後期 25、20、22 次。背景差 +0.398°C，常態部分 −0.059°C，距平部分 +0.456°C，尾差來自四捨五入。

## 6. 統計意義

分解使用各高壓八個背景時點的同時刻氣候值，和只比較月份頻率不同。

## 7. 方法意義與解讀界線

日期與時刻組合帶來的氣候項微幅偏負，正差主要在距平。

## 8. Discussion

後期世界時十二月的二十五案換成臺北日期後有二十四案。這是時間座標的改變，未調整原研究冬季歸屬。

## 9. 研究限制

距平也包含個案抽樣、環流及站址差異，不能直接當成增暖量。

## 10. 一句話結論

月份組成無法單獨解釋較暖的背景估計。

## 11. English figure caption

Figure S60. Taipei, 115 Southward highs, 1979–2001 (blue, 48) and 2002–2020 (orange, 67). Bars give within-period shares of Southward peaks by (a) UTC and (b) Taipei month. Numbers above bars are counts. Two late February peaks fall on 1 March locally. Winter assignment stays fixed.

# 統計表與對照資料

下列欄名與英文文件保持一致，方便逐列回查。差值的正負取決於表註指定的相減順序。科學記號 e−6 表示乘以十的負六次方。

## Table S1 — Observation coverage

Taipei station records and aligned samples.

| Series | Expected | Valid | Missing |
| --- | --- | --- | --- |
| Official daily minimum | 15,706 | 15,703 | 3 |
| Hourly air temperature | 376,944 | 376,944 | 0 |
| Six-hour series | 62,824 | 62,824 | 0 |
| November–March dates | 6,353 | 6,353 | 0 |
| December–February dates | 3,791 | 3,791 | 0 |
| High-relative samples | 15,333 | 15,333 | 0 |

The first three rows cover 1979–2021. The last row counts repeated observations when windows overlap.

## Table S2 — High counts by period

Counts of centers by winter start year.

| Group | 1979–2001 | 2002–2020 | Total |
| --- | --- | --- | --- |
| Southward | 48 | 67 | 115 |
| Eastward | 18 | 9 | 27 |
| Stationary | 60 | 23 | 83 |
| Omission | 23 | 21 | 44 |
| Total | 149 | 120 | 269 |

Early and late periods contain 23 and 19 winters. All groups enter the station analysis.

## Table S3 — Fixed daily thresholds

November–March, 6,353 valid dates per row.

| Variable | Rank | Rule (°C) | Days | Ties |
| --- | --- | --- | --- | --- |
| Daily minimum | PR10 | < 11.5 | 618 | 31 |
| Daily minimum | PR20 | > 13.0 | 5050 | 64 |
| 48 h fall | PR90 | ≥ 3.6 | 664 | 41 |
| 24 h rise | PR90 | ≥ 2.2 | 655 | 59 |

PR denotes percentile. Days satisfy the printed inequality. Ties equal the threshold.

## Table S4 — Cold surge definitions

DJF counts and event means over 42 winters.

| Trigger screen | End rule | Events | Days | Min °C | Drop °C |
| --- | --- | --- | --- | --- | --- |
| Original OR | A | 354 | 4.19 | 11.48 | 4.16 |
| Modified OR | A | 189 | 5.59 | 9.44 | 3.80 |
| Original OR | B | 317 | 4.79 | 11.09 | 4.05 |
| Modified OR | B | 189 | 5.67 | 9.44 | 3.77 |
| Modified OR | Revised B | 179 | 6.04 | 9.42 | 4.15 |

A allows same-day retreat. B waits one day. Only the final row uses the revised low-temperature safeguard. Days include both endpoints.

## Table S5 — Track duration

Elapsed hours between first and last tracked centers.

| Group | Highs | Mean | Median | Range | End < +120 h |
| --- | --- | --- | --- | --- | --- |
| Southward | 115 | 100.96 | 96 | 42–192 | 112 |
| Eastward | 27 | 131.56 | 126 | 66–240 | 21 |
| Stationary | 83 | 69.83 | 66 | 24–138 | 83 |
| Omission | 44 | 106.09 | 105.0 | 36–246 | 43 |
| Total | 269 | 95.26 | 90 | 24–246 | 259 |

Last column counts highs by peak-relative endpoint, using four provisional index labels.

## Table S6 — Sensitivity to match eligibility

Matched highs and Pearson tests of independence, 3 df.

| Sample | Window | Hit | Valid | Rate % | χ² | Raw p |
| --- | --- | --- | --- | --- | --- | --- |
| Available | A | 111 | 269 | 41.26 | 0.4875 | 0.9216 |
| Available | B | 81 | 265 | 30.57 | 4.4160 | 0.2199 |
| Available | C | 74 | 269 | 27.51 | 3.8467 | 0.2785 |
| Common | A | 110 | 265 | 41.51 | 0.3702 | 0.9463 |
| Common | B | 81 | 265 | 30.57 | 4.4160 | 0.2199 |
| Common | C | 74 | 265 | 27.92 | 4.4871 | 0.2134 |

A uses days −2 to +5, B intersects A with tracking dates and C uses days 0 to +5. Common excludes four uncertain tracks throughout.

## Table S7 — Anomaly drops by group

Method A, °C. Intervals are individual 95% limits.

| Group | n | Mean | SD | Median | Winter CI |
| --- | --- | --- | --- | --- | --- |
| All | 269 | 2.01 | 3.40 | 1.95 | [1.63, 2.39] |
| Southward | 115 | 3.09 | 3.25 | 3.05 | [2.49, 3.70] |
| Eastward | 27 | 0.52 | 3.54 | 0.63 | [−0.79, 1.75] |
| Stationary | 83 | 0.66 | 3.08 | 0.94 | [−0.06, 1.37] |
| Omission | 44 | 2.62 | 3.17 | 2.42 | [1.69, 3.64] |

SD is the sample standard deviation. CI uses 10,000 winter resamples. Positive means indicate cooling.

## Table S8 — One-sample tests of cooling

Positive mean anomaly drop versus zero, one-sided.

| Group | n | SE | t | df | 95% t CI | Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| Southward | 115 | 0.303 | 10.20 | 114 | [2.49, 3.69] | 1.92e-17 |
| Eastward | 27 | 0.682 | 0.76 | 26 | [−0.88, 1.92] | 0.2263 |
| Stationary | 83 | 0.338 | 1.96 | 82 | [−0.01, 1.33] | 0.0538 |
| Omission | 44 | 0.478 | 5.49 | 43 | [1.66, 3.59] | 3.01e-06 |

SE and two-sided confidence limits are in °C. Holm correction covers four one-sided tests. df denotes degrees of freedom.

## Table S9 — Welch comparisons of mean cooling

Two-sided contrasts in °C, first group minus second.

| Contrast | n | Diff. | 95% CI | t | df | g | Holm p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S−E | 115/27 | 2.57 | [1.06, 4.08] | 3.44 | 37.0 | 0.77 | 0.0029 |
| S−ST | 115/83 | 2.43 | [1.53, 3.32] | 5.35 | 182.1 | 0.76 | 7.87e-07 |
| S−O | 115/44 | 0.47 | [−0.66, 1.59] | 0.82 | 79.7 | 0.14 | 0.4123 |
| E−ST | 27/83 | −0.14 | [−1.68, 1.40] | −0.19 | 39.6 | −0.04 | 0.8534 |
| E−O | 27/44 | −2.10 | [−3.77, −0.43] | −2.53 | 50.5 | −0.63 | 0.0441 |
| ST−O | 83/44 | −1.96 | [−3.13, −0.80] | −3.35 | 85.6 | −0.63 | 0.0060 |

S, E, ST and O denote Southward, Eastward, Stationary and Omission. The last row uses ST−O. First three p values use the primary family, others all six. g is Hedges’ effect size.

## Table S10 — Observed and expected counts

Highs by outcome. Entries are observed / expected.

| Group | Cooling | No cooling | Onset | No onset |
| --- | --- | --- | --- | --- |
| Southward | 101 / 85.50 | 14 / 29.50 | 48 / 47.45 | 67 / 67.55 |
| Eastward | 15 / 20.07 | 12 / 6.93 | 10 / 11.14 | 17 / 15.86 |
| Stationary | 47 / 61.71 | 36 / 21.29 | 36 / 34.25 | 47 / 48.75 |
| Omission | 37 / 32.71 | 7 / 11.29 | 17 / 18.16 | 27 / 25.84 |

N = 269 per table. Expected counts use the two margins under independence. Cooling and onset can coexist.

## Table S11 — Primary probability differences

Southward minus each group in percentage points.

| Event | Other | n | Diff. | 95% CI | Holm p |
| --- | --- | --- | --- | --- | --- |
| Cooling | Eastward | 115/27 | 32.27 | [13.93, 51.13] | 0.0002 |
| Cooling | Stationary | 115/83 | 31.20 | [18.75, 42.94] | 1.85e-06 |
| Cooling | Omission | 115/44 | 3.74 | [−7.03, 18.02] | 0.5337 |
| Onset | Eastward | 115/27 | 4.70 | [−15.91, 22.70] | 1.0000 |
| Onset | Stationary | 115/83 | −1.63 | [−15.38, 12.01] | 1.0000 |
| Onset | Omission | 115/44 | 3.10 | [−13.96, 18.92] | 1.0000 |

Intervals use Newcombe–Wilson. Each outcome has three pooled two-sided z tests.

## Table S12 — Relative occurrence

Southward divided by comparison probability.

| Event | Other group | n | RR | 95% CI |
| --- | --- | --- | --- | --- |
| Cooling | Eastward | 115/27 | 1.58 | [1.12, 2.23] |
| Cooling | Stationary | 115/83 | 1.55 | [1.27, 1.89] |
| Cooling | Omission | 115/44 | 1.04 | [0.90, 1.21] |
| Onset | Eastward | 115/27 | 1.13 | [0.66, 1.93] |
| Onset | Stationary | 115/83 | 0.96 | [0.69, 1.33] |
| Onset | Omission | 115/44 | 1.08 | [0.70, 1.66] |

RR is the ratio of the two observed proportions. Confidence limits use log RR. Unity means equal rates.

## Table S13 — Winter frequency contrasts

Early (23 winters) and late (19) mean counts per winter.

| Measure | Early | Late | Δ | 95% CI | Holm p |
| --- | --- | --- | --- | --- | --- |
| Southward | 2.09 | 3.53 | 1.44 | [0.47, 2.40] | 0.0188 |
| Southward cooling | 1.87 | 3.05 | 1.18 | [0.24, 2.12] | 0.0307 |
| All cooling highs | 4.43 | 5.16 | 0.72 | [−0.45, 1.90] | 0.2199 |
| Independent starts | 5.04 | 3.32 | −1.73 | [−2.99, −0.47] | 0.0252 |
| All highs | 6.48 | 6.32 | −0.16 | [−1.24, 0.92] | 1.0000 |
| Eastward | 0.78 | 0.47 | −0.31 | [−0.78, 0.17] | 1.0000 |
| Stationary | 2.61 | 1.21 | −1.40 | [−2.03, −0.76] | 0.0005 |
| Omission | 1.00 | 1.11 | 0.11 | [−0.63, 0.84] | 1.0000 |
| Matched highs | 2.96 | 2.26 | −0.69 | [−1.69, 0.30] | 1.0000 |
| Southward matches | 1.04 | 1.26 | 0.22 | [−0.50, 0.94] | 1.0000 |
| Other cooling highs | 2.57 | 2.11 | −0.46 | [−1.40, 0.48] | 1.0000 |

Δ is late minus early. The first four form the primary Welch family. Remaining results are exploratory and retain the original broader correction.

## Table S14 — Correlations with Southward counts

Pearson estimates for 42 complete winters.

| Other variable | r | 95% CI | Raw p |
| --- | --- | --- | --- |
| Independent onsets | −0.1796 | [−0.458, 0.132] | 0.2552 |
| Distinct surge days | −0.2231 | [−0.494, 0.087] | 0.1555 |
| Sub-P10 days | −0.1524 | [−0.436, 0.159] | 0.3354 |
| Mean minimum (°C) | 0.2098 | [−0.101, 0.483] | 0.1824 |
| Lowest minimum (°C) | −0.1818 | [−0.460, 0.129] | 0.2492 |

Fisher-transformed limits. Only the first relationship was primary. Counts refer to DJF.

## Table S15 — Annual linear models

Independent onsets per winter, 42 observations.

| Model | Intercept | Slope | SE | Slope 95% CI | Raw p |
| --- | --- | --- | --- | --- | --- |
| OLS | 4.911 | −0.2372 | 0.2055 | [−0.652, 0.178] | 0.2552 |
| Period | 5.049 | −0.0028 | 0.2159 | [−0.440, 0.434] | 0.9899 |
| HAC 1 | 4.911 | −0.2372 | 0.1865 | [−0.614, 0.140] | 0.2109 |
| HAC 2 | 4.911 | −0.2372 | 0.1947 | [−0.631, 0.156] | 0.2304 |

Slope is per extra Southward high. OLS uses ordinary least squares. Period adds a late indicator. HAC uses heteroskedasticity and autocorrelation consistent errors with the stated lag.

## Table S16 — Probabilities by period

Positive highs / all highs. Change in percentage points.

| Group | Outcome | Early | Late | Δ | Holm p |
| --- | --- | --- | --- | --- | --- |
| Southward | Cooling | 43/48 | 58/67 | −3.02 | 0.6257 |
| Southward | Onset | 24/48 | 24/67 | −14.18 | 0.2568 |
| Eastward | Cooling | 9/18 | 6/9 | 16.67 | 1.0000 |
| Eastward | Onset | 7/18 | 3/9 | −5.56 | 1.0000 |
| Stationary | Cooling | 32/60 | 15/23 | 11.88 | 1.0000 |
| Stationary | Onset | 26/60 | 10/23 | 0.14 | 1.0000 |
| Omission | Cooling | 18/23 | 19/21 | 12.22 | 1.0000 |
| Omission | Onset | 11/23 | 6/21 | −19.25 | 1.0000 |

The two Southward comparisons form a family. Other track analyses are exploratory. A match requires a new start.

## Table S17 — Southward temperature contrasts

48 early and 67 late highs. All values except p in °C.

| Measure | Early | Late | Δ | 95% CI | Holm p |
| --- | --- | --- | --- | --- | --- |
| Background | 17.29 | 17.69 | 0.40 | [−0.62, 1.41] | 1.0000 |
| Post-peak | 14.13 | 14.45 | 0.32 | [−0.65, 1.29] | 1.0000 |
| Background anomaly | 0.27 | 0.72 | 0.46 | [−0.43, 1.35] | 1.0000 |
| Post-peak anomaly | −2.74 | −2.42 | 0.32 | [−0.54, 1.18] | 1.0000 |
| Observed drop | 3.16 | 3.24 | 0.08 | [−1.10, 1.26] | 1.0000 |
| Anomaly drop | 3.01 | 3.15 | 0.14 | [−1.06, 1.33] | 1.0000 |
| Six-hour minimum | 11.59 | 12.11 | 0.52 | [−0.42, 1.47] | 1.0000 |
| Minimum anomaly | −5.84 | −5.33 | 0.51 | [−0.40, 1.43] | 1.0000 |
| Daily minimum | 10.95 | 11.46 | 0.51 | [−0.47, 1.49] | 1.0000 |

Δ is late minus early. Individual Welch intervals. The first four tests and the last five form separate families.

## Table S18 — Logistic slopes for a new onset

115 Southward highs clustered in 41 occupied winters.

| Model | Predictor | Slope | OR | OR 95% CI | Raw p |
| --- | --- | --- | --- | --- | --- |
| 1 | Temperature | −0.0867 | 0.9169 | [0.812, 1.035] | 0.1559 |
| 2 | Temperature | −0.0814 | 0.9218 | [0.812, 1.047] | 0.2027 |
| 3 | Anomaly | −0.0146 | 0.9855 | [0.854, 1.137] | 0.8379 |

OR is the odds ratio per 1°C. Models 2 and 3 adjust for period. Individual intervals use cluster-robust errors and 40 df.

# 四項分析的整合討論

## 路徑和臺北變冷有什麼關係？

**分析一關心何時變冷。** 南移型的 24 小時降溫到峰後 12 小時最明顯，這表示變化從峰前 12 小時就已展開。再過 18 小時才到合成距平最低點，實溫低點又晚了 6 小時。高壓指標達峰、降溫最快與氣溫最低各有不同時間意義。若只看 Day 0 之後，會漏掉前段變化。相對於逐例取低點，合成後取低點的幅度較弱，反映事件之間有時間差。

**分析二關心平均降多少。** 每次事件先算兩段距平平均之差，南移為 3.09°C，東移與滯留只有 0.52、0.66°C。以南移對滯留為例，差 2.43°C，區間 1.53 至 3.32°C，標準化差約 0.76。這能同時回答差幾度及相對組內離散有多大。遺漏型平均降幅為 2.62°C，與南移差值的區間包含零。若直接排除偏西終止的南下路徑，就看不到這個有助解讀原分類的對照。

冷空氣向較低緯度移動，可能使臺北較容易受到大陸冷空氣影響。但中心軌跡不提供近地層風場與溫度梯度，無法直接算出冷平流。遺漏型的結果也提醒我們，終點經度未必足以描述整片冷空氣的範圍。這些機制需要獨立的環流證據。

## 為什麼常降溫，卻沒有較多寒潮開始？

**分析三把降溫方向和事件起始拆開。** 實溫只要下降就算降溫，暖背景上的小幅降溫也算。正式寒潮則要通過事件內低溫要求，持續低溫中不重複起算。269 個高壓中，93 個兩者都有，107 個只降溫，18 個只遇到新寒潮，其餘 51 個兩者皆無。後一種不一致可以從時間窗理解，配對容許峰前兩日開始，而兩個均溫窗不能重建所有逐日極值。

降溫的卡方值為 31.8120，V 為 0.3439，寒潮起始為 0.4875、0.0426。後者校正 p＝0.9216，現有樣本未檢出路徑差異。個案可能共用測站時刻或同一場寒潮，解讀時要並看按冬重抽和群聚模型。這裡估的是給定高壓後遇到起始的比例，不能反過來解釋為寒潮有多大比例由該路徑造成。

## 兩個年代方向相反，逐冬也會相反嗎？

**分析四區分年代平均與逐冬共變。** 每冬南移從 2.09 增至 3.53，南移且降溫從 1.87 增至 3.05，獨立寒潮從 5.04 降至 3.32。前兩者共用高壓目錄，第三者使用完整寒潮目錄。114 個不同配對開始日中有 112 個落在 DJF，不能拿這個子集取代 179 個冬季起始日。單看兩期均值無法得知同一年代內多一次南移的冬季會有幾場寒潮。

逐冬相關為 −0.1796，區間跨零，去線性趨勢後為 0.0429。加入年代指示變數後斜率約 −0.0028。這些結果都不足以將兩期相反變化推論成穩定逐年反向關係。樣本只有 42 冬，僅憑不顯著也無法排除較弱或非線性關係。

## 較暖的起點能解釋配對率下降嗎？

南移背景實溫平均從 17.29 升至 17.69°C，峰後也由 14.13 升至 14.45°C，距平降幅只差 0.136°C。相似降幅若從較高起點出發，確實可能較難越過固定低溫線。但背景均溫與日最低溫是不同指標，不能從平均差直接計算跨越門檻的機率。控制年代後，背景每升 1°C 的配對勝算比為 0.9218，區間涵蓋 1。不能把勝算比誤讀成配對率下降 7.82 個百分點，也不能據此斷言暖化造成寒潮減少。

## 如何選擇統計證據？

- 分位數提供固定判準，事件重建和逐例核對檢查規則的實際後果。原文中文與 1958 年案例支持 OR 觸發，本研究另加低溫篩選與解除護欄。
- 合成保留變化先後，按冬重抽保存同冬的共同天氣背景。逐點區間只回答指定時距，不構成全曲線檢定。
- Welch 檢定與信賴區間比較平均，Hedges’ g 表達標準化幅度。Holm 控制同一家族多次檢定的誤判風險。
- 卡方與 Cramér’s V 看整體關聯，調整殘差定位貢獻方向，機率差與機率比分別表達絕對、相對幅度。邏輯斯迴歸則在給定年代下比較勝算。
- Pearson 相關與線性迴歸看逐冬共變。殘差、自相關、逐冬刪除、時間相依穩健標準誤及計數模型分別檢查模型形式、相依性和個別冬季影響。

## 限制與後續研究

舊版 189 場改為 179 場，九段持續低溫不再被拆開，另有一組 1980 年 12 月事件因回升不足而接續。這說明事件頻率部分取決於解除條件。將來宜在獨立冬季驗證這些規則，分開報告新起始與持續低溫日。臺北單站的暫遷未做均一化，跨年代差異須與站址影響並列考慮。可優先檢查站史、取得冷平流觀測佐證並以更長紀錄檢視年際模型。以上均為待驗證方向，本研究只建立時間關聯。
