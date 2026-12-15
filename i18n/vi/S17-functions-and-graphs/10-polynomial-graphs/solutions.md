---
title: "Lời giải"
source: content/S17-functions-and-graphs/10-polynomial-graphs/solutions.md
source_hash: "398dc22b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pgr-ends
1. $x^4 - 3x + 5$: hướng lên ở cả hai đầu. $7x - 2x^5$: hạng tử cao nhất là $-2x^5$, nên đầu trái hướng lên và đầu phải hướng xuống. $(2 - x)^3 (x + 1)$: hạng tử cao nhất là $(-x)^3 \cdot x = -x^4$, nên hướng xuống ở cả hai đầu.
2. Các tỉ số là $\left|\frac{-6}{2}\right| = 3$, $0$ và $\left|\frac42\right| = 2$, nên $C = 3$ và $R = 2 \cdot 3 \cdot 3 = 18$. Vì $|-7| < 18$, bổ đề không cho biết gì về $p(-7)$. Tính trực tiếp ta được $p(-7) = -686 - 294 + 4 = -976 < 0$.
3. Bậc không thể là 5: một bậc lẻ làm hai đầu đi ngược hướng nhau. Đa thức có thể không có nghiệm thực nào: $x^2 + 1$ và $x^4 + 1$ hướng lên ở cả hai đầu và luôn dương.
:::

::: answer chk:pgr-multiplicity
1. $x^3 (x - 2)^2$: 0 là một nghiệm bội ba và 2 là một nghiệm kép. $x^3 - 3x - 2 = (x - 2)(x + 1)^2$: 2 là nghiệm đơn và $-1$ là nghiệm kép. $x^4 - 8x^2 + 16 = (x^2 - 4)^2 = (x - 2)^2 (x + 2)^2$: $\pm 2$ là các nghiệm kép.
2. Tại $-2$ (bội 5) và tại 3 (bội 1). Tại 1 bội là 4, và đồ thị tiếp xúc với trục.
3. $-2x^2 (x - 1)^3$.
:::

::: answer chk:pgr-signs
1. $x(x + 1)^2 (2 - x) = -x(x + 1)^2 (x - 2)$ với hạng tử cao nhất $-x^4$. Các dấu: $-$ trên $(2, \infty)$, $+$ trên $(0, 2)$, $-$ trên $(-1, 0)$, và $-$ trên $(-\infty, -1)$, vì $-1$ là một nghiệm kép.
2. Nhân tử $x^2 + 4$ luôn dương. Vậy tích âm khi và chỉ khi $(x - 1)(x + 5) < 0$, tức là khi $-5 < x < 1$.
3. $p(0) = -1 < 0$ và $p(1) = 1 > 0$, nên theo @thm:pgr-ivt có một nghiệm nằm giữa 0 và 1. Lũy thừa bậc năm đồng biến, cũng như lập phương, và $x$ cũng vậy. Vậy $p$ đồng biến, do đó là đơn ánh (@prop:finv-monotone), và nó chỉ nhận giá trị 0 một lần.
:::

::: answer chk:pgr-sketch
1. $x^3 - x^2 - 4x + 4 = x^2 (x - 1) - 4(x - 1) = (x - 1)(x - 2)(x + 2)$. Các nghiệm đơn $-2$, 1 và 2; $p(0) = 4$; đầu trái hướng xuống, đầu phải hướng lên. Các dấu: $-$ trên $(-\infty, -2)$, $+$ trên $(-2, 1)$, $-$ trên $(1, 2)$, $+$ trên $(2, \infty)$.
2. Nghiệm 0 là nghiệm kép (tiếp xúc) và 3 là nghiệm đơn (cắt); $p(0) = 0$; đầu trái hướng xuống, đầu phải hướng lên. $x^2 (x - 3) + 4 = x^3 - 3x^2 + 4 = (x - 2)^2 (x + 1)$. Với $x > -1$ biểu thức này không âm, nên $x^2 (x - 3) \ge -4$, và dấu bằng chỉ xảy ra tại $x = 2$. Vậy $(2, -4)$ là điểm thấp nhất với $x > 0$.
3. Mỗi điểm cắt cần một bội lẻ, ít nhất là 1, và một điểm tiếp xúc cần một bội chẵn, ít nhất là 2. Tổng các bội sẽ ít nhất là $1 + 1 + 1 + 2 = 5 > 4$, trái với @thm:pgr-count.
:::

::: answer chk:pgr-from-graph
1. $p(x) = c(x - 3)^2 (x + 1)$ và $p(0) = 9c = -9$, nên $p(x) = -(x - 3)^2 (x + 1)$.
2. Do tính đối xứng, đồ thị cũng tiếp xúc với trục tại $-2$. Các bội $2 + 2$ dùng hết bậc, nên $p(x) = c(x - 2)^2 (x + 2)^2 = c(x^2 - 4)^2$. Từ $p(0) = 16c = 8$ ta được $p(x) = \frac12 (x^2 - 4)^2$.
3. $x(16 - 2x)(10 - 2x) = 144$ với $0 < x < 5$ cho $x^3 - 13x^2 + 40x - 36 = 0$, tức là $(x - 2)^2 (x - 9) = 0$. Vậy $x = 2$ cm. Vì 2 là một nghiệm kép, đường thẳng $V = 144$ tiếp xúc với đồ thị tại $x = 2$: với $0 < x < 5$ ta có $V(x) - 144 = 4(x - 2)^2 (x - 9) \le 0$. Vậy 144 cm³ là thể tích lớn nhất.
:::

## Bài tập

::: solution exr:pgr-ends
(a) Hướng lên ở cả hai đầu. (b) Hạng tử cao nhất là $-x^3$: đầu trái hướng lên, đầu phải hướng xuống. (c) Hạng tử cao nhất là $-x^6$: hướng xuống ở cả hai đầu. (d) Hạng tử cao nhất là $x \cdot (-x) \cdot x = -x^3$: đầu trái hướng lên, đầu phải hướng xuống. (e) Hạng tử cao nhất là $(-2x)^3 x^2 = -8x^5$: đầu trái hướng lên, đầu phải hướng xuống.
:::

::: solution exr:pgr-leading
(a) Bậc 4, hạng tử cao nhất $x^4$. (b) $x \cdot x^2 \cdot 2x = 2x^4$, bậc 4. (c) $x^2 \cdot (-x^2) \cdot x = -x^5$, bậc 5.
:::

::: solution exr:pgr-mult
(a) 2 là nghiệm kép (tiếp xúc), $-1$ là nghiệm đơn (cắt). (b) 0 là nghiệm bội ba (cắt, dẹt), 4 là nghiệm đơn (cắt). (c) $-3$ có bội 4 (tiếp xúc), 1 là nghiệm bội ba (cắt, dẹt). (d) $(x^2 - 9)^2 = (x - 3)^2 (x + 3)^2$: cả 3 và $-3$ đều là nghiệm kép, và đồ thị tiếp xúc với trục tại cả hai điểm.
:::

::: solution exr:pgr-chart
(a) Các nghiệm đơn $-3$, 1 và 4, hệ số cao nhất 1. Các dấu: $-$ trên $(-\infty, -3)$, $+$ trên $(-3, 1)$, $-$ trên $(1, 4)$, $+$ trên $(4, \infty)$.

(b) 0 là nghiệm kép và 2 là nghiệm đơn. Các dấu: $-$ trên $(-\infty, 0)$, $-$ trên $(0, 2)$, $+$ trên $(2, \infty)$.

(c) Hạng tử cao nhất là $-x^5$. $-1$ là nghiệm bội ba và 2 là nghiệm kép. Các dấu: $-$ trên $(2, \infty)$, $-$ trên $(-1, 2)$, $+$ trên $(-\infty, -1)$.
:::

::: solution exr:pgr-intercepts
$p(0) = (-2) \cdot 1 \cdot (-5) = 10$. Các hoành độ giao điểm với trục $x$ là $-1$, 2 và 5. Hạng tử cao nhất $x^3$ cho: đầu trái hướng xuống, đầu phải hướng lên. Các dấu: $-$ trên $(-\infty, -1)$, $+$ trên $(-1, 2)$, $-$ trên $(2, 5)$, $+$ trên $(5, \infty)$. Đồ thị đi lên từ phía dưới bên trái, cắt trục tại $-1$, đi qua $(0, 10)$, đi xuống cắt trục tại 2, đổi chiều ở dưới trục, và lại cắt trục tại 5.
:::

::: solution exr:pgr-ivt-basic
$p(1) = -1 < 0$ và $p(2) = 7 > 0$, nên có một nghiệm nằm giữa 1 và 2 (@thm:pgr-ivt). Tiếp theo, $p(1.2) = -0.072 < 0$ và $p(1.25) \approx 0.203 > 0$, nên nghiệm nằm giữa 1.2 và 1.25. Chính xác đến một chữ số thập phân, nghiệm là 1.2. Đó là nghiệm duy nhất, vì $x^3 + x$ đồng biến (@ex:finv-sum-increasing).
:::

::: solution exr:pgr-sketch-cubic
$p(x) = x^2 (x + 2) - (x + 2) = (x + 2)(x - 1)(x + 1)$. Các nghiệm đơn là $-2$, $-1$ và 1, và $p(0) = -2$. Các dấu: $-$ trên $(-\infty, -2)$, $+$ trên $(-2, -1)$, $-$ trên $(-1, 1)$, $+$ trên $(1, \infty)$. Vậy $p(x) \le 0$ khi và chỉ khi $x \le -2$ hoặc $-1 \le x \le 1$.
:::

::: solution exr:pgr-sketch-quartic
(a) $p(x) = x^2 (x^2 - 4x + 4) = x^2 (x - 2)^2 = \big(x(x - 2)\big)^2 \ge 0$. Các nghiệm 0 và 2 là nghiệm kép, và đồ thị tiếp xúc với trục tại cả hai điểm.

(b) $(x - 1)^2 (x^2 - 2x - 1) = \big((x^2 - 2x) + 1\big)\big((x^2 - 2x) - 1\big) = (x^2 - 2x)^2 - 1 = p(x) - 1$. Vậy 1 là một nghiệm kép của $p(x) - 1$. Gần $x = 1$ nhân tử $x^2 - 2x - 1$ gần bằng $-2$, nên nó âm, và $p(x) - 1 \le 0$. Theo @prop:pgr-level-touch, đường thẳng $y = 1$ tiếp xúc với đồ thị tại $(1, 1)$ từ phía trên: điểm này là một đỉnh nằm giữa hai đáy.

(c) Đồ thị có hình chữ W, đối xứng qua đường thẳng $x = 1$. Nó tiếp xúc với trục tại $(0, 0)$ và $(2, 0)$, có đỉnh $(1, 1)$, và hướng lên ở cả hai đầu.
:::

::: solution exr:pgr-division
$p(x) = x^2 (x^3 - 3x^2 + 3x - 1)$, và nhân tử thứ hai bằng $-1$ tại 0. Vậy 0 có bội 2. Chia $x^3 - 3x^2 + 3x - 1$ cho $x - 1$: các hệ số $1, -3, 3, -1$ cho $1, -2, 1$ với số dư 0. Chia $x^2 - 2x + 1$ cho $x - 1$: $1, -1$ với số dư 0. Chia $x - 1$ cho $x - 1$: thương 1, số dư 0. Thương 1 khác 0 tại 1, nên 1 có bội 3, và $p(x) = x^2 (x - 1)^3$.
:::

::: solution exr:pgr-find
(a) $p(x) = c(x + 3) x (x - 2)$ và $p(1) = c \cdot 4 \cdot 1 \cdot (-1) = -4c = -8$. Vậy $c = 2$ và $p(x) = 2x(x + 3)(x - 2)$.

(b) Hai điểm tiếp xúc dùng hết bậc 4: $p(x) = c(x - 1)^2 (x + 2)^2$, và $p(0) = 4c = 12$. Vậy $p(x) = 3(x - 1)^2 (x + 2)^2$.

(c) $p(x) = c x^3 (x - 1)(x + 1)$, và $p(2) = c \cdot 8 \cdot 1 \cdot 3 = 24c = 6$. Vậy $p(x) = \frac14 x^3 (x^2 - 1)$.
:::

::: solution exr:pgr-inequality
(a) Các dấu là $-$, $+$, $-$, $+$ trên $(-\infty, 1)$, $(1, 2)$, $(2, 3)$, $(3, \infty)$. Tính cả các nghiệm: $1 \le x \le 2$ hoặc $x \ge 3$.

(b) $x^3 - 4x = x(x - 2)(x + 2) < 0$. Các dấu là $-$, $+$, $-$, $+$ trên $(-\infty, -2)$, $(-2, 0)$, $(0, 2)$, $(2, \infty)$. Vậy $x < -2$ hoặc $0 < x < 2$.

(c) $(x - 3)^2 > 0$ với $x \ne 3$, nên tích dương khi và chỉ khi $x > -1$ và $x \ne 3$.
:::

::: solution exr:pgr-three-roots
(a) Các giá trị là $-1$, 3, 1, $-1$ và 3. Dấu đổi giữa $-2$ và $-1$, giữa 0 và 1, và giữa 1 và 2. Theo @thm:pgr-ivt có một nghiệm trong mỗi khoảng trong ba khoảng này.

(b) Một đa thức bậc ba có không quá 3 nghiệm (@thm:rft-at-most-n). Theo @thm:rrt-rational-root các nghiệm hữu tỉ khả dĩ duy nhất là $\pm 1$, và $p(1) = -1$ và $p(-1) = 3$. Vậy không nghiệm nào là số hữu tỉ.
:::

::: solution exr:pgr-level
(a) $p(x) - 2 = x^3 - 3x - 2 = (x + 1)^2 (x - 2)$ và $p(x) + 2 = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$.

(b) Với $x \le 2$, $(x + 1)^2 \ge 0$ và $x - 2 \le 0$, nên $p(x) - 2 \le 0$. Với $x \ge -2$, $(x - 1)^2 \ge 0$ và $x + 2 \ge 0$, nên $p(x) + 2 \ge 0$. Đỉnh là $(-1, 2)$ và đáy là $(1, -2)$. Chúng không phải là điểm cao nhất và điểm thấp nhất của toàn bộ đồ thị, vì $p(x) \to \pm\infty$ ở hai đầu.

(c) Đồ thị lẻ. Nó cắt trục tại 0 và $\pm\sqrt3$, tiếp xúc với $y = 2$ tại $(-1, 2)$ và gặp lại đường này tại $(2, 2)$, và tiếp xúc với $y = -2$ tại $(1, -2)$ và gặp lại đường này tại $(-2, -2)$.
:::

::: solution exr:pgr-square-box
(a) Đáy là một hình vuông cạnh $12 - 2x$ và chiều cao là $x$, nên $V(x) = x(12 - 2x)^2$ với $0 < x < 6$.

(b) $V(x) = 4x(x - 6)^2$. Nghiệm 0 là nghiệm đơn (cắt) và 6 là nghiệm kép (tiếp xúc). Hạng tử cao nhất $4x^3$ cho: đầu trái hướng xuống, đầu phải hướng lên. Các dấu: $-$ trên $(-\infty, 0)$, $+$ trên $(0, 6)$ và trên $(6, \infty)$.

(c) $4(x - 2)^2 (x - 8) = 4(x^3 - 12x^2 + 36x - 32) = 4x^3 - 48x^2 + 144x - 128 = V(x) - 128$. Với $0 < x < 6$, $(x - 2)^2 \ge 0$ và $x - 8 < 0$, nên $V(x) \le 128$, và dấu bằng chỉ xảy ra tại $x = 2$. Thể tích lớn nhất là 128 cm³, với vết cắt $x = 2$ cm.
:::

::: solution exr:pgr-bound
Gợi ý. Nếu $C = 0$, thì $p = a_n x^n$ và nghiệm duy nhất là 0. Nếu không, cho $|x| \ge 1 + C$. Khi đó $|a_{n - 1} x^{n - 1} + \dots + a_0| \le |a_n| C (|x|^{n - 1} + \dots + 1) = |a_n| C \frac{|x|^n - 1}{|x| - 1} < |a_n| \, |x|^n$, vì $|x| - 1 \ge C$. Vậy $p(x) \ne 0$. Với $x^5 - 10x + 3$, $C = 10$, và mọi nghiệm thực nằm trong $(-11, 11)$.
:::

::: solution exr:pgr-even-two
Gợi ý. Theo @thm:pgr-ends, $p(x) \to \infty$ ở cả hai đầu. Chọn $b > 0$ với $p(b) > 0$ và $a < 0$ với $p(a) > 0$, rồi dùng @thm:pgr-ivt trên $[0, b]$ và trên $[a, 0]$. Ví dụ: $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$.
:::

::: solution exr:pgr-shift
Gợi ý. (a) $p(x) = (x - a)^k q(x)$ với $q(a) \ne 0$ cũng chính là $p(a + t) = t^k q(a + t)$, và hạng tử tự do của $q(a + t)$ là $q(a) = c_k$. (b) $x^4 - 4x^3 + 6x^2 - 4x + 1 = (x - 1)^4$, nên $p(1 + t) = t^4$: bội 4. $x^3 + 3x^2 + 3x + 1 = (x + 1)^3$: bội 3.
:::

::: solution exr:pgr-count-solutions
Gợi ý. (a) $p(x) + 1 = (x^2 - 1)^2$, nên giá trị nhỏ nhất là $-1$, tại $x = \pm 1$. (b) Đặt $u = x^2 \ge 0$ và giải $u^2 - 2u = k$: $u = 1 \pm \sqrt{1 + k}$. Đếm các giá trị $u \ge 0$ và các căn bậc hai của chúng. Không có nghiệm khi $k < -1$, hai nghiệm khi $k = -1$, bốn nghiệm khi $-1 < k < 0$, ba nghiệm khi $k = 0$, hai nghiệm khi $k > 0$.
:::

::: solution exr:pgr-odd-cubic
Gợi ý. (a) $p(-x) = -p(x)$. Khi $b < 0$ các nghiệm là 0 và $\pm\sqrt{-b}$; khi $b \ge 0$ chỉ có 0, vì $x^2 + b > 0$ với $x \ne 0$. (b) Đặt $s = \sqrt{-b/3}$, khi đó $b = -3s^2$. Ta có $p(x) - 2s^3 = (x + s)^2 (x - 2s)$, biểu thức này không dương khi $x \le 2s$.
:::

::: solution exr:pgr-parity
Gợi ý. (a) Trong tích, mỗi nhân tử bậc hai có bậc 2 và không có nghiệm thực. Vậy bậc $n$ bằng số nghiệm thực đếm kể cả bội cộng với một số chẵn. (b) Nếu $n$ lẻ, số nghiệm thực là số lẻ, nên ít nhất là 1. (c) Các bội $k_1$ và $k_2$ có tổng lẻ và không quá 5, và phần còn lại là một nhân tử bậc hai hoặc không có. Ví dụ: $(x - 1)(x - 2)^2 (x^2 + 1)$ và $(x - 1)^2 (x - 2)^3$.
:::
