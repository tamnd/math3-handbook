---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/solutions.md
source_hash: "108203ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:xeq-same-base
1. $5^{2x - 1} = 5^3$, nên $x = 2$. $2^{-x} = 2^4$, nên $x = -4$.
2. $3^{3x} = 3^{2x + 4}$, nên $x = 4$.
3. $x^2 = 4$, nên $x = 2$ hoặc $x = -2$.
4. $2^x(8 - 1) = 56$, nên $2^x = 8$ và $x = 3$.
:::

::: answer chk:xeq-take-logs
1. $3^x = 25$, nên $x = \log_3 25 = \frac{\log 25}{\log 3} \approx 2.930$.
2. $0.9^x = -2$ vô nghiệm, vì $0.9^x > 0$.
3. $x \log 5 = (x + 3) \log 2$, nên $x = \frac{3 \log 2}{\log 2.5} \approx 2.269$.
4. $70 e^{-0.04t} = 30$, nên $t = -25 \ln \frac{3}{7} = 25 \ln \frac{7}{3} \approx 21.2$ phút.
:::

::: answer chk:xeq-quadratic
1. $u^2 - 3u + 2 = 0$ cho $u = 1$ hoặc $u = 2$, nên $x = 0$ hoặc $x = 1$.
2. $(u + 2)(u - 1) = 0$ với $u = 5^x$. Chỉ có $u = 1$ là dương, nên $x = 0$.
3. Với $u = 3^x$: $u + \frac{9}{u} = 10$, nên $u^2 - 10u + 9 = 0$ và $u = 1$ hoặc $u = 9$. Vậy $x = 0$ hoặc $x = 2$.
4. Với $u = 2^x$: $u^2 - u = k$. Với $k \ge 0$ có đúng một nghiệm dương. Với $-\frac{1}{4} < k < 0$ có hai nghiệm dương. Với $k = -\frac{1}{4}$ nghiệm $u = \frac{1}{2}$ là nghiệm kép. Vậy đáp số là $k \ge 0$ hoặc $k = -\frac{1}{4}$.
:::

::: answer chk:xeq-log-equations
1. $2x - 1 = 9$, nên $x = 5$.
2. Tập xác định $x > 0$. $x^2 + 5x - 36 = (x + 9)(x - 4) = 0$, nên $x = 4$.
3. Tập xác định $x > 3$. $x^2 - 3x - 10 = (x - 5)(x + 2) = 0$, nên $x = 5$.
4. Với $u = \log_2 x$: $(u - 3)(u + 2) = 0$, nên $x = 8$ hoặc $x = \frac{1}{4}$.
:::

::: answer chk:xeq-inequalities
1. $3^{2x} \le 3^3$ và $3 > 1$, nên $x \le \frac{3}{2}$.
2. $\log 0.5 < 0$ làm đổi chiều: $x < \frac{\log 0.1}{\log 0.5} = \log_2 10 \approx 3.322$.
3. $0.85^n < 0.5$ cho $n > \frac{\log 0.5}{\log 0.85} \approx 4.27$, nên sau 5 năm.
4. Tập xác định $x > 0$. Cơ số $0.5 < 1$ làm đổi chiều: $x < 0.5^{-2} = 4$. Vậy $0 < x < 4$.
:::

## Bài tập

::: solution exr:xeq-same-base
(a) $x + 1 = 5$, $x = 4$. (b) $x = -4$. (c) $2x - 1 = 3$, $x = 2$. (d) $3x = 2x + 2$, $x = 2$. (e) $2^{4x} = 2^{-3/2}$, nên $x = -\frac{3}{8}$.
:::

::: solution exr:xeq-one-power
(a) $x = \log_2 10 \approx 3.322$. (b) $3^x = 12$, $x = \log_3 12 \approx 2.262$. (c) $2x = \ln 7$, $x = \frac{\ln 7}{2} \approx 0.973$.
:::

::: solution exr:xeq-no-solution
(a) và (c) vô nghiệm, vì chúng đòi $2^x = -2$. (b) $5^x = 5$, $x = 1$. (d) $x = \log_{0.5} 0.001 \approx 9.966$.
:::

::: solution exr:xeq-basic-logs
(a) $x - 2 = 25$, $x = 27$. (b) $x = 10^{-1} = 0.1$. (c) $3x = e^2$, $x = \frac{e^2}{3} \approx 2.463$.
:::

::: solution exr:xeq-basic-ineq
(a) $x > 3$. (b) Cơ số nhỏ hơn 1, nên $x \ge -3$. (c) $x < -2$.
:::

::: solution exr:xeq-which-u
(a) $u^2 + u - 12 = 0$. (b) $2u^2 - 3u - 5 = 0$. (c) Nhân $u - \frac{1}{u} = 1$ với $u$: $u^2 - u - 1 = 0$.
:::

::: solution exr:xeq-two-powers
$(x + 1) \log 3 = x \log 5$, nên $x = \frac{\log 3}{\log 5 - \log 3} = \frac{\log 3}{\log \frac{5}{3}} \approx 2.151$.
:::

::: solution exr:xeq-quad-a
(a) $u = 1$ hoặc $u = 4$, nên $x = 0$ hoặc $x = 2$. (b) $u^2 - 6u - 27 = (u - 9)(u + 3) = 0$. Chỉ có $u = 9$ là dương, nên $x = 2$. (c) $u = 1$ hoặc $u = 2$, nên $x = 0$ hoặc $x = \ln 2 \approx 0.693$.
:::

::: solution exr:xeq-log-sum
(a) Tập xác định $x > 0$. $x^2 + 6x - 27 = (x + 9)(x - 3) = 0$, nên $x = 3$. (b) Tập xác định $x > 0$. $x^2 + 3x - 10 = (x + 5)(x - 2) = 0$, nên $x = 2$.
:::

::: solution exr:xeq-find-error
Ana đã không kiểm tra tập xác định. Các lôgarit cần $x > 1$, nên $x = -3$ là một nghiệm thừa: $\log_2 (-2)$ không xác định. Nghiệm duy nhất là $x = 3$, và $\log_2 4 + \log_2 2 = 3$.
:::

::: solution exr:xeq-half-life
(a) $0.5^{t/30} = 0.25 = 0.5^2$, nên $t = 60$ năm. (b) $0.5^{t/30} = 0.05$, nên $t = 30 \cdot \frac{\log 0.05}{\log 0.5} \approx 129.7$ năm. (c) Cơ số $0.5 < 1$, nên $t > 129.7$ năm.
:::

::: solution exr:xeq-overtake
Ta cần $1000 \cdot 1.06^t > 1500 \cdot 1.04^t$, nên $\left(\frac{1.06}{1.04}\right)^t > 1.5$. Cơ số lớn hơn 1, nên $t > \frac{\log 1.5}{\log \frac{1.06}{1.04}} \approx 21.29$. Sau 22 năm A lớn hơn B: khoảng 3604 so với 3555.
:::

::: solution exr:xeq-rule-70
(a) Giải $\left(1 + \frac{p}{100}\right)^t = 2$ bằng @thm:xeq-solve. (b) Với $p = 1$; 5; 10 ta được $t \approx 69.66$; 14,21; 7,27, so với $\frac{70}{p} = 70$; 14; 7. Quy tắc này tốt khi $p$ nhỏ.
:::

::: solution exr:xeq-ineq-mixed
(a) $\log 0.9 < 0$, nên $x \le \frac{\log 0.5}{\log 0.9} \approx 6.579$. (b) Tập xác định $x > 2$. Khi đó $2x - 4 \le 9$, nên $2 < x \le 6.5$. (c) $(u - 1)(u - 3) > 0$ với $u = 3^x$, nên $u < 1$ hoặc $u > 3$. Do đó $x < 0$ hoặc $x > 1$.
:::

::: solution exr:xeq-log-base
$x^3 = 27$ cho $x = 3$. $x^{-3} = 8$ cho $x = \frac{1}{2}$. Một cơ số $b \le 0$ không cho $b^x$ với mọi số thực $x$, và các lũy thừa của 1 đều bằng 1, nên không thể định nghĩa $\log_1 y$.
:::

::: hint exr:xeq-count-k
Gợi ý. Đặt $u = 2^x$ và vẽ parabol $y = u^2 - 2u$ với $u > 0$. Điểm thấp nhất của nó là $(1, -1)$, và nó đi qua $(0, 0)$. Đếm số giao điểm với đường thẳng $y = k$ khi $u > 0$.
:::

::: hint exr:xeq-power-log
Gợi ý. Lấy lôgarit thập phân hai vế. Với $u = \log x$ bạn được $u^2 = 2 + u$.
:::

::: hint exr:xeq-sum-powers
Gợi ý. Chia cho $5^x$. Mỗi hàm số $\left(\frac{2}{5}\right)^x$ và $\left(\frac{3}{5}\right)^x$ đều nghịch biến. Thử $x = 1$.
:::

::: hint exr:xeq-homogeneous
Gợi ý. Chia cho $4^x$ và đặt $u = \left(\frac{3}{2}\right)^x$. Khi đó $9^x = 4^x u^2$ và $6^x = 4^x u$.
:::
