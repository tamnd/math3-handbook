---
title: "Bài tập"
source: content/S17-functions-and-graphs/06-inverse/exercises.md
source_hash: "c3f8cd39"
translator: agent
reviewed_by: ""
---

::: exercise exr:finv-test {level=1}
Những hàm số nào là đơn ánh? Hãy đưa ra một chứng minh, hoặc hai đầu vào có cùng một đầu ra.

(a) $4 - 7x$ (b) $x^2 + 1$ (c) $x^3 - x$ (d) $\frac{1}{x + 2}$ (e) $|x|$ (f) $\sqrt x$
:::

::: exercise exr:finv-formula {level=1}
Tìm hàm số ngược, cùng tập xác định của nó.

(a) $5x - 2$ (b) $\frac{x + 4}{3}$ (c) $x^3 - 8$ (d) $\frac1x + 2$ với $x \ne 0$
:::

::: exercise exr:finv-table {level=1}
Các hàm số $f$ và $g$ trên $\{1, 2, 3, 4, 5\}$ có các giá trị sau.

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $f(x)$ | 4 | 5 | 1 | 3 | 2 |
| $g(x)$ | 2 | 3 | 2 | 5 | 1 |

(a) Lập bảng của $f^{-1}$, và tìm $f^{-1}\big(f^{-1}(1)\big)$.

(b) Giải thích vì sao $g$ không có hàm số ngược.
:::

::: exercise exr:finv-values {level=1}
Cho $f(x) = 2x^3 + 1$. Tìm $f^{-1}(17)$, $f^{-1}(1)$, $f^{-1}(-15)$ và $f^{-1}(-53)$ mà không dùng công thức của $f^{-1}$.
:::

::: exercise exr:finv-graph-points {level=1}
Một hàm số đồng biến $f$ có các điểm $(-2, -3)$, $(0, 1)$, $(1, 4)$ và $(3, 5)$ trên đồ thị của nó.

(a) Hãy cho bốn điểm của đồ thị của $f^{-1}$, và tìm $f^{-1}(4)$.

(b) Vẽ bốn điểm của mỗi đồ thị và đường thẳng $y = x$ trong cùng một hình.
:::

::: exercise exr:finv-kelvin {level=1}
Nhiệt độ $C$ độ C tương ứng với $K = C + 273.15$ kelvin.

(a) Tìm hàm số ngược, đưa kelvin về độ C.

(b) Ở mực nước biển, nước sôi ở 100 độ C. Nhiệt độ này bằng bao nhiêu kelvin? 0 kelvin bằng bao nhiêu độ C?
:::

::: exercise exr:finv-fraction {level=2}
Cho $f(x) = \frac{2x - 1}{x + 3}$ với $x \ne -3$. Tìm $f^{-1}$, tập giá trị của $f$, và tập giá trị của $f^{-1}$. Kiểm tra rằng $f^{-1}(f(0)) = 0$.
:::

::: exercise exr:finv-restrict {level=2}
Cho $f(x) = x^2 + 6x$.

(a) Viết $f$ dưới dạng đỉnh.

(b) Tìm hàm số ngược của các thu hẹp của $f$ trên $[-3, \infty)$ và trên $(-\infty, -3]$, cùng tập xác định của chúng.

(c) Với thu hẹp trên $[-3, \infty)$, tìm $f^{-1}(16)$ và kiểm tra kết quả.
:::

::: exercise exr:finv-increasing {level=2}
Cho $f(x) = x^3 + 3x$.

(a) Chứng minh rằng $f$ đồng biến.

(b) Tìm $f^{-1}(4)$, $f^{-1}(14)$ và $f^{-1}(-36)$.

(c) Tìm mọi điểm tại đó đồ thị của $f$ và $f^{-1}$ cắt nhau.
:::

::: exercise exr:finv-compose {level=2}
Cho $f(x) = 2x + 1$ và $g(x) = x^3$.

(a) Tìm $(g \circ f)^{-1}$ theo hai cách: bằng cách giải $y = (2x + 1)^3$, và bằng @thm:finv-composite.

(b) Tìm $(f \circ g)^{-1}$.
:::

::: exercise exr:finv-self {level=2}
(a) Chứng minh rằng $f(x) = \frac{3x + 4}{x - 3}$ với $x \ne 3$ là hàm số ngược của chính nó.

(b) Tìm số $k$ sao cho $g(x) = \frac{kx + 1}{x - 2}$ với $x \ne 2$ là hàm số ngược của chính nó.
:::

::: exercise exr:finv-meet {level=2}
(a) Tìm các điểm tại đó đồ thị của $y = x^2$ với $x \ge 0$ cắt đồ thị của hàm số ngược của nó.

(b) Chứng minh rằng đồ thị của $y = x^2 + 1$ với $x \ge 0$ không cắt đồ thị của hàm số ngược của nó. Vẽ cả hai đồ thị.
:::

::: exercise exr:finv-moved {level=2}
Cho $g(x) = (x - 2)^3 + 1$.

(a) Tìm $g^{-1}$ bằng cách giải $y = g(x)$.

(b) Tìm $g^{-1}$ bằng @ex:finv-moved, và so sánh.

(c) Mô tả đồ thị của $g^{-1}$ như một bản sao đã dịch chuyển của đồ thị của $y = \sqrt[3]{x}$.
:::

::: exercise exr:finv-disc {level=2}
Một hình tròn bán kính $r$ cm có diện tích $A(r) = \pi r^2$ xăng-ti-mét vuông.

(a) Vì sao ta lấy tập xác định $[0, \infty)$ cho $A$? Tìm hàm số ngược, đưa diện tích về bán kính.

(b) Tìm bán kính của một hình tròn có diện tích 50 cm², chính xác tới 0.01 cm.
:::

::: exercise exr:finv-mobius {level=3}
Cho $f(x) = \frac{ax + b}{cx + d}$ với $c \ne 0$ và $ad - bc \ne 0$, với $x \ne -\frac dc$.

(a) Chứng minh rằng $f^{-1}(x) = \frac{dx - b}{-cx + a}$ với $x \ne \frac ac$.

(b) Chứng minh rằng $f$ là hàm số ngược của chính nó khi và chỉ khi $a + d = 0$.

(c) Điều gì xảy ra khi $ad - bc = 0$? Hãy thử với $\frac{2x + 4}{x + 2}$.
:::

::: exercise exr:finv-root-sum {level=3}
Cho $f(x) = x + \sqrt x$ với $x \ge 0$.

(a) Chứng minh rằng $f$ đồng biến, và tìm tập giá trị của nó.

(b) Tìm $f^{-1}(6)$ và $f^{-1}(12)$.

(c) Tìm công thức cho $f^{-1}$. Hãy dùng hàm số bên trong $u = \sqrt x$, như ở Chương 5.
:::

::: exercise exr:finv-pieces {level=3}
Cho $f(x) = 2x$ với $x \le 1$ và $f(x) = x + 1$ với $x > 1$.

(a) Chứng minh rằng $f$ đồng biến.

(b) Tìm $f^{-1}$ dưới dạng một hàm số cho theo từng khoảng.

(c) Vẽ đồ thị của $f$ và $f^{-1}$ trong cùng một hình.
:::

::: exercise exr:finv-one-sided {level=3}
Cho $f(x) = \sqrt x$ với $x \ge 0$, và $g(x) = x^2$ với mọi số thực $x$.

(a) Chứng minh rằng $g(f(x)) = x$ với mọi $x \ge 0$.

(b) Chứng minh rằng $f(g(x)) = x$ sai với một giá trị $x$ nào đó.

(c) Giải thích vì sao (a) và (b) không mâu thuẫn với @prop:finv-check. Thu hẹp nào của $g$ là $f^{-1}$?

(d) Chứng minh trong trường hợp tổng quát: nếu $g(f(x)) = x$ với mọi $x$ thuộc tập xác định của $f$, thì $f$ là đơn ánh.
:::

::: exercise exr:finv-cubic {level=3}
Cho $f(x) = x^3 + 3x^2 + 3x + 5$.

(a) Viết $f(x) = (x + p)^3 + q$ với các số $p$ và $q$ thích hợp.

(b) Chứng minh rằng $f$ là đơn ánh, và tìm $f^{-1}$.

(c) Tìm $f^{-1}(12)$ và $f^{-1}(4)$.
:::

::: exercise exr:finv-herschel {level=4 source=miller2026trig}
Năm 1813, John Herschel đưa ra số mũ $-1$ cho hàm số ngược. Bài tập này cho thấy vì sao dấu này phù hợp với các phép lặp của Chương 5. Cho $f$ là đơn ánh có tập xác định $A$ và tập giá trị $A$. Với $n \ge 1$, đặt $f^{-n} = (f^{-1})^n$, phép lặp thứ $n$ của $f^{-1}$.

(a) Chứng minh rằng $f^n$ là đơn ánh và $(f^n)^{-1} = f^{-n}$ với mọi $n \ge 1$.

(b) Chứng minh rằng $f^m \circ f^{-n} = f^{m - n}$ với $m \ge n \ge 1$.

(c) Cho $f(x) = 2x + 1$. Chứng minh rằng $f^n(x) + 1 = 2^n (x + 1)$ với mọi số nguyên $n$: dương, bằng không và âm.

(d) Với $f(x) = 2x$, tạm thời hãy đọc $f^{-1}(x)$ là $\frac{1}{f(x)}$. Chứng minh rằng khi đó $f\big(f^{-1}(x)\big) \ne x$ với $x = 2$. Quy tắc nào của các phép lặp bị phá vỡ?
:::

## Cùng trao đổi

1. Hãy cho ví dụ trong đời sống hằng ngày về những quá trình có thể làm ngược lại được, và những quá trình không thể làm ngược lại. Điều gì tạo nên sự khác biệt?
2. Vì sao một hàm số đơn ánh cần cả tập xác định và tập giá trị để có hàm số ngược? Điều gì sai nếu ta quên tập giá trị?
3. Phép thử đường thẳng đứng và phép thử đường thẳng nằm ngang trông giống nhau. Chúng liên hệ với nhau thế nào qua phép đối xứng qua đường thẳng $y = x$?
4. Khi bạn thu hẹp một hàm số để có hàm số ngược, bạn đưa ra một lựa chọn. Ai đưa ra lựa chọn này cho căn bậc hai? Một lựa chọn khác có thể hữu ích không?
