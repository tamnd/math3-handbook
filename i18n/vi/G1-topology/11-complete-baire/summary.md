---
title: Tóm tắt
source: content/G1-topology/11-complete-baire/summary.md
source_hash: "8ae29d03"
translator: agent
reviewed_by: ""
---

- Tính đầy đủ phụ thuộc vào mêtric: $(0, 1)$ và $\mathbb{R}$ đồng phôi, và chỉ $\mathbb{R}$ là đầy đủ (@prop:cplt-not-topological). Một không gian là khả mêtric đầy đủ khi có một mêtric tương thích đầy đủ (@def:cplt-completely-metrizable), và khi đó nó là một không gian Baire (@cor:cplt-baire).
- Một tập con mở của một không gian mêtric đầy đủ là khả mêtric đầy đủ nhờ mêtric $d(x, y) + |1/d(x, F) - 1/d(y, F)|$ (@thm:cplt-open-subset). Các không gian con khả mêtric đầy đủ của một không gian khả mêtric đầy đủ chính là các tập $G_\delta$ của nó (@thm:cplt-alexandrov, @thm:cplt-gdelta-converse). Vậy tập các số vô tỉ khả mêtric đầy đủ còn $\mathbb{Q}$ thì không (@thm:cplt-irrationals, @prop:cplt-rationals).
- Một không gian Ba Lan là một không gian khả li khả mêtric đầy đủ (@def:cplt-polish). Không gian $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ có các tập trụ $N_s$ làm một cơ sở gồm các tập vừa mở vừa đóng (@def:cplt-baire-sequence-space). Liên phân số làm nó đồng phôi với tập các số vô tỉ (@thm:cplt-nn-irrationals), và nó ánh xạ liên tục lên mỗi không gian Ba Lan khác rỗng (@thm:cplt-polish-image).
- Một không gian Hausdorff compact địa phương là một không gian Baire (@thm:cplt-baire-lch), nhờ các bao đóng compact lồng nhau (@lem:cplt-lch-closures). Vậy một không gian Hausdorff compact địa phương đếm được khác rỗng có một điểm cô lập (@prop:cplt-countable-lch).
- Một cấu trúc đều là một bộ lọc các lân cận đều quanh đường chéo, đóng với phép lấy nghịch đảo và có các nửa đối với phép hợp (@def:cplt-uniform-space, @def:cplt-entourage). Mêtric và nhóm tôpô cho các cấu trúc đều (@prop:cplt-metric-uniform, @prop:cplt-group-uniform). Một bộ lọc Cauchy có các tập nhỏ đối với mỗi lân cận đều, và với một không gian mêtric, tính đầy đủ theo bộ lọc Cauchy chính là tính đầy đủ theo dãy Cauchy (@def:cplt-cauchy-filter, @prop:cplt-metric-complete).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{N}$ | không gian Baire của các dãy, tích của đếm được bản sao của không gian rời rạc $\mathbb{N}$ | @sec:cplt-polish |
| $U[x]$ | tập các điểm $y$ với $(x, y)$ thuộc lân cận đều $U$ | @sec:cplt-uniform |
