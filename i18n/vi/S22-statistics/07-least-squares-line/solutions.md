---
title: Lời giải
source: content/S22-statistics/07-least-squares-line/solutions.md
source_hash: "65eca9b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsl-residuals
Các giá trị dự đoán là 1, 2, 3, 4, nên các phần dư là $0, 1, -1, 2$ và tổng bình phương phần dư là $0 + 1 + 1 + 4 = 6$. Đường nằm ngang tốt nhất là $y = \bar{y} = 3$. Các phần dư của nó là $-2, 0, -1, 3$, với tổng bình phương $4 + 0 + 1 + 9 = 14$.
:::

::: answer chk:lsl-line
Hệ số góc là $b = 0.5 \cdot \frac{10}{8} = 0.625$ kg trên một cm, và $a = 65 - 0.625 \cdot 170 = -41.25$. Đường thẳng là $\hat{y} = -41.25 + 0.625x$. Với 180 cm, nó dự đoán $-41.25 + 112.5 = 71.25$ kg.
:::

::: answer chk:lsl-regression
(a) Điểm z là 2, nên điểm z dự đoán là $0.5 \cdot 2 = 1$, tức là 70 điểm. (b) Điểm z là $-1.5$, điểm z dự đoán là $-0.75$, tức là 52.5 điểm. (c) Theo @prop:crr-swap và đường thẳng thứ hai, điểm bài thứ nhất dự đoán cũng là 70, không phải 80.
:::

::: answer chk:lsl-fit
(a) $r^2 = 0.64$, tức là 64%. (b) $\sigma_e = 15\sqrt{1 - 0.64} = 15 \cdot 0.6 = 9$. (c) Độ lệch của đường thẳng tăng theo $x$. Các dự đoán với $x$ lớn kém chắc chắn hơn mức mà một con số duy nhất $\sigma_e$ gợi ra.
:::

::: answer chk:lsl-predict
(a) $-67.2 + 7.25 \cdot 26 = 121.3$, khoảng 121 đồ uống. (b) Không: 15 độ nằm ngoài khoảng từ 22 đến 35 của số liệu, nên đó là một phép ngoại suy. (c) Đường thẳng để dự đoán nhiệt độ từ số đồ uống, chứ không phải đường thẳng của đồ uống giải theo $x$.
:::

## Bài tập

::: solution exr:lsl-from-summary
$b = -0.6 \cdot \frac{6}{4} = -0.9$ và $a = 50 - (-0.9) \cdot 20 = 68$. Đường thẳng là $\hat{y} = 68 - 0.9x$, và với $x = 25$, nó dự đoán $68 - 22.5 = 45.5$.
:::

::: solution exr:lsl-residuals-small
Các giá trị dự đoán là 2.5, 4, 5.5, 7. Các phần dư là $0.5, 1, -1.5, 1$, và tổng bình phương phần dư là $0.25 + 1 + 2.25 + 1 = 4.5$.
:::

::: solution exr:lsl-z
(a) $0.7 \cdot (-1.5) = -1.05$. (b) $0.7 \cdot 2 = 1.4$. (c) 0: một điểm tại trung bình của $x$ được dự đoán tại trung bình của $y$.
:::

::: solution exr:lsl-share
(a) $r^2 = 0.09$ và $\sqrt{0.91} = 0.95$. (b) $r^2 = 0.81$ và $\sqrt{0.19} = 0.44$. (c) $r^2 = 0.49$ và $\sqrt{0.51} = 0.71$. Dấu của $r$ không đóng vai trò gì.
:::

::: solution exr:lsl-extrapolate
(b) và (d) là ngoại suy: chúng nằm ngoài khoảng từ 0 đến 12 tháng. (a) và (c) nằm trong khoảng đó.
:::

::: solution exr:lsl-pattern
(a) Đường thẳng là một dạng tốt. (b) Quan hệ có dạng cong, nên một đường cong khớp tốt hơn một đường thẳng. (c) Độ phân tán quanh đường thẳng tăng theo $x$, nên các dự đoán với $x$ lớn kém chắc chắn hơn.
:::

::: solution exr:lsl-four-points
Các trung bình là $\bar{x} = 2.5$ và $\bar{y} = 5$. Các độ lệch là $-1.5, -0.5, 0.5, 1.5$ và $-2, 0, -1, 3$. Tổng các tích là $3 + 0 - 0.5 + 4.5 = 7$, và tổng bình phương các độ lệch của $x$ là 5. Vậy $b = \frac{7}{5} = 1.4$ và $a = 5 - 1.4 \cdot 2.5 = 1.5$. Đường thẳng là $y = 1.5 + 1.4x$. Các phần dư của nó là $0.1, 0.7, -1.7, 0.9$, với tổng bình phương $0.01 + 0.49 + 2.89 + 0.81 = 4.2 < 4.5$.
:::

::: solution exr:lsl-five
Từ lời giải của @exr:crr-five, $\sum (x_i - \bar{x})(y_i - \bar{y}) = -34$ và $\sum (x_i - \bar{x})^2 = 40$. Vậy $b = -0.85$ và $a = 6 + 0.85 \cdot 6 = 11.1$. Đường thẳng là $y = 11.1 - 0.85x$. Các phần dư là $-0.4, -0.7, 2, -0.3, -0.6$. Tổng của chúng bằng 0, và tổng bình phương phần dư là $0.16 + 0.49 + 4 + 0.09 + 0.36 = 5.1$. Ngoài ra $r^2 = 0.922^2 = 0.85$, và $n\sigma_y^2 (1 - r^2) = 34 \cdot 0.15 = 5.1$. Tổng $\sum (x_i - \bar{x}) e_i = 1.6 + 1.4 + 0 - 0.6 - 2.4 = 0$.
:::

::: solution exr:lsl-check-data
Ở đây $\sigma_x = \sqrt{5}$ và $\sigma_y = \frac{\sqrt{5}}{2}$, nên $b = -0.8 \cdot \frac{1}{2} = -0.4$ và $a = 2.5 + 0.4 \cdot 4 = 4.1$. Đường thẳng là $y = 4.1 - 0.4x$.
:::

::: solution exr:lsl-fahrenheit
Từ $t = 1.8x + 32$, ta có $x = \frac{t - 32}{1.8}$. Vậy $y = a + \frac{b}{1.8}(t - 32) = \left(a - \frac{32b}{1.8}\right) + \frac{b}{1.8} t$. Hệ số góc là $\frac{7.2455}{1.8} = 4.03$ đồ uống trên một độ F, và tung độ gốc là $-67.16 - 128.81 = -195.97$.
:::

::: solution exr:lsl-study-back
Hệ số góc là $r \frac{\sigma_x}{\sigma_y} = 0.9 \cdot \frac{\sqrt{2}}{5\sqrt{2}} = 0.18$. Đường thẳng là $\hat{x} = 3 + 0.18(y - 60)$. Với 70 điểm, nó dự đoán $3 + 1.8 = 4.8$ giờ. Giải $70 = 46.5 + 4.5x$ cho $x = 5.22$, xa trung bình 3 hơn.
:::

::: solution exr:lsl-slope-sums
Theo @thm:lsl-line và @prop:crr-formula, $b = r \frac{\sigma_y}{\sigma_x} = \frac{\frac{1}{n}\sum x_i y_i - \bar{x}\bar{y}}{\sigma_x \sigma_y} \cdot \frac{\sigma_y}{\sigma_x}$, chính là công thức cần chứng minh. Với bốn điểm, $\sum x_i y_i = 3 + 10 + 12 + 32 = 57$, nên $b = \frac{14.25 - 12.5}{1.25} = 1.4$.
:::

::: solution exr:lsl-add-trend
Theo @exr:lsl-slope-sums, hệ số góc mới là $\frac{\frac{1}{n} \sum x_i (y_i + k x_i) - \bar{x}(\bar{y} + k\bar{x})}{\sigma_x^2}$. Tử số bằng $\left(\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}\right) + k\left(\frac{1}{n}\sum x_i^2 - \bar{x}^2\right)$. Biểu thức trong ngoặc thứ hai bằng $\sigma_x^2$, theo @prop:crr-formula với $y = x$ và @prop:crr-swap, hoặc tính trực tiếp. Vậy hệ số góc mới là $b + k$.
:::

::: solution exr:lsl-product
$b_1 = r \frac{\sigma_y}{\sigma_x}$ và $b_2 = r \frac{\sigma_x}{\sigma_y}$, nên $b_1 b_2 = r^2$.
:::

::: solution exr:lsl-tests-80
Bằng đường thẳng: $23.3 + 0.614 \cdot 80 = 72.4$. Bằng điểm z: $z_x = \frac{80 - 59.7}{9.76} = 2.08$, nên điểm z dự đoán là $0.605 \cdot 2.08 = 1.26$, và điểm số là $59.95 + 1.26 \cdot 9.91 = 72.4$.
:::

::: hint exr:lsl-median
Chia thành các khoảng $c \le 1$, $1 \le c \le 2$, $2 \le c \le 10$ và $c \ge 10$. Trên mỗi khoảng, $T$ là một hàm bậc nhất của $c$: chẳng hạn $T(c) = 11 - c$ với $1 \le c \le 2$ và $T(c) = c + 7$ với $2 \le c \le 10$. Vậy $T$ giảm đến 2 và tăng sau đó. $T(2) = 9$, còn trung bình $\frac{13}{3}$ cho $T = \frac{34}{3} = 11.3$.
:::

::: hint exr:lsl-origin
Tổng là $\sum (y_i - b x_i)^2 = b^2 \sum x_i^2 - 2b \sum x_i y_i + \sum y_i^2$, một tam thức bậc hai theo $b$ với hệ số cao nhất dương. Hãy hoàn thành bình phương, hoặc dùng @thm:mm-quadratic-extreme. Với năm học sinh, $b = \frac{945}{55} = 17.2$.
:::

::: hint exr:lsl-orthogonal
Viết $\hat{y}_i = \bar{y} + b(x_i - \bar{x})$. Khi đó $\sum \hat{y}_i e_i = \bar{y} \sum e_i + b \sum (x_i - \bar{x}) e_i$. Cả hai tổng đều bằng 0 theo @thm:lsl-residuals.
:::

::: hint exr:lsl-galton
Hệ số góc bằng $r$ nhân với độ lệch chuẩn của những người con chia cho độ lệch chuẩn của trung bình của cha mẹ: $\frac{2}{3} = r \cdot \frac{\sigma}{\sigma / \sqrt{2}} = r\sqrt{2}$. Vậy $r = \frac{2}{3\sqrt{2}} = 0.47$. Về độ phân tán, hãy dùng @prop:lsl-split: các dự đoán có phương sai $r^2 \sigma^2$, và các phần dư thêm vào phương sai $(1 - r^2)\sigma^2$.
:::

::: hint exr:lsl-mean-point
Theo chứng minh của @thm:lsl-line, $Q(b) - Q(b^*) = n\sigma_x^2 (b - b^*)^2$. Trong @fig:lsl-slope, $n\sigma_x^2 = 10$ và $b^* = 4.5$, nên đường thẳng có hệ số góc 2 có tổng bình phương phần dư là $47.5 + 10 \cdot 6.25 = 110$.
:::
