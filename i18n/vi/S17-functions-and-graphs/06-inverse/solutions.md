---
title: "Lời giải"
source: content/S17-functions-and-graphs/06-inverse/solutions.md
source_hash: "e3ff7087"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:finv-one-to-one
1. $5 - 3x$ là đơn ánh: $5 - 3x_1 = 5 - 3x_2$ cho $x_1 = x_2$. $x^2 - 2x$ không là đơn ánh: 0 và 2 đều cho 0. $\frac{2}{x + 4}$ là đơn ánh: hai phân số bằng nhau có cùng tử số 2 thì có mẫu số bằng nhau, nên $x_1 + 4 = x_2 + 4$. $|x - 1|$ không là đơn ánh: 0 và 2 đều cho 1.
2. Viết parabol dưới dạng đỉnh $y = a(x - p)^2 + q$. Các đầu vào $p - 1$ và $p + 1$ đều cho $a + q$. Vậy đường thẳng nằm ngang $y = a + q$ cắt đồ thị hai lần.
3. Cho $2 \le x_1 < x_2$. Khi đó $0 \le x_1 - 2 < x_2 - 2$. Theo @prop:finv-square-increasing, $(x_1 - 2)^2 < (x_2 - 2)^2$.
:::

::: answer chk:finv-inverse
1. Giải $y = \frac{x - 4}{3}$: $x = 3y + 4$. Vậy $f^{-1}(x) = 3x + 4$. Kiểm tra: $f^{-1}(f(x)) = 3 \cdot \frac{x - 4}{3} + 4 = x$ và $f(f^{-1}(x)) = \frac{3x + 4 - 4}{3} = x$.
2. Từ $y(x + 2) = 3x$ ta được $x(3 - y) = 2y$. Với $y = 3$, đẳng thức này nói $0 = 6$, nên 3 không là một đầu ra. Với $y \ne 3$, $x = \frac{2y}{3 - y}$. Tập giá trị của $f$ gồm mọi $y \ne 3$, và $f^{-1}(x) = \frac{2x}{3 - x}$ với $x \ne 3$.
3. $f^{-1}(7) = 2$, $f^{-1}(-1) = 5$ và $f\big(f^{-1}(7)\big) = f(2) = 7$.
:::

::: answer chk:finv-mirror
1. $(2, 0)$, $(3, 1)$ và $(11, 3)$.
2. $f(x) = 4x - 2$. Đồ thị của $f^{-1}$ có hệ số góc $\frac14$ và đi qua $(-2, 0)$. Giải $y = 4x - 2$: $f^{-1}(x) = \frac{x + 2}{4}$.
3. $f$ đồng biến, như trong @ex:finv-sum-increasing. Theo @prop:finv-meet, hai đồ thị chỉ cắt nhau tại nơi $f(a) = a$, tức là $a^3 - 8 = 0$. Vậy $a = 2$, và giao điểm là $(2, 2)$.
:::

::: answer chk:finv-restrict
1. Giải $y = (x + 1)^2$ với $x \ge -1$: $x + 1 = \sqrt y$. Vậy $f^{-1}(x) = \sqrt x - 1$ với $x \ge 0$.
2. $f(x) = (x + 3)^2 - 4$. Với $x \le -3$, $x + 3 = -\sqrt{y + 4}$. Vậy $f^{-1}(x) = -3 - \sqrt{x + 4}$ với $x \ge -4$.
3. Khoảng $(-\infty, 0]$. Trên đó $|x| = -x$, tập giá trị là $[0, \infty)$, và $y = -x$ cho $x = -y$.
:::

::: answer chk:finv-rules
1. $f = s_7 \circ m_{1/4}$: chia cho 4, rồi cộng thêm 7. Dãy đảo ngược là $m_4 \circ s_{-7}$: trừ đi 7, rồi nhân với 4. Vậy $f^{-1}(x) = 4(x - 7) = 4x - 28$.
2. $(g \circ f)(x) = 2x^3 - 1$, và $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ cho $\sqrt[3]{\frac{x + 1}{2}}$. $(f \circ g)(x) = (2x - 1)^3$, và $(f \circ g)^{-1} = g^{-1} \circ f^{-1}$ cho $\frac{\sqrt[3]{x} + 1}{2}$.
3. $f(f(x)) = 6 - (6 - x) = x$. Đồ thị cắt $y = x$ tại nơi $6 - x = x$, tức là tại điểm $(3, 3)$.
:::

## Bài tập

::: solution exr:finv-test
(a) Là đơn ánh: $4 - 7x_1 = 4 - 7x_2$ cho $x_1 = x_2$.

(b) Không là đơn ánh: $f(1) = f(-1) = 2$.

(c) Không là đơn ánh: $f(0) = f(1) = 0$.

(d) Là đơn ánh: $\frac{1}{x_1 + 2} = \frac{1}{x_2 + 2}$ cho $x_1 + 2 = x_2 + 2$.

(e) Không là đơn ánh: $|1| = |-1|$.

(f) Là đơn ánh: $\sqrt{x_1} = \sqrt{x_2}$ cho $x_1 = x_2$ khi ta bình phương hai vế.
:::

::: solution exr:finv-formula
(a) $y = 5x - 2$ cho $f^{-1}(x) = \frac{x + 2}{5}$ với mọi số thực $x$.

(b) $f^{-1}(x) = 3x - 4$ với mọi số thực $x$.

(c) $x^3 = y + 8$ cho $f^{-1}(x) = \sqrt[3]{x + 8}$ với mọi số thực $x$.

(d) $y - 2 = \frac1x$. Vì $\frac1x \ne 0$, đầu ra 2 không xuất hiện. Với $y \ne 2$, $x = \frac{1}{y - 2}$. Vậy $f^{-1}(x) = \frac{1}{x - 2}$ với $x \ne 2$.
:::

::: solution exr:finv-table
(a) Đọc bảng của $f$ từ hàng dưới lên hàng trên.

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $f^{-1}(x)$ | 3 | 5 | 4 | 1 | 2 |

Vậy $f^{-1}\big(f^{-1}(1)\big) = f^{-1}(3) = 4$.

(b) $g(1) = g(3) = 2$, nên $g$ không là đơn ánh. Đầu ra 2 có hai đầu vào, và không thể định nghĩa $g^{-1}(2)$. Ngoài ra, 4 không là một đầu ra của $g$.
:::

::: solution exr:finv-values
Hàm số $f$ đồng biến, vì hàm lập phương đồng biến. Vậy mỗi giá trị có một đầu vào. $2x^3 + 1 = 17$ cho $x^3 = 8$, nên $f^{-1}(17) = 2$. Tương tự, $f^{-1}(1) = 0$, $f^{-1}(-15) = -2$ và $f^{-1}(-53) = -3$.
:::

::: solution exr:finv-graph-points
(a) Đổi chỗ các tọa độ: $(-3, -2)$, $(1, 0)$, $(4, 1)$ và $(5, 3)$. Vì $f(1) = 4$, nên $f^{-1}(4) = 1$.

(b) Theo @thm:finv-mirror, mỗi điểm của $f^{-1}$ là ảnh đối xứng của một điểm của $f$ qua đường thẳng $y = x$.
:::

::: solution exr:finv-kelvin
(a) $C = K - 273.15$. Hàm số ngược là $K \mapsto K - 273.15$.

(b) $100 + 273.15 = 373.15$ kelvin. Và 0 kelvin là $0 - 273.15 = -273.15$ độ C.
:::

::: solution exr:finv-fraction
Từ $y(x + 3) = 2x - 1$ ta được $x(y - 2) = -1 - 3y$. Với $y = 2$, đẳng thức này nói $0 = -7$, nên 2 không là một đầu ra. Với $y \ne 2$,
$$ x = \frac{3y + 1}{2 - y}. $$
Vậy $f^{-1}(x) = \frac{3x + 1}{2 - x}$ với $x \ne 2$. Tập giá trị của $f$ gồm mọi $y \ne 2$. Tập giá trị của $f^{-1}$ là tập xác định của $f$, gồm mọi $x \ne -3$. Kiểm tra: $f(0) = -\frac13$ và $f^{-1}\big(-\frac13\big) = \frac{-1 + 1}{2 + 1/3} = 0$.
:::

::: solution exr:finv-restrict
(a) $x^2 + 6x = (x + 3)^2 - 9$.

(b) Tập giá trị của mỗi thu hẹp là $[-9, \infty)$. Từ $(x + 3)^2 = y + 9$: trên $[-3, \infty)$, $x + 3 = \sqrt{y + 9}$, nên $f^{-1}(x) = -3 + \sqrt{x + 9}$. Trên $(-\infty, -3]$, $x + 3 = -\sqrt{y + 9}$, nên $f^{-1}(x) = -3 - \sqrt{x + 9}$. Cả hai hàm số ngược đều có tập xác định $[-9, \infty)$.

(c) $f^{-1}(16) = -3 + \sqrt{25} = 2$. Kiểm tra: $f(2) = 4 + 12 = 16$, và $2 \ge -3$.
:::

::: solution exr:finv-increasing
(a) Hàm lập phương đồng biến, như trong @ex:finv-sum-increasing, và $3x$ cũng vậy. Cho $x_1 < x_2$. Khi đó $x_1^3 < x_2^3$ và $3x_1 < 3x_2$. Cộng lại: $f(x_1) < f(x_2)$.

(b) $f(1) = 4$, $f(2) = 14$ và $f(-3) = -36$. Vậy $f^{-1}(4) = 1$, $f^{-1}(14) = 2$ và $f^{-1}(-36) = -3$.

(c) Theo @prop:finv-meet, hai đồ thị chỉ cắt nhau tại nơi $f(a) = a$: $a^3 + 2a = 0$, tức là $a(a^2 + 2) = 0$. Vì $a^2 + 2 > 0$, nên $a = 0$. Điểm chung duy nhất là $(0, 0)$.
:::

::: solution exr:finv-compose
(a) $(g \circ f)(x) = (2x + 1)^3$. Giải $y = (2x + 1)^3$: $2x + 1 = \sqrt[3]{y}$, nên $(g \circ f)^{-1}(x) = \frac{\sqrt[3]{x} - 1}{2}$. Với @thm:finv-composite: $f^{-1}(x) = \frac{x - 1}{2}$ và $g^{-1}(x) = \sqrt[3]{x}$, nên $f^{-1}\big(g^{-1}(x)\big) = \frac{\sqrt[3]{x} - 1}{2}$. Hai kết quả trùng nhau.

(b) $(f \circ g)(x) = 2x^3 + 1$, và $(f \circ g)^{-1}(x) = g^{-1}\big(f^{-1}(x)\big) = \sqrt[3]{\frac{x - 1}{2}}$.
:::

::: solution exr:finv-self
(a) Với $x \ne 3$,
$$ 3f(x) + 4 = \frac{3(3x + 4) + 4(x - 3)}{x - 3} = \frac{13x}{x - 3}, \qquad f(x) - 3 = \frac{(3x + 4) - 3(x - 3)}{x - 3} = \frac{13}{x - 3}. $$
Phân số thứ hai không bao giờ bằng 0, nên $f(x) \ne 3$ và $f(f(x))$ được xác định. Chia cho nhau: $f(f(x)) = x$. Theo @prop:finv-self, $f^{-1} = f$.

(b) Nếu $g$ là hàm số ngược của chính nó, thì $g(g(0)) = 0$. Ở đây $g(0) = -\frac12$ và $g\big(-\frac12\big) = \frac{1 - k/2}{-5/2} = \frac{k - 2}{5}$. Vậy $k = 2$. Với $k = 2$, phép tính của (a) cho $2g(x) + 1 = \frac{5x}{x - 2}$ và $g(x) - 2 = \frac{5}{x - 2}$, nên $g(g(x)) = x$.
:::

::: solution exr:finv-meet
(a) Hàm số $x^2$ đồng biến trên $[0, \infty)$, nên áp dụng được @prop:finv-meet. $x^2 = x$ cho $x = 0$ hoặc $x = 1$. Các điểm chung là $(0, 0)$ và $(1, 1)$.

(b) Hàm số đồng biến trên $[0, \infty)$. Phương trình $x^2 + 1 = x$ có biệt thức $1 - 4 < 0$, nên nó vô nghiệm. Theo @prop:finv-meet, hai đồ thị không cắt nhau. Trong hình vẽ, đồ thị của $f$ nằm phía trên đường thẳng $y = x$, và đồ thị của $f^{-1}$ nằm phía dưới đường thẳng đó.
:::

::: solution exr:finv-moved
(a) $y - 1 = (x - 2)^3$ cho $x = 2 + \sqrt[3]{y - 1}$. Vậy $g^{-1}(x) = \sqrt[3]{x - 1} + 2$.

(b) Ở đây $f(x) = x^3$, $h = 2$ và $k = 1$. @ex:finv-moved cho $g^{-1}(x) = f^{-1}(x - 1) + 2 = \sqrt[3]{x - 1} + 2$, cùng một kết quả.

(c) Đó là đồ thị của $y = \sqrt[3]{x}$ dịch sang phải 1 đơn vị và lên trên 2 đơn vị.
:::

::: solution exr:finv-disc
(a) Bán kính không bao giờ âm. Trên $[0, \infty)$, diện tích đồng biến, nên $A$ là đơn ánh trên đó. Từ $A = \pi r^2$ với $r \ge 0$ ta được $r = \sqrt{A / \pi}$ với $A \ge 0$.

(b) $r = \sqrt{50/\pi} \approx 3.99$ cm.
:::

::: solution exr:finv-mobius
Gợi ý. (a) Giải $y(cx + d) = ax + b$ theo $x$, và chứng minh rằng $y = \frac ac$ không là một đầu ra. (b) Đẳng thức $f^{-1} = f$ có nghĩa là $(dx - b)(cx + d) = (ax + b)(-cx + a)$ với mọi $x$ được phép. Khai triển và so sánh các hệ số của $x^2$: $c(a + d) = 0$. (c) Ở đây $\frac{2x + 4}{x + 2} = 2$ với mọi $x \ne -2$. Hàm số là hằng số và không có hàm số ngược.
:::

::: solution exr:finv-root-sum
Gợi ý. (a) Cả $x$ và $\sqrt x$ đều đồng biến. Theo (c), mọi $y \ge 0$ đều là một đầu ra. (b) $f(4) = 6$ và $f(9) = 12$. (c) Với $u = \sqrt x \ge 0$, giải $u^2 + u = y$. Nghiệm có $u \ge 0$ là $u = \frac{-1 + \sqrt{1 + 4y}}{2}$, nên $f^{-1}(x) = \left(\frac{-1 + \sqrt{1 + 4x}}{2}\right)^2$.
:::

::: solution exr:finv-pieces
Gợi ý. (a) Xét ba trường hợp: cả hai đầu vào đều không vượt quá 1, cả hai đều lớn hơn 1, và $x_1 \le 1 < x_2$. Trong trường hợp cuối, $f(x_1) \le 2 < f(x_2)$. (b) Phần thứ nhất có tập giá trị $(-\infty, 2]$ và phần thứ hai có tập giá trị $(2, \infty)$. Vậy $f^{-1}(x) = \frac x2$ với $x \le 2$ và $f^{-1}(x) = x - 1$ với $x > 2$.
:::

::: solution exr:finv-one-sided
Gợi ý. (a) $(\sqrt x)^2 = x$ với $x \ge 0$. (b) $f(g(-1)) = \sqrt{1} = 1$. (c) @prop:finv-check cần tập xác định của $g$ là tập giá trị của $f$, tức là $[0, \infty)$. Hàm số ngược là thu hẹp của $g$ trên $[0, \infty)$. (d) Áp dụng $g$ vào $f(x_1) = f(x_2)$, như trong chứng minh của @prop:finv-check.
:::

::: solution exr:finv-cubic
Gợi ý. (a) $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$, nên $f(x) = (x + 1)^3 + 4$. (b) $f$ là hàm lập phương đã dịch chuyển, và $f^{-1}(x) = \sqrt[3]{x - 4} - 1$. (c) $f^{-1}(12) = 1$ và $f^{-1}(4) = -1$.
:::

::: solution exr:finv-herschel
Gợi ý. (a) Dùng quy nạp theo $n$. Theo @thm:finv-composite, $(f^{n + 1})^{-1} = (f \circ f^n)^{-1} = (f^n)^{-1} \circ f^{-1}$, và tính chất kết hợp cho $(f^{-1})^n \circ f^{-1} = (f^{-1})^{n + 1}$. (b) Lần lượt triệt tiêu từng cặp $f \circ f^{-1} = \mathrm{id}$. (c) Ở đây $f^{-1}(x) = \frac{x - 1}{2}$, nên $f(x) + 1 = 2(x + 1)$ và $f^{-1}(x) + 1 = \frac{x + 1}{2}$. Dùng quy nạp theo từng chiều, hoặc áp dụng @thm:fcomp-linear-iterate cho $f$ và cho $f^{-1}$, cả hai đều có điểm bất động $-1$. (d) $f(\frac{1}{f(2)}) = f(\frac14) = \frac12 \ne 2$. Quy tắc $f \circ f^{-1} = f^0 = \mathrm{id}$ bị phá vỡ.
:::
