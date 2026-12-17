---
title: "Tóm tắt"
source: content/P2-statistics/11-analysis-of-variance/summary.md
source_hash: 57ec7ff2
translator: agent
reviewed_by: ""
---

- Mô hình một nhân tố viết đáp ứng của đơn vị $j$ trong nhóm $i$ dưới dạng $\mu + \alpha_i + \varepsilon_{ij}$ với các sai số có phân phối chuẩn cùng một phương sai. Nhiều kiểm định $t$ giữa các cặp làm tăng tỉ lệ sai lầm theo họ (@def:anova-one-way-model, @pit:anova-many-t-tests).
- Tổng bình phương toàn phần tách thành phần giữa các nhóm và phần trong nhóm, nhờ tính trực giao (@thm:anova-decomposition).
- Dưới $H_0$, tỉ số $F = \frac{\operatorname{MSB}}{\operatorname{MSW}}$ có phân phối $F(k - 1, N - k)$, nhờ hai phép chiếu trực giao. Với hai nhóm, $F = t^2$ (@thm:anova-f-null, @prop:anova-f-two-groups).
- $\mathbb{E}[\operatorname{MSB}] = \sigma^2 + \frac{1}{k - 1}\sum_i n_i\alpha_i^2$, điều này giải thích lực của kiểm định. Một kiểm định không bác bỏ không chứng tỏ các trung bình bằng nhau (@thm:anova-expected-mean-squares, @pit:anova-no-difference).
- Một tương phản có một khoảng $t$. Các tương phản trực giao tách $\operatorname{SSB}$ thành các phần độc lập. Bonferroni, Tukey và Scheffé cho các khoảng đồng thời, và chỉ các khoảng Scheffé cho phép các tương phản được chọn từ dữ liệu (@prop:anova-contrast-interval, @prop:anova-orthogonal-contrasts, @prop:anova-tukey, @thm:anova-scheffe).
- Một bố trí hai nhân tố cân bằng tách thành các hiệu ứng chính, tương tác và sai số, mỗi phần có kiểm định $F$ riêng (@thm:anova-two-way-decomposition). Các bố trí không cân bằng cần các phép so sánh mô hình (@pit:anova-unbalanced).
- Các khối loại bỏ sự biến thiên giữa các đơn vị tương tự nhau khỏi sai số. Kiểm định $t$ ghép cặp là một phân tích khối với hai cách xử lý (@def:anova-block-design, @prop:anova-paired-as-block).
- Các phương sai khác nhau cùng với các cỡ nhóm khác nhau làm sai lệch mức của kiểm định $F$. Kiểm định Kruskal-Wallis và kiểm định hoán vị của $F$ cần ít giả định hơn (@sec:anova-assumptions).
- Mọi kiểm định $F$ của chương này đều so sánh hai mô hình tuyến tính lồng nhau (@prop:anova-nested-models).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{Y}_{i\cdot}$ | trung bình của các đáp ứng trong nhóm $i$ | @sec:anova-one-way |
| $\alpha_i$ | hiệu ứng xử lý của nhóm $i$ | @sec:anova-one-way |
| $\operatorname{SST}$ | tổng bình phương toàn phần quanh trung bình chung | @sec:anova-sums-of-squares |
| $\operatorname{SSB}$ | tổng bình phương giữa các nhóm | @sec:anova-sums-of-squares |
| $\operatorname{SSW}$ | tổng bình phương trong nhóm | @sec:anova-sums-of-squares |
| $\operatorname{MSB}$ | bình phương trung bình giữa các nhóm, $\operatorname{SSB}/(k - 1)$ | @sec:anova-sums-of-squares |
| $\operatorname{MSW}$ | bình phương trung bình trong nhóm, $\operatorname{SSW}/(N - k)$ | @sec:anova-sums-of-squares |
| $\psi$ | một tương phản của các trung bình nhóm, một tổ hợp $\sum_i c_i\mu_i$ với $\sum_i c_i = 0$ | @sec:anova-contrasts |
| $q_{k,\nu,\alpha}$ | điểm $\alpha$ trên của phân phối khoảng biến thiên Student hóa | @sec:anova-contrasts |
| $\gamma_{ij}$ | tương tác của ô $(i, j)$ trong một bố trí hai nhân tố | @sec:anova-two-way |
