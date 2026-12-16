---
title: Lời giải
source: content/S22-statistics/09-confidence-intervals/solutions.md
source_hash: "52bc83f1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cfi-estimate
1. $1.96\sqrt{\frac{0.25 \cdot 0.75}{400}} \approx 1.96 \cdot 0.0217 \approx 0.042$, vào khoảng 4.2 điểm phần trăm.
2. Nó không bao gồm sai lệch của mẫu: những người ở trung tâm thành phố vào buổi trưa không phải là một mẫu ngẫu nhiên của tất cả mọi người. Biên chỉ bao gồm sai số ngẫu nhiên của một mẫu ngẫu nhiên.
3. $1.96 \cdot \frac{10}{\sqrt{100}} = 1.96$.
:::

::: answer chk:cfi-proportion
1. Biên là $1.96\sqrt{\frac{0.6 \cdot 0.4}{500}} \approx 0.043$, nên khoảng là từ 0.557 đến 0.643.
2. $\hat{p}$ là tâm, $\frac{0.42 + 0.48}{2} = 0.45$, và biên là một nửa độ dài, 0.03.
3. Có. Mẫu có $500 \cdot 0.6 = 300$ lần thành công và 200 lần thất bại, cả hai đều ít nhất là 10.
:::

::: answer chk:cfi-meaning
1. Mỗi khoảng trượt với xác suất 0.10, nên vào khoảng $200 \cdot 0.10 = 20$ khoảng.
2. “Mình tin cậy 95% rằng $p$ nằm giữa 0.30 và 0.38.” Điều này có nghĩa là phương pháp cho một khoảng đúng đối với 95% tất cả các mẫu. Khoảng đã cố định, nên hoặc nó chứa $p$, hoặc không.
3. $\operatorname{SE} \approx \sqrt{\frac{0.25}{400}} = 0.025$, và $2.576 \cdot 0.025 \approx 0.064$. Khoảng là từ 0.436 đến 0.564.
:::

::: answer chk:cfi-difference
1. Sai số chuẩn là $\sqrt{\frac{0.30 \cdot 0.70}{400} + \frac{0.20 \cdot 0.80}{400}} \approx 0.0304$, và biên là $1.96 \cdot 0.0304 \approx 0.060$. Khoảng là $0.10 \pm 0.060$, từ 0.040 đến 0.160.
2. Không. Mọi giá trị trong khoảng đều dương, nên số liệu cho thấy tỉ lệ bạn nữ chơi nhạc cụ lớn hơn.
3. Các phương sai cộng lại, chứ không phải các sai số chuẩn. Sai số chuẩn là căn bậc hai của tổng các phương sai, và $\sqrt{a^2 + b^2} < a + b$ với $a, b > 0$.
:::

::: answer chk:cfi-size
1. $\left(\frac{1.96}{0.04}\right)^2 = 2401$, nên $n = 2401$.
2. $1.96 \cdot \sqrt{\frac{0.25}{2401}} = \frac{1.96}{2 \cdot 49} = 0.02$, tức là 2 điểm.
3. $0.3 \cdot 0.7 = 0.21 < 0.25$.
:::

::: answer chk:cfi-mean
1. $\operatorname{SE} = \frac{5}{10} = 0.5$, và khoảng là $40 \pm 0.98$, từ 39.02 đến 40.98.
2. Với 4 bậc tự do, $t^{*} = 2.776$. Biên là $2.776 \cdot \frac{2}{\sqrt5} \approx 2.48$, nên khoảng là từ 9.52 đến 14.48.
3. Trong một mẫu nhỏ, $s$ có thể nhỏ hơn $\sigma$ rất nhiều. Đường cong $t$ có đuôi dày hơn để tính đến điều này, nên diện tích $C$ ở giữa của nó cần một cận lớn hơn.
:::

## Bài tập

::: solution exr:cfi-margin
Sai số chuẩn ước lượng là $\sqrt{\frac{0.3 \cdot 0.7}{200}} \approx 0.032$. Biên là $1.96 \cdot 0.032 \approx 0.064$. Khoảng là từ 0.236 đến 0.364.
:::

::: solution exr:cfi-read
Khoảng là từ 0.37 đến 0.45, và $\hat{p} = 0.41$.
:::

::: solution exr:cfi-levels
$\operatorname{SE} = \sqrt{\frac{0.64 \cdot 0.36}{900}} = \frac{0.48}{30} = 0.016$. Ở mức 90%: $1.645 \cdot 0.016 \approx 0.026$. Ở mức 99%: $2.576 \cdot 0.016 \approx 0.041$.
:::

::: solution exr:cfi-mean-large
$\operatorname{SE} = \frac{15}{15} = 1$ g, nên khoảng là $1003 \pm 1.96$, từ 1001.04 đến 1004.96 g.
:::

::: solution exr:cfi-size-4
$\left(\frac{1.96}{0.08}\right)^2 = 600.25$, nên $n = 601$.
:::

::: solution exr:cfi-t-small
Với 9 bậc tự do, $t^{*} = 2.262$. Biên là $2.262 \cdot \frac{3}{\sqrt{10}} \approx 2.15$, nên khoảng là từ 17.85 đến 22.15.
:::

::: solution exr:cfi-true-false
(a) Sai. Khoảng nói về tỉ lệ của tất cả cử tri, và nó không mang xác suất nào sau khi đã được tính. (b) Đúng. (c) Sai. Cuộc thăm dò tiếp theo dao động quanh $p$, không phải quanh khoảng này. (d) Sai. Khoảng chứa các giá trị lớn hơn 0.5, chẳng hạn 0.51, nên nó không cho thấy điều này.
:::

::: solution exr:cfi-90-size
$\left(\frac{1.645}{0.06}\right)^2 \approx 751.7$, nên $n = 752$. Số này ít hơn 316 người so với mức 95%.
:::

::: solution exr:cfi-halve
Biên bằng một nửa cần mẫu gấp bốn lần: 2400 người cho 2 điểm, và 9600 người cho 1 điểm.
:::

::: solution exr:cfi-small-t
Với 19 bậc tự do, $t^{*} = 2.093$, và biên là $2.093 \cdot \frac{6}{\sqrt{20}} \approx 2.81$: từ 49.19 đến 54.81 phút. Với $z^{*}$, biên vào khoảng 2.63. Hãy báo cáo khoảng $t$: với 20 vận động viên, $s$ không phải là một giá trị chắc chắn của $\sigma$, và khoảng $z$ khẳng định quá nhiều.
:::

::: solution exr:cfi-mean-size
$\sqrt{n} \ge \frac{1.96 \cdot 12}{2} = 11.76$, nên $n \ge 138.3$, và nghiên cứu phải đo 139 người lớn.
:::

::: solution exr:cfi-count-misses
Các mẫu độc lập, nên xác suất là $0.95^{20} \approx 0.358$. Trong khoảng 64% các lớp như vậy, có ít nhất một khoảng trượt.
:::

::: solution exr:cfi-bias
Những độc giả bỏ phiếu tự chọn mình, nên họ không phải là một mẫu ngẫu nhiên của tổng thể nào. Biên sai số chỉ đo sai số ngẫu nhiên của một mẫu ngẫu nhiên. Sai lệch của một mẫu tự chọn có thể lớn hơn 0.8 điểm rất nhiều, và không công thức nào đo được nó.
:::

::: solution exr:cfi-unbiased-small
Ở đây $\mu = 3$ và $\sigma^2 = \frac{4 + 0 + 4}{3} = \frac83$. Với một mẫu $(a, b)$ cỡ 2, $s^2 = \frac{(a - b)^2}{2}$. Các mẫu $(1, 1)$, $(3, 3)$, $(5, 5)$ cho 0. Bốn mẫu có $a$ và $b$ chênh nhau 2 cho 2. Hai mẫu $(1, 5)$ và $(5, 1)$ cho 8. Trung bình là $\frac{4 \cdot 2 + 2 \cdot 8}{9} = \frac{24}{9} = \frac83$.
:::

::: solution exr:cfi-spreadsheet-99
Chỉ ô CX1 thay đổi: viết 2.576 thay cho 1.96. Vào khoảng 99% các khoảng sẽ chứa 0.4, ít hơn một chút vì biên dùng $\hat{p}$.
:::

::: solution exr:cfi-diff-hospital
Các tỉ lệ là $\hat{p}_A = \frac{30}{200} = 0.15$ và $\hat{p}_B = \frac{33}{300} = 0.11$. Sai số chuẩn của hiệu là $\sqrt{\frac{0.15 \cdot 0.85}{200} + \frac{0.11 \cdot 0.89}{300}} \approx 0.0310$, và biên là $1.96 \cdot 0.0310 \approx 0.061$. Khoảng là $0.04 \pm 0.061$, từ $-0.021$ đến 0.101. Nó chứa 0, nên số liệu không cho thấy sự khác biệt.
:::

::: hint exr:cfi-divisor-n
$v = \frac{n - 1}{n}s^2$, nên $E(v) = \frac{n - 1}{n}\sigma^2$, và độ chệch là $-\frac{\sigma^2}{n}$. Nó dần tới 0 khi $n$ tăng.
:::

::: hint exr:cfi-quarter-check
$(2p - 1)^2 = 4p^2 - 4p + 1 = 1 - 4p(1 - p)$. Khi đó $\sqrt{\hat{p}(1 - \hat{p})} \le \frac12$, và $1.96 \cdot \frac12 = 0.98$.
:::

::: hint exr:cfi-length
Khoảng đi từ $\hat{p} - m$ đến $\hat{p} + m$, nên độ dài của nó là $2m$. Rồi dùng $\sqrt{4n} = 2\sqrt{n}$.
:::

::: hint exr:cfi-both
Xác suất là $0.95 \cdot 0.95 = 0.9025$. Để có xác suất 0.95, mỗi mức $C$ phải thỏa mãn $C^2 = 0.95$, nên $C = \sqrt{0.95} \approx 0.975$.
:::

::: hint exr:cfi-zero
$\hat{p}(1 - \hat{p}) = 0$, nên biên bằng 0 và khoảng chỉ là một điểm 0. Nó khẳng định $p = 0$ với độ tin cậy 95% chỉ sau 20 lần rút. Quy tắc 10 lần thành công và 10 lần thất bại không được thỏa mãn ở đây: mẫu không có lần thành công nào.
:::

::: hint exr:cfi-overlap
Đặt $d = |\hat{p}_1 - \hat{p}_2|$. Hai khoảng không chồng lên nhau khi $d > m_1 + m_2$. Biên của hiệu là $\sqrt{m_1^2 + m_2^2}$. Bình phương hai vế để chứng minh rằng $\sqrt{m_1^2 + m_2^2} \le m_1 + m_2$.
:::
