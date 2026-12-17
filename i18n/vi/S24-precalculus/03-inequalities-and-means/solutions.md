---
title: "Lời giải"
source: content/S24-precalculus/03-inequalities-and-means/solutions.md
source_hash: "e0c38af2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ieq-rules
1. Cộng lại cho $2 < x + y < 6$. Từ $-1 < x < 2$ ta được $-2 < -x < 1$, nên $1 < y - x < 5$. Từ $-2 < 2x < 4$ và $-4 < -y < -3$ ta được $-6 < 2x - y < 1$.
2. Cả hai số đều dương, nên so sánh bình phương của chúng: $\left(\sqrt{5} + \sqrt{7}\right)^2 = 12 + 2\sqrt{35}$ và $\left(\sqrt{3} + 3\right)^2 = 12 + 6\sqrt{3} = 12 + 2\sqrt{27}$. Vì $35 > 27$ nên $\sqrt{35} > \sqrt{27}$, và $\sqrt{5} + \sqrt{7}$ lớn hơn.
3. $\frac{3}{x - 1} - 1 = \frac{4 - x}{x - 1} > 0$. Tử số bằng 0 tại 4 và mẫu số bằng 0 tại 1. Phân thức dương đúng khi $1 < x < 4$.
4. Sai: $-3 < 1$, nhưng $9 > 1$. Khẳng định đúng khi $0 \le a < b$, theo @prop:ieq-squares.
:::

::: answer chk:ieq-absolute
1. $-7 < 3x + 2 < 7$ cho $-9 < 3x < 5$, nên $-3 < x < \frac{5}{3}$. Đây là khoảng mở từ $-3$ đến $\frac{5}{3}$.
2. Tâm là trung điểm 3 và bán kính là một nửa độ dài 14, nên khoảng là $|x - 3| \le 7$.
3. $x - 2 \le -5$ hoặc $x - 2 \ge 5$, nên $x \le -3$ hoặc $x \ge 7$.
4. Cả hai vế đều không âm, nên bình phương: $x^2 - 8x + 16 \le x^2$, tức là $x \ge 2$. Nói bằng lời, $x$ gần 4 ít nhất cũng bằng gần 0.
:::

::: answer chk:ieq-triangle
1. Với $a = 1$ và $b = -1$: $|a + b| = 0 < 2$. Với $a = 2$ và $b = 3$: $|a + b| = 5 = |a| + |b|$.
2. $|x^2 - 9| = |x - 3|\,|x + 3|$, và $|x + 3| \le |x - 3| + 6 < 6.01$. Vậy $|x^2 - 9| < 0.01 \cdot 6.01 = 0.0601$.
3. Theo bất đẳng thức tam giác, $|x^2 + x - 1| \le |x|^2 + |x| + 1 \le 4 + 2 + 1 = 7$.
4. Theo @cor:ieq-reverse, $\big||x| - 5\big| \le |x - 5| < 1$, nên $|x| - 5 > -1$, và $|x| > 4$.
:::

::: answer chk:ieq-am-gm
1. Với 2 và 18: trung bình cộng là 10 và trung bình nhân là $\sqrt{36} = 6$. Với 3, 9 và 27: trung bình cộng là 13 và trung bình nhân là $\sqrt[3]{729} = 9$.
2. $a^2 + b^2 - 2ab = (a - b)^2 \ge 0$.
3. Trung bình điều hòa của 10 và 30: $\frac{2 \cdot 10 \cdot 30}{40} = 15$ km/h.
4. Theo @thm:ieq-mean-three, tích không vượt quá $\left(\frac{12}{3}\right)^3 = 64$, đạt được với $4, 4, 4$.
:::

::: answer chk:ieq-optimize
1. Theo @prop:ieq-fixed, tích không vượt quá $\frac{14^2}{4} = 49$, đạt được với $7$ và $7$.
2. $4x + \frac{9}{x} \ge 2\sqrt{36} = 12$, với dấu bằng khi $4x = \frac{9}{x}$, tức là $x = \frac{3}{2}$.
3. Gọi hai cạnh vuông góc với bờ sông là $x$ và cạnh dọc theo sông là $y$, với $xy = 800$. Hàng rào $2x + y \ge 2\sqrt{2xy} = 2\sqrt{1600} = 80$. Dấu bằng cần $2x = y$, nên $x = 20$ và $y = 40$. Hàng rào ngắn nhất là 80 m.
4. Tách: $x + \frac{4}{x^2} = \frac{x}{2} + \frac{x}{2} + \frac{4}{x^2} \ge 3\sqrt[3]{\frac{x^2}{4} \cdot \frac{4}{x^2}} = 3$. Dấu bằng cần $\frac{x}{2} = \frac{4}{x^2}$, nên $x = 2$. Giá trị nhỏ nhất là 3.
:::

## Bài tập

::: solution exr:ieq-bounds
$-1 < x + y < 7$. Từ $-3 < -y < 2$: $-2 < x - y < 6$. Từ $3 < 3x < 12$ và $-6 < -2y < 4$: $-3 < 3x - 2y < 16$.
:::

::: solution exr:ieq-compare-roots
Để ý $\sqrt{3} + \sqrt{12} = 3\sqrt{3}$, có bình phương bằng 27. Còn $\left(\sqrt{6} + \sqrt{8}\right)^2 = 14 + 2\sqrt{48} = 14 + 8\sqrt{3}$. So sánh $8\sqrt{3}$ với 13: các bình phương là 192 và 169. Vậy $8\sqrt{3} > 13$, $14 + 8\sqrt{3} > 27$, và $\sqrt{6} + \sqrt{8}$ lớn hơn.
:::

::: solution exr:ieq-abs-solve
(a) $1 < x < 7$. (b) $-1 \le 5 - 2x \le 1$ cho $2 \le x \le 3$. (c) $x \le -6$ hoặc $x \ge 2$. (d) $x < -2$ hoặc $x > 2$.
:::

::: solution exr:ieq-intervals
(a) $|x - 5| < 4$. (b) $|x + 4| < 3$. (c) $|x - 1| < 0.02$.
:::

::: solution exr:ieq-means-compute
Trung bình điều hòa là $\frac{2 \cdot 16}{10} = 3.2$, trung bình nhân $\sqrt{16} = 4$, trung bình cộng 5, và trung bình bậc hai $\sqrt{34} \approx 5.83$. Chúng tăng dần theo thứ tự này.
:::

::: solution exr:ieq-fraction
$\frac{x + 1}{x - 2} - 2 = \frac{5 - x}{x - 2} \le 0$. Tử số bằng 0 tại 5 và mẫu số bằng 0 tại 2. Với $x < 2$ phân thức âm, với $2 < x < 5$ dương, và với $x > 5$ âm. Nó bằng 0 tại $x = 5$. Đáp số là $x < 2$ hoặc $x \ge 5$.
:::

::: solution exr:ieq-two-abs
Bình phương: $4x^2 - 4x + 1 < x^2 + 8x + 16$, tức là $3x^2 - 12x - 15 < 0$, hay $(x - 5)(x + 1) < 0$. Đáp số là $-1 < x < 5$.
:::

::: solution exr:ieq-sum-abs
Với $0 \le x \le 4$ tổng bằng 4. Với $x < 0$ nó bằng $4 - 2x \le 10$, nên $x \ge -3$. Với $x > 4$ nó bằng $2x - 4 \le 10$, nên $x \le 7$. Đáp số là $-3 \le x \le 7$. Theo @cor:ieq-distances, $|0 - 4| \le |0 - x| + |x - 4|$, nên tổng luôn ít nhất bằng 4, và không bao giờ nhỏ hơn 4.
:::

::: solution exr:ieq-triangle-three
(a) Đúng khi $a$, $b$ và $c$ đều $\ge 0$ hoặc đều $\le 0$. Nếu vậy, khẳng định là hiển nhiên. Nếu hai trong số chúng, chẳng hạn $a$ và $b$, trái dấu, thì $|a + b + c| \le |a + b| + |c| < |a| + |b| + |c|$ theo @thm:ieq-triangle. (b) $|2x^2 - 3x + 5| \le 2 \cdot 9 + 3 \cdot 3 + 5 = 32$.
:::

::: solution exr:ieq-close-cube
Từ $|x - 1| < 0.05$ ta được $|x| < 1.05$. Khi đó $|x^2 + x + 1| \le 1.05^2 + 1.05 + 1 = 3.1525$. Vậy $|x^3 - 1| < 0.05 \cdot 3.1525 \approx 0.158 < 0.16$.
:::

::: solution exr:ieq-min-sum
(a) $9x + \frac{1}{x} \ge 2\sqrt{9} = 6$, với dấu bằng khi $9x = \frac{1}{x}$, tại $x = \frac{1}{3}$. (b) Các thừa số $x$ và $8 - x$ có tổng bằng 8, nên tích không vượt quá 16, đạt được tại $x = 4$.
:::

::: solution exr:ieq-fence-river
Gọi hai cạnh vuông góc với bờ sông là $x$ và cạnh dọc theo sông là $y$, với $2x + y = 120$. Diện tích là $xy = \frac{1}{2}(2x)y \le \frac{1}{2} \cdot \frac{120^2}{4} = 1800$ m$^2$, theo @prop:ieq-fixed. Dấu bằng cần $2x = y = 60$, nên cánh đồng có kích thước 30 m nhân 60 m.
:::

::: hint exr:ieq-reciprocal-sum
Dùng bất đẳng thức giữa các trung bình cho mỗi thừa số, rồi nhân hai kết quả với nhau.
:::

::: solution exr:ieq-reciprocal-sum
Theo @thm:ieq-mean, $a + b \ge 2\sqrt{ab}$ và $\frac{1}{a} + \frac{1}{b} \ge \frac{2}{\sqrt{ab}}$. Cả hai vế đều dương, nên tích ít nhất bằng $4$. Với ba số, @thm:ieq-mean-three cho $a + b + c \ge 3\sqrt[3]{abc}$ và $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{3}{\sqrt[3]{abc}}$, và tích ít nhất bằng 9. Dấu bằng xảy ra đúng khi các số bằng nhau.
:::

::: hint exr:ieq-delta
Bắt đầu với $d \le 1$, để $|x + 3| < 7$, như trong @ex:ieq-bound-square.
:::

::: solution exr:ieq-delta
Lấy $d = 0.001$. Nếu $|x - 3| < 0.001$ thì $|x + 3| \le |x - 3| + 6 < 6.001$, và $|x^2 - 9| < 0.001 \cdot 6.001 < 0.01$. Với một mục tiêu $t$, lấy $d$ là số nhỏ hơn trong hai số 1 và $\frac{t}{7}$. Khi đó $|x + 3| < 7$ và $|x^2 - 9| < 7d \le t$.
:::

::: hint exr:ieq-least-box
Với cạnh đáy $x$ và chiều cao $h$, tấm bìa có diện tích $x^2 + 4xh$, và $h = \frac{32}{x^2}$. Tách số hạng thứ hai thành hai nửa bằng nhau.
:::

::: solution exr:ieq-least-box
Diện tích là $S = x^2 + \frac{128}{x} = x^2 + \frac{64}{x} + \frac{64}{x} \ge 3\sqrt[3]{64^2} = 3 \cdot 16 = 48$. Dấu bằng cần $x^2 = \frac{64}{x}$, nên $x = 4$ và $h = 2$. Chiếc hộp có kích thước 4 cm nhân 4 cm nhân 2 cm, và tốn 48 cm$^2$ bìa.
:::

::: hint exr:ieq-reciprocal-close
Viết $\frac{1}{x} - \frac{1}{2}$ thành một phân thức, và tìm một cận dưới cho $x$.
:::

::: solution exr:ieq-reciprocal-close
Từ $|x - 2| < 1$ ta được $1 < x < 3$, nên $2x > 2$. Vì $|x - 2| > 0$, chia nó cho $2x$ thay vì cho 2 sẽ làm nó nhỏ đi:
$$ \left|\frac{1}{x} - \frac{1}{2}\right| = \frac{|2 - x|}{2x} < \frac{|x - 2|}{2}. $$
Nếu không có điều kiện $|x - 2| > 0$ thì bất đẳng thức sai tại $x = 2$, nơi cả hai vế đều bằng 0.
:::

::: hint exr:ieq-cauchy-five
Với tám số, chia chúng thành hai nhóm bốn số. Với năm số $a, \ldots, e$ có trung bình cộng $m$, dùng tám số $a, b, c, d, e, m, m, m$.
:::

::: solution exr:ieq-cauchy-five
Với tám số, trung bình cộng bằng trung bình cộng của các trung bình cộng của hai nhóm bốn số. Theo @prop:ieq-mean-four và @thm:ieq-mean,
$$ \frac{a_1 + \cdots + a_8}{8} \ge \frac{1}{2}\left(\sqrt[4]{a_1 \cdots a_4} + \sqrt[4]{a_5 \cdots a_8}\right) \ge \sqrt[8]{a_1 \cdots a_8}. $$
Bây giờ gọi $m$ là trung bình cộng của $a$, $b$, $c$, $d$ và $e$, và cho $m > 0$ (nếu $m = 0$ thì cả năm số đều bằng 0). Tám số $a, b, c, d, e, m, m, m$ có trung bình cộng $\frac{5m + 3m}{8} = m$. Vậy $abcde\, m^3 \le m^8$, và $abcde \le m^5$. Dấu bằng xảy ra đúng khi mọi số đều bằng nhau.
:::

::: hint exr:ieq-two-products
Khai triển hai vế rồi trừ cho nhau. Hiệu là một bình phương.
:::

::: solution exr:ieq-two-products
$(a^2 + b^2)(c^2 + d^2) - (ac + bd)^2 = a^2 d^2 - 2abcd + b^2 c^2 = (ad - bc)^2 \ge 0$. Dấu bằng xảy ra đúng khi $ad = bc$. Với $c = d = 1$ ta được $(a + b)^2 \le 2(a^2 + b^2)$. Với $a$ và $b$ dương, chia cho 4 rồi lấy căn bậc hai: $\frac{a + b}{2} \le \sqrt{\frac{a^2 + b^2}{2}}$.
:::
