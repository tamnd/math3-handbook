---
title: "Tóm tắt"
source: content/C6-signal-processing/05-z-transform/summary.md
source_hash: "a054a22d"
translator: agent
reviewed_by: ""
---

- Biến đổi z $X(z) = \sum_n x[n] z^{-n}$ là một chuỗi Laurent trên một hình vành khăn, và hình vành khăn này có thể rỗng. Công thức và hình vành khăn cùng nhau xác định tín hiệu, bằng một tích phân hoặc bằng các thặng dư (@def:ztrf-z-transform, @prop:ztrf-region, @thm:ztrf-inversion).
- Một phép làm trễ nhân với $z^{-1}$, và một tích chập trở thành một tích (@prop:ztrf-rules).
- Một bộ lọc đệ quy với quá khứ bằng không có hàm truyền $H = B/A$. Đáp ứng xung của nó là một tổng các đa thức theo $n$ nhân với lũy thừa của các cực điểm, trừ hữu hạn mẫu (@def:ztrf-transfer-function, @thm:ztrf-rational).
- Ở dạng tối giản, nó ổn định khi và chỉ khi mọi cực điểm khác $0$ nằm trong $|z| < 1$. Phép thử của Schur và Cohn quyết định điều này từ các hệ số (@thm:ztrf-stability, @thm:ztrf-schur-cohn, @alg:ztrf-schur-cohn).
- Độ lợi là một thương của các khoảng cách đến các không điểm và các cực điểm. Một bộ lọc chặn dải hẹp có các không điểm trên đường tròn và các cực điểm ở gần chúng. Một bộ lọc toàn thông có độ lợi $1$ (@prop:ztrf-distances, @def:ztrf-notch, @def:ztrf-all-pass, @prop:ztrf-all-pass).
- Một đa thức lượng giác $R \ge 0$ là bình phương độ lợi của một bộ lọc hữu hạn. Thừa số với mọi không điểm nằm trong hình tròn đóng có pha tối thiểu và có năng lượng đến sớm nhất (@thm:ztrf-fejer-riesz, @alg:ztrf-spectral-factor, @def:ztrf-minimum-phase, @prop:ztrf-energy-delay).
- Bộ lọc Butterworth có các cực điểm nằm trên một nửa đường tròn. Ánh xạ $s = \frac{z-1}{z+1}$ biến nó thành một bộ lọc đệ quy ổn định cùng bậc, với $\Omega = \tan\frac\omega2$ (@def:ztrf-butterworth, @prop:ztrf-butterworth, @prop:ztrf-bilinear, @alg:ztrf-bilinear).
- Phép làm tròn làm một cực điểm đơn dịch đi một lượng bằng sai số chia cho tích các khoảng cách đến các cực điểm khác. Các khâu bậc hai giữ cho các khoảng cách này lớn (@prop:ztrf-sensitivity, @def:ztrf-sections, @alg:ztrf-sections).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X(z)$ | biến đổi z của tín hiệu $x$ | @sec:ztrf-transform |
| $H(z)$ | hàm truyền của một bộ lọc | @sec:ztrf-difference |
| $A(z)$ | mẫu của hàm truyền $H$ | @sec:ztrf-difference |
| $B(z)$ | tử của hàm truyền $H$ | @sec:ztrf-difference |
| $P^*(z)$ | đa thức đảo ngược $z^N\, \overline{P(1/\bar z)}$ | @sec:ztrf-stability |
| $\gamma_n$ | các số thử của Schur và Cohn | @sec:ztrf-stability |
| $H_p(z)$ | bộ lọc toàn thông với cực điểm $p$ | @sec:ztrf-geometry |
| $\Omega$ | tần số trong thời gian liên tục | @sec:ztrf-bilinear |
| $\Omega_c$ | tần số cắt của một bộ lọc trong thời gian liên tục | @sec:ztrf-bilinear |
