---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/solutions.md
source_hash: "458f26cf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:expf-definition
1. $y = 4^x$ và $y = 0.3^x$. Lũy thừa $x^4$ có biến ở cơ số, cơ số 1 bị loại ra, và $(-2)^x$ không có nghĩa với hầu hết các $x$.
2. $\frac{1}{9}$, $\frac{1}{3}$, $1$, $3$ và $27$.
3. $Q(1.25) = 500 \cdot 2^{5/4} = 1000 \cdot 2^{1/4} \approx 1189$.
4. Ở bên trái trục $y$, cơ số nhỏ hơn cho đường cong cao hơn. Thật vậy $1.5^{-2} = \frac{4}{9} \approx 0.44$ và $5^{-2} = 0.04$, nên $1.5^{-2}$ lớn hơn.
:::

::: answer chk:expf-properties
1. @prop:expf-left cho $3^{-n} < \frac{1}{2n}$, nên $n = 500$ thỏa mãn. Vì $3^7 = 2187 > 1000$, nên $n = 7$ đã thỏa mãn.
2. Mọi giá trị của $5^x$ đều dương, nên $-2$ không phải là một giá trị. Giá trị 2 được đạt tới theo @thm:expf-range, và chỉ một lần, vì $5^x$ là đơn ánh.
3. $3^2 = 9 < 20 < 27 = 3^3$, nên nghiệm nằm trong $[2, 3]$. Vì $3^{2.5} \approx 15.6 < 20$, nên nó nằm trong $[2.5, 3]$.
4. Nghịch biến, vì $0.8 < 1$. Đường cong đến gần trục $x$ ở bên phải.
:::

::: answer chk:expf-moving
1. $3^h = 5$. Vì $3 < 5 < 9$, nên $h$ nằm giữa 1 và 2.
2. Tiệm cận là $y = -1$, tập giá trị là $y > -1$, và giao điểm với trục $y$ có tung độ $2^3 - 1 = 7$.
3. Phép đối xứng qua trục $y$, vì $\left(\frac{1}{4}\right)^x = 4^{-x}$. Và phép co giãn theo phương ngang với hệ số 2, vì $2^x = 4^{x/2}$.
4. Đồ thị của $\left(\frac{1}{2}\right)^x$ lấy đối xứng qua trục $x$ rồi tịnh tiến lên trên 1 đơn vị. Tiệm cận là $y = 1$ ở bên phải, tập giá trị là $y < 1$, và nó cắt trục $x$ tại $(0, 0)$.
:::

::: answer chk:expf-two-points
1. $a = 5$ và $b^2 = 9$, nên $y = 5 \cdot 3^x$.
2. $b^2 = \frac{1}{4}$, nên $b = \frac{1}{2}$ và $a = 1 \cdot 2^2 = 4$. Đường cong $y = 4 \cdot \left(\frac{1}{2}\right)^x$ cho thấy sự giảm.
3. $P(t) = 8000 \cdot 1.025^t$, và $P(10) \approx 10\,241$.
4. Các tỉ số đều bằng $1.2$, còn các hiệu thì tăng. Mô hình $50 \cdot 1.2^t$ khớp.
:::

::: answer chk:expf-vs-powers
1. $2^3 = 8 < 9$, còn $32 > 25$, $64 > 36$ và $128 > 49$.
2. Bậc đầu tiên là $81 > 64$. Với $n \ge 4$, $\frac{(n + 1)^3}{n^3} \le \left(\frac{5}{4}\right)^3 < 2 < 3$, nên $3^{n + 1} = 3 \cdot 3^n > 3n^3 > (n + 1)^3$.
3. $c = 4^{1/2} = 2$.
4. $1.01^{1000} \approx 20\,959$, nên $1000^2 = 1\,000\,000$ lớn hơn.
:::

## Bài tập

::: solution exr:expf-which
(a) cơ số 7, (c) cơ số $\frac{1}{3}$, (d) cơ số $\frac{1}{2}$, vì $2^{-x} = \left(\frac{1}{2}\right)^x$, (e) cơ số $\pi$. Lũy thừa $x^7$ không phải là hàm số mũ, $(-3)^x$ không có nghĩa với hầu hết các $x$, và $1^x$ là hằng số.
:::

::: solution exr:expf-values
$f$ cho $\frac{1}{16}$, $\frac{1}{2}$, $1$, $2$ và $8$. Vì $g(x) = 4^{-x} = f(-x)$, nên $g$ cho $16$, $2$, $1$, $\frac{1}{2}$ và $\frac{1}{8}$.
:::

::: solution exr:expf-moves
(a) $y = 3$, tập giá trị $y > 3$, giao điểm với trục tung tại 4. (b) $y = 5$, tập giá trị $y < 5$, giao điểm tại 4. (c) $y = 0$, tập giá trị $y < 0$, giao điểm tại $-2$. (d) $y = -4$, tập giá trị $y > -4$, giao điểm tại $-3$.
:::

::: solution exr:expf-through
(a) $a = 3$ và $b^2 = 4$, nên $y = 3 \cdot 2^x$. (b) $b^2 = \frac{2.5}{10} = \frac{1}{4}$, nên $b = \frac{1}{2}$ và $a = 20$: $y = 20 \cdot \left(\frac{1}{2}\right)^x$. (c) $b^3 = 64$, nên $b = 4$ và $a = \frac{1}{2} \cdot 4 = 2$: $y = 2 \cdot 4^x$.
:::

::: solution exr:expf-percent
(a) $P(t) = 400 \cdot 1.04^t$ và $P(5) \approx 486.66$. (b) $A(t) = 50 \cdot 0.94^t$ và $A(5) \approx 36.7$ $\text{km}^2$.
:::

::: solution exr:expf-tables
Trong hàng $P$ mọi tỉ số đều bằng $0.75$, nên $P = 80 \cdot 0.75^t$. Trong hàng $R$ mọi hiệu đều bằng $-15$, nên $R = 80 - 15t$.
:::

::: solution exr:expf-shift
(a) $8 \cdot 2^x = 2^3 \cdot 2^x = 2^{x + 3}$. (b) $3^{x - 2} = 3^{-2} \cdot 3^x = \frac{1}{9} \cdot 3^x$. (c) $4 \cdot 2^x = 2^{x + 2}$. Theo @thm:tr-horizontal, đồ thị của $y = f(x + 2)$ là đồ thị của $f$ tịnh tiến sang trái 2 đơn vị.
:::

::: solution exr:expf-stretch
(a) $9^x = 3^{2x}$, nên đồ thị là đồ thị của $y = f(2x)$ với $f(x) = 3^x$. Theo @thm:tr-horizontal-stretch, mỗi điểm $(p, q)$ đi tới $\left(\frac{p}{2}, q\right)$. (b) $8^x = 2^{3x}$: phép nén với hệ số 3. (c) $\sqrt{2}^{\,x} = 2^{x/2}$: phép giãn với hệ số 2.
:::

::: solution exr:expf-gap
(a) $2^{-n} < \frac{1}{n}$, nên $n = 1000$ thỏa mãn. Vì $2^{10} = 1024 > 1000$ và $2^9 = 512 < 1000$, nên $n$ nhỏ nhất là 10. (b) $0.9^x = \left(\frac{10}{9}\right)^{-x}$, và $\frac{10}{9} - 1 = \frac{1}{9}$. Vậy với $x \ge n$, $0.9^x \le \left(\frac{10}{9}\right)^{-n} < \frac{9}{n}$, và $n = 900$ thỏa mãn. Máy tính cho $0.9^{43} \approx 0.0108$ và $0.9^{44} \approx 0.0097$, nên $n$ nhỏ nhất là 44.
:::

::: solution exr:expf-halving
$2^3 = 8 < 10 < 16$. Sau đó $2^{3.5} \approx 11.3 > 10$ cho $[3, 3.5]$, $2^{3.25} \approx 9.51 < 10$ cho $[3.25, 3.5]$, và $2^{3.375} \approx 10.37 > 10$ cho $[3.25, 3.375]$. Nghiệm khoảng $3.32$.
:::

::: solution exr:expf-colony
$b^2 = \frac{4800}{1200} = 4$, nên $b = 2$ và $a = \frac{1200}{2^3} = 150$. Mô hình là $Q(t) = 150 \cdot 2^t$, và lúc đầu đàn có 150 tế bào. $150 \cdot 2^t = 19\,200$ cho $2^t = 128 = 2^7$, nên $t = 7$ giờ.
:::

::: solution exr:expf-cube
Bậc đầu tiên: $2^{10} = 1024 > 1000 = 10^3$. Bước lên: cho $n \ge 10$ với $2^n > n^3$. Khi đó $\frac{(n + 1)^3}{n^3} = \left(1 + \frac{1}{n}\right)^3 \le 1.1^3 = 1.331 < 2$. Vậy $2^{n + 1} = 2 \cdot 2^n > 2n^3 > (n + 1)^3$.
:::

::: solution exr:expf-paper
$0.1 \cdot 2^x > 1000$ nghĩa là $2^x > 10^4$. Vì $2^{13} = 8192$ và $2^{14} = 16\,384$, nên cần 14 lần gấp. Với 100 km $= 10^8$ mm ta cần $2^x > 10^9$, và $2^{29} \approx 5.4 \cdot 10^8$ còn $2^{30} \approx 1.07 \cdot 10^9$. Vậy cần 30 lần gấp. Mô hình quên rằng mỗi lần gấp làm chiều dài của tờ giấy giảm một nửa. Chẳng bao lâu tờ giấy dày hơn chiều dài của nó, và nó không thể gập lại được.
:::

::: solution exr:expf-world
$b^{37} = 2$, nên $b = 2^{1/37} \approx 1.0189$ và $P(t) = 2.5 \cdot 2^{t/37}$ tỉ. Với năm 2022, $t = 72$ và $P(72) \approx 9.6$ tỉ. Mô hình cao hơn khoảng 20 %. Hệ số tăng của dân số không giữ cố định: nó giảm sau những năm 1960.
:::

::: hint exr:expf-three
Gợi ý. Nếu đường cong đi qua các điểm, cả hai tỉ số $\frac{y_2}{y_1}$ và $\frac{y_3}{y_2}$ đều bằng $b^d$. Với chiều ngược lại, lấy đường cong đi qua hai điểm đầu theo @thm:expf-two-points, và tính giá trị của nó tại $x_3$.
:::

::: hint exr:expf-near-four
Gợi ý. $1.6^4 = 6.5536 < 8$, nên $2^{3/4} > 1.6$ và $2^{4.75} > 25.6$. Trên đoạn này, $2^x \ge 2^{4.75}$ và $x^2 \le 25$.
:::

::: hint exr:expf-slow
Gợi ý. Thử $N = 13$: $1.5^{13} \approx 194.6 > 169$, còn $1.5^{12} \approx 129.7 < 144$. Với bước lên, dùng $\left(\frac{14}{13}\right)^2 < 1.17 < 1.5$.
:::
