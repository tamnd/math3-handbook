---
title: Lời giải
source: content/N1-calculus/14-function-series/solutions.md
source_hash: "843c743c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fs-pointwise
1. Tại $x = 0$, mọi $f_n(0) = 0$. Với $x > 0$, $f_n(x) = 1 - \dfrac{1}{1 + nx}$ và $1/(1 + nx) \le 1/(nx) \to 0$, nên $f_n(x) \to 1$. Giới hạn bằng 0 tại 0 và bằng 1 với $x > 0$. Nó không liên tục tại 0.
2. Tại $x = 0$, giới hạn bằng 1. Với $x \ne 0$, $0 < 1/(1 + nx^2) < 1/(nx^2) \to 0$, nên giới hạn bằng 0.
3. Lấy các hàm lều của @fig:fs-moving-bump với chiều cao $2n^2$: $f_n$ là hàm lều trên $[0, 1/n]$ có đỉnh cao $2n^2$ tại $1/(2n)$, và $f_n = 0$ trên $[1/n, 1]$. Khi đó $f_n(0) = 0$, và với $x > 0$ ta có $f_n(x) = 0$ ngay khi $1/n \le x$. Diện tích tam giác là $\tfrac12 \cdot \tfrac1n \cdot 2n^2 = n$.
:::

::: answer chk:fs-uniform
1. Với $x \in [0, 1]$, $x - x^2 = \tfrac14 - (x - \tfrac12)^2 \in [0, \tfrac14]$, và giá trị $\tfrac14$ đạt được tại $x = \tfrac12$. Vậy $\lVert x - x^2 \rVert_{[0, 1]} = \tfrac14$.
2. Có. Với $x \ge 0$, $0 \le \dfrac{x}{1 + nx} \le \dfrac{x}{nx} = \dfrac1n$ khi $x > 0$, và giá trị bằng 0 tại $x = 0$. Vậy $\lVert f_n \rVert_{[0, \infty)} \le 1/n \to 0$.
3. Trên $\mathbb{R}$ thì không: $f_n(n) = 1$, nên $\lVert f_n \rVert_{\mathbb{R}} \ge 1$ với mọi $n$. Trên $[-5, 5]$ thì có: $\lVert f_n \rVert_{[-5, 5]} = 5/n \to 0$.
:::

::: answer chk:fs-continuity
1. Không. Các hàm liên tục trên $[0, 1]$, nên giới hạn đều của chúng liên tục theo @thm:uniform-limit-continuous, còn hàm bậc thang này không liên tục tại $\tfrac12$.
2. Không. Giới hạn điểm bằng 0 trên $[0, 1)$ và bằng $\tfrac12$ tại 1. Nó không liên tục tại 1, nên theo @cor:fs-jump-not-uniform, sự hội tụ không đều.
3. Các hàm $x/n$ và giới hạn 0 liên tục trên $[0, 1]$, và $x/(n+1) \le x/n$ với $x \ge 0$, nên dãy giảm tại mỗi điểm. @prop:fs-dini cho sự hội tụ đều. Tính trực tiếp, $\lVert f_n \rVert_{[0, 1]} = 1/n$, đạt tại $x = 1$.
:::

::: answer chk:fs-integrals-derivatives
1. Với $x \in [0, \tfrac12]$,
$$ 0 \le x - \frac{x}{1 + x^n} = \frac{x^{n+1}}{1 + x^n} \le x^{n+1} \le 2^{-n-1} , $$
nên sự hội tụ là đều. Theo @thm:uniform-limit-integral, các tích phân dần tới $\int_0^{1/2} x\,dx = \tfrac18$.
2. Có, $\lVert x^n/n \rVert_{[0, 1]} = 1/n \to 0$. Các đạo hàm là $f_n'(x) = x^{n-1}$. Chúng dần tới 0 trên $[0, 1)$ và tới 1 tại $x = 1$, nên giới hạn không liên tục, và sự hội tụ của $f_n'$ không đều (@cor:fs-jump-not-uniform).
3. Ta dùng nó để định nghĩa $f(c)$, điểm xuất phát của $f(x) = f(c) + \int_c^x g$. Thiếu giả thiết này, các đạo hàm không kiểm soát được độ cao. Các hàm hằng $f_n = n$ có $f_n' = 0$, dần tới 0 đều, nhưng $(f_n)$ không có giới hạn tại bất kỳ điểm nào.
:::

::: answer chk:fs-m-test
1. Với mọi $x \in \mathbb{R}$, $0 < \dfrac{1}{k^2 + x^2} \le \dfrac{1}{k^2}$, và $\sum 1/k^2$ hội tụ theo @prop:p-series. Tiêu chuẩn M cho sự hội tụ đều trên $\mathbb{R}$. Mỗi số hạng liên tục, nên tổng liên tục trên mỗi $[a, b]$ theo @cor:fs-termwise, do đó trên $\mathbb{R}$.
2. Với $M_k = 1/k^2$, @eq:fs-m-tail cho cận $\sum_{k > 10} 1/k^2$. Vì $\dfrac{1}{k^2} < \dfrac{1}{k - 1} - \dfrac1k$, tổng này được chặn bởi một tổng rút gọn, và nhỏ hơn $\tfrac{1}{10}$. Vậy $|f(x) - s_{10}(x)| < 0.1$ với mọi $x \in [-1, 1]$.
3. Trên $[-\tfrac12, \tfrac12]$ thì có: $|x^k/k| \le 2^{-k} = M_k$, và $\sum 2^{-k}$ hội tụ. Trên $[-1, 1]$ thì không: $M_k$ nhỏ nhất có thể là $\sup_{[-1, 1]} |x^k/k| = 1/k$, và $\sum 1/k$ phân kỳ. Chuỗi thậm chí phân kỳ tại $x = 1$.
:::

::: answer chk:fs-nowhere-differentiable
1. $T(\tfrac18) = s(\tfrac18) + \tfrac12 s(\tfrac14) + \tfrac14 s(\tfrac12) = \tfrac18 + \tfrac18 + \tfrac18 = \tfrac38$; các số hạng khác bằng 0, vì $2^k/8$ là số nguyên khi $k \ge 3$. Ngoài ra $T(\tfrac34) = s(\tfrac34) + \tfrac12 s(\tfrac32) = \tfrac14 + \tfrac14 = \tfrac12$.
2. Với $x = 0$ ta có $u_n = 0$ và $v_n = 2^{-n}$. Với $k < n$, $s$ có hệ số góc $+1$ trên $[0, 2^{k-n}]$, nên mọi dấu đều là $+1$, và $D_1 = 1$, $D_2 = 2$, $D_3 = 3$. Tính trực tiếp: $T(\tfrac12) = \tfrac12$, $T(\tfrac14) = \tfrac12$ và $T(\tfrac18) = \tfrac38$ cho $D_1 = \tfrac12 / \tfrac12 = 1$, $D_2 = \tfrac12 / \tfrac14 = 2$ và $D_3 = \tfrac38 / \tfrac18 = 3$.
3. Mỗi số hạng $2^{-k}\cos(3^k \pi x)$ liên tục, và $|2^{-k}\cos(3^k \pi x)| \le 2^{-k} = M_k$ với $\sum M_k = 2$. Theo @cor:fs-termwise, tổng liên tục trên mỗi $[a, b]$, do đó trên $\mathbb{R}$.
:::

::: answer chk:fs-approximation
1. Với $n = 2$, các giá trị $f(0), f(\tfrac12), f(1)$ là $\tfrac12, 0, \tfrac12$, và các trọng số tại $x = \tfrac12$ là $\tfrac14, \tfrac12, \tfrac14$. Vậy $B_2 f(\tfrac12) = \tfrac18 + 0 + \tfrac18 = \tfrac14$. Với $n = 3$, các giá trị là $\tfrac12, \tfrac16, \tfrac16, \tfrac12$, và các trọng số là $\tfrac18, \tfrac38, \tfrac38, \tfrac18$. Vậy $B_3 f(\tfrac12) = \tfrac{1}{16} + \tfrac{1}{16} + \tfrac{1}{16} + \tfrac{1}{16} = \tfrac14$.
2. Vòng 1 cho $c = (\tfrac12 \cdot \tfrac12 + \tfrac12 \cdot 0, \tfrac12 \cdot 0 + \tfrac12 \cdot \tfrac12) = (\tfrac14, \tfrac14)$. Vòng 2 cho $\tfrac12 \cdot \tfrac14 + \tfrac12 \cdot \tfrac14 = \tfrac14$. Kết quả này khớp với mục 1.
3. $B_n f = 3 B_n 1 - 2 B_n x = 3 - 2x$, theo hai tổng đầu của @eq:fs-moments. Đa thức Bernstein giữ nguyên các hàm tuyến tính.
:::

## Bài tập

::: solution exr:fs-decide
1. Giới hạn là 0, và $\lVert x^2/n \rVert_{[0, 2]} = 4/n \to 0$, nên sự hội tụ là đều.
2. Trên $[0, 1]$, giới hạn bằng 1 tại $x = 0$ và bằng 0 với $x > 0$, vì $1/(1 + nx) \le 1/(nx)$. Giới hạn không liên tục, nên sự hội tụ không đều (@cor:fs-jump-not-uniform); chẳng hạn $f_n(1/n) = \tfrac12$. Trên $[1, 2]$, giới hạn là 0, và $0 < f_n(x) \le 1/(1 + n)$, nên sự hội tụ là đều.
3. $f_n(x) = x^n(1 - x)$. Tại $x = 1$, hàm bằng 0, và với $0 \le x < 1$, nó dần tới 0 theo @prop:geometric-sequence-limit. Đạo hàm $f_n'(x) = x^{n-1}\big(n - (n+1)x\big)$ dương trước $x = n/(n+1)$ và âm sau điểm đó, nên
$$ \lVert f_n \rVert_{[0, 1]} = f_n\Big(\frac{n}{n+1}\Big) = \Big(\frac{n}{n+1}\Big)^n \frac{1}{n+1} \le \frac{1}{n+1} , $$
và sự hội tụ là đều.
4. Giới hạn bằng 0 tại mỗi điểm, nhưng $f_n(n) = 1$, nên $\lVert f_n \rVert_{\mathbb{R}} \ge 1$, và sự hội tụ không đều.
:::

::: solution exr:fs-norms
1. Đặt $g(x) = x - x^3$. Khi đó $g'(x) = 1 - 3x^2$, dương trên $[0, 1/\sqrt3)$ và âm trên $(1/\sqrt3, 1]$, và $g \ge 0$ trên $[0, 1]$. Vậy giá trị lớn nhất là $g(1/\sqrt 3) = \dfrac{1}{\sqrt3} - \dfrac{1}{3\sqrt3} = \dfrac{2}{3\sqrt3} = \dfrac{2\sqrt3}{9} \approx 0.385$.
2. $0 < 1/(1 + x^2) \le 1$, với giá trị 1 tại $x = 0$. Chuẩn bằng 1.
3. Với $x \in [-1, 1]$, $|x^2 - x| \le x^2 + |x| \le 2$, và giá trị tại $x = -1$ bằng 2. Chuẩn bằng 2.
:::

::: solution exr:fs-two-limits
1. Với $m$ cố định, $m/(m + n) \to 0$ khi $n \to \infty$, nên giới hạn lặp thứ nhất bằng 0. Với $n$ cố định, $m/(m + n) = 1/(1 + n/m) \to 1$ khi $m \to \infty$, nên giới hạn lặp thứ hai bằng 1.
2. Mỗi $f_n$ liên tục tại 0 với $f_n(0) = 0$, nên $\lim_{x \to 0^+} f_n(x) = 0$, và giới hạn lặp thứ nhất bằng 0. Với $x > 0$, giới hạn theo $n$ bằng 1 (@chk:fs-pointwise), nên giới hạn lặp thứ hai bằng 1. Sự hội tụ trên $(0, 1]$ không đều. Nếu $\lVert f_n - 1 \rVert_{(0, 1]} < \tfrac12$ với một $n$ nào đó, thì $f_n(x) > \tfrac12$ với mọi $x \in (0, 1]$, và do đó $\lim_{x \to 0^+} f_n(x) \ge \tfrac12$, điều này sai. Tính trực tiếp, $f_n(1/n) = \tfrac12$.
:::

::: solution exr:fs-tent-heights
1. $G_n(0) = 0$. Với $x > 0$, $G_n(x) = 0$ ngay khi $1/n \le x$. Vậy $G_n \to 0$ tại mỗi điểm. Diện tích tam giác là $\int_0^1 G_n = \tfrac12 \cdot \tfrac1n \cdot c_n = \dfrac{c_n}{2n}$, và $\lVert G_n \rVert_{[0, 1]} = c_n$.
2. Các tích phân dần tới 0 khi và chỉ khi $c_n/n \to 0$. Sự hội tụ là đều khi và chỉ khi $c_n \to 0$. Với $c_n = \sqrt n$, các tích phân bằng $1/(2\sqrt n) \to 0$, trong khi $\lVert G_n \rVert = \sqrt n \to \infty$. Vậy tích phân của giới hạn có thể bằng giới hạn của các tích phân mà không cần hội tụ đều: @thm:uniform-limit-integral cho một điều kiện đủ, không phải điều kiện cần.
:::

::: solution exr:fs-m-test-apply
1. $|x^k/k^3| \le 1/k^3 = M_k$ trên $[-1, 1]$, và $\sum 1/k^3$ hội tụ (@prop:p-series). Với $k \ge 2$,
$$ \frac12 \left( \frac{1}{(k-1)k} - \frac{1}{k(k+1)} \right) = \frac12 \cdot \frac{(k + 1) - (k - 1)}{(k-1)k(k+1)} = \frac{1}{k(k^2 - 1)} > \frac{1}{k^3} . $$
Tổng theo $k > n$ là một tổng rút gọn, nên $\sum_{k > n} 1/k^3 < \dfrac{1}{2n(n+1)} < \dfrac{1}{2n^2}$, và @eq:fs-m-tail cho $|f(x) - s_n(x)| < 1/(2n^2)$ trên $[-1, 1]$.
2. $|(x/2)^k| \le 2^{-k} = M_k$, và $\sum_{k > n} 2^{-k} = 2^{-n}$. Sai số không vượt quá $2^{-n}$.
3. $\left| \dfrac{x^k}{k\,3^k} \right| \le \dfrac{2^k}{k\,3^k} \le \left(\tfrac23\right)^k = M_k$ trên $[-2, 2]$, và $\sum_{k > n} (\tfrac23)^k = 2 (\tfrac23)^n$ theo @prop:ser-geometric. Sai số không vượt quá $2(\tfrac23)^n$.
:::

::: solution exr:fs-sum-product
1. Với $x \in D$, $|(f_n + g_n)(x) - (f + g)(x)| \le |f_n(x) - f(x)| + |g_n(x) - g(x)|$, nên @prop:fs-norm-rules cho $\lVert (f_n + g_n) - (f + g) \rVert_D \le \lVert f_n - f \rVert_D + \lVert g_n - g \rVert_D \to 0$.
2. $f_n \to x$ đều, vì $\lVert f_n - x \rVert_{\mathbb{R}} = 1/n$. Nhưng $f_n(x)g_n(x) - x^2 = 2x/n + 1/n^2$, bằng $2 + 1/n^2$ tại $x = n$. Vậy $\lVert f_n g_n - x^2 \rVert_{\mathbb{R}} \ge 2$ với mọi $n$.
3. Viết $f_n g_n - fg = f_n(g_n - g) + (f_n - f) g$. Có một $N$ sao cho $\lVert f_n - f \rVert_D \le 1$ với $n \ge N$, và khi đó $|f_n(x)| \le \lVert f \rVert_D + 1$. Vậy với $n \ge N$,
$$ \lVert f_n g_n - fg \rVert_D \le (\lVert f \rVert_D + 1)\,\lVert g_n - g \rVert_D + \lVert g \rVert_D\,\lVert f_n - f \rVert_D \to 0 . $$
:::

::: solution exr:fs-dini-apply
1. $f_n(x) = 1 - \dfrac{1}{1 + nx}$, và với $x \ge 0$, $1 + nx \le 1 + (n+1)x$ cho $f_n(x) \le f_{n+1}(x)$. Trên $[1, 2]$, các hàm $f_n$ và giới hạn 1 liên tục, khoảng đóng và bị chặn, và dãy tăng, nên @prop:fs-dini cho sự hội tụ đều.
2. $|f_n(x) - 1| = \dfrac{1}{1 + nx}$ lớn nhất tại $x = 1$, nên $\lVert f_n - 1 \rVert_{[1, 2]} = \dfrac{1}{1 + n}$.
3. Giới hạn trên $[0, 1]$ bằng 0 tại $x = 0$ và bằng 1 với $x > 0$. Nó không liên tục, nên giả thiết “$f$ liên tục” không thỏa mãn. Sự hội tụ trên $[0, 1]$ không đều.
:::

::: solution exr:fs-sqrt-bound
1. Từ $p_2(x) = x - x^2/8$ ta có $p_2(x)^2 = x^2 - x^3/4 + x^4/64$, và
$$ p_3(x) = p_2(x) + \tfrac12\big(x - p_2(x)^2\big) = \tfrac32 x - \tfrac58 x^2 + \tfrac18 x^3 - \tfrac{1}{128} x^4 . $$
Vậy $p_3(1) = \tfrac{192 - 80 + 16 - 1}{128} = \tfrac{127}{128}$.
2. Theo @sec:fs-continuity, $0 \le p_n(x) \le \sqrt x$ và $\sqrt x - p_{n+1}(x) = (\sqrt x - p_n(x))\big(1 - \tfrac12(\sqrt x + p_n(x))\big)$. Vì $p_n(x) \ge 0$, thừa số thứ hai không vượt quá $1 - \tfrac{\sqrt x}{2}$, và không nhỏ hơn $1 - \sqrt x \ge 0$. Vậy $\sqrt x - p_{n+1}(x) \le (\sqrt x - p_n(x))(1 - \tfrac{\sqrt x}2)$, và quy nạp từ $\sqrt x - p_0(x) = \sqrt x$ cho cận cần tìm.
3. Đặt $g(y) = y(1 - y/2)^n$. Khi đó $g'(y) = (1 - y/2)^{n-1}\big(1 - \tfrac{(n+1)y}{2}\big)$, dương với $0 \le y < 2/(n+1)$ và âm với $2/(n+1) < y \le 1$. Vậy $g(y) \le g\big(2/(n+1)\big) = \dfrac{2}{n+1}\Big(\dfrac{n}{n+1}\Big)^n \le \dfrac{2}{n+1}$ trên $[0, 1]$. Với $y = \sqrt x$, phần 2 cho $0 \le \sqrt x - p_n(x) \le 2/(n+1)$.
4. Với $t \in [-1, 1]$, đặt $x = t^2 \in [0, 1]$. Khi đó $\sqrt x = |t|$, nên $\big| |t| - p_n(t^2) \big| = \sqrt x - p_n(x) \le 2/(n+1)$.
:::

::: solution exr:fs-integral-limit
1. $f_n(0) = f_n(1) = 0$. Với $0 < x < 1$, đặt $r = 1 - x^2 \in (0, 1)$. Khi đó $f_n(x) = x \cdot n r^n \to 0$ theo @prop:seq-power-over-exp.
2. Đạo hàm của $F(x) = -\dfrac{n(1 - x^2)^{n+1}}{2(n+1)}$ là $-\dfrac{n(n+1)(1 - x^2)^n(-2x)}{2(n+1)} = nx(1 - x^2)^n$. Vậy $\int_0^1 f_n = F(1) - F(0) = \dfrac{n}{2(n+1)} \to \dfrac12$, trong khi tích phân của giới hạn bằng 0.
3. Định lý cần sự hội tụ đều, và ở đây sự hội tụ không đều: nếu nó đều, các tích phân sẽ dần tới 0. Bất đẳng thức Bernoulli với $h = -1/n^2$ cho $(1 - 1/n^2)^n \ge 1 - 1/n$, nên $f_n(1/n) = (1 - 1/n^2)^n \ge 1 - 1/n \ge \tfrac12$ với $n \ge 2$, và $\lVert f_n \rVert_{[0, 1]} \ge \tfrac12$.
:::

::: solution exr:fs-termwise
1. Nhân với $x$: $\sum_{k \ge 1} k x^k = x/(1 - x)^2$ với $|x| < 1$. Cố định $r < 1$ và xét trên $[-r, r]$. Đặt $u_k(x) = k x^k$, vậy $u_k'(x) = k^2 x^{k-1}$, với $|u_k| \le k r^k$ và $|u_k'| \le k^2 r^{k-1}$. Cả $\sum k r^k$ và $\sum k^2 r^{k-1}$ đều hội tụ theo @thm:ratio-test, vì các tỉ số dần tới $r < 1$. Theo @cor:fs-termwise,
$$ \sum_{k \ge 1} k^2 x^{k-1} = \left( \frac{x}{(1 - x)^2} \right)' = \frac{(1 - x)^2 + 2x(1 - x)}{(1 - x)^4} = \frac{1 + x}{(1 - x)^3} $$
với $|x| \le r$. Mỗi $x$ với $|x| < 1$ đều nằm trong một khoảng như vậy.
2. Tại $x = \tfrac12$: $\sum k/2^k = \tfrac12 \sum k (\tfrac12)^{k-1} = \tfrac12 \cdot 4 = 2$, và $\sum k^2/2^k = \tfrac12 \cdot \dfrac{3/2}{1/8} = \tfrac12 \cdot 12 = 6$.
:::

::: solution exr:fs-takagi-values
1. $s(-y) = s(y)$ và $s(y + m) = s(y)$ với mỗi số nguyên $m$. Vậy $s(2^k(1 - x)) = s(2^k - 2^k x) = s(-2^k x) = s(2^k x)$, với từng số hạng.
2. $T(x/2) = s(x/2) + \sum_{k \ge 1} \dfrac{s(2^{k-1}x)}{2^k} = s(x/2) + \dfrac12 \sum_{j \ge 0} \dfrac{s(2^j x)}{2^j} = s(x/2) + \tfrac12 T(x)$, và $s(x/2) = x/2$ khi $x/2 \in [0, \tfrac12]$.
3. $T(\tfrac16) = \tfrac16 + \tfrac12 T(\tfrac13) = \tfrac16 + \tfrac13 = \tfrac12$. $T(\tfrac38) = \tfrac38 + \tfrac12 T(\tfrac34) = \tfrac38 + \tfrac14 = \tfrac58$. $T(\tfrac23) = T(\tfrac13) = \tfrac23$ theo phần 1.
:::

::: solution exr:fs-one-sided-chords
1. $\left| \dfrac{f(h) - f(0)}{h} \right| = |h \sin(1/h)| \le |h| \to 0$, nên $f'(0) = 0$.
2. $\sin(1/u_n) = \sin(2\pi n + \pi/2) = 1$ và $\sin(1/v_n) = \sin(2\pi n - \pi/2) = -1$.
3. Đặt $a = 2\pi n$. Khi đó $v_n - u_n = \dfrac{\pi}{a^2 - \pi^2/4}$ và $u_n^2 + v_n^2 = \dfrac{(a - \pi/2)^2 + (a + \pi/2)^2}{(a^2 - \pi^2/4)^2} = \dfrac{2a^2 + \pi^2/2}{(a^2 - \pi^2/4)^2}$. Vậy
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} = -\frac{u_n^2 + v_n^2}{v_n - u_n} = -\frac{2a^2 + \pi^2/2}{\pi(a^2 - \pi^2/4)} \to -\frac{2}{\pi} . $$
Không có mâu thuẫn: $0 < u_n < v_n$, nên các dây cung không có hai đầu ở hai phía của 0, và @lem:fs-straddle không áp dụng được.
:::

::: solution exr:fs-bernstein-errors
1. Trên một lưới 1001 điểm, các sai số lớn nhất đạt tại $x = \tfrac12$:

| $n$ | sai số | $1/\sqrt{2\pi n}$ |
|---:|---:|---:|
| 10 | 0.1230469 | 0.1261566 |
| 40 | 0.0626853 | 0.0630783 |
| 160 | 0.0314899 | 0.0315392 |
| 640 | 0.0157634 | 0.0157696 |

Tỉ số giữa các sai số liên tiếp là 1.963, 1.991 và 1.998, nên tăng bậc lên bốn lần thì sai số giảm một nửa.

2. Các sai số là $x(1 - x)/n$, với giá trị lớn nhất $1/(4n)$ tại $x = \tfrac12$: $0.025$, $0.00625$, $0.0015625$ và $0.000390625$. Ở đây tăng bậc lên bốn lần thì sai số giảm bốn lần.
3. Với $\delta = 0.005$, ta có $|f(x) - f(y)| \le |x - y| < 0.005 = \varepsilon/2$ mỗi khi $|x - y| < \delta$. Cận này đòi hỏi $n > M/(\varepsilon\delta^2) = 0.5/(0.01 \cdot 0.000025) = 2\,000\,000$. Phép tính cho thấy $n \ge 1592$ là đủ: sai số tại $\tfrac12$ là $0.0100033$ với $n = 1590$ và $0.0099970$ với $n = 1592$. Cận đúng với mọi hàm liên tục $f$, nên với hàm này nó còn rất xa mới sát.
:::

::: hint exr:fs-integrable-limit
Cho $\varepsilon > 0$, và chọn $n$ với $\lVert f_n - f \rVert < \varepsilon/(3(b - a))$. Trên mỗi đoạn con của một phân hoạch $P$, cận trên đúng và cận dưới đúng của $f$ khác các giá trị tương ứng của $f_n$ không quá $\varepsilon/(3(b - a))$, nên $U(f, P) - L(f, P) \le U(f_n, P) - L(f_n, P) + \tfrac23 \varepsilon$. Chọn $P$ theo $f_n$. Giới hạn của các tích phân khi đó suy ra như trong chứng minh của @thm:uniform-limit-integral.
:::

::: hint exr:fs-derivative-mvt
@thm:mean-value cho $|(f_n - f_m)(x) - (f_n - f_m)(y)| \le |x - y|\,\lVert f_n' - f_m' \rVert$. Với $y = c$, bất đẳng thức này chỉ ra rằng $(f_n)$ là dãy Cauchy đều, nên @prop:uniform-cauchy áp dụng được. Với phần 2, cũng bất đẳng thức đó chỉ ra rằng các tỉ sai phân là dãy Cauchy đều theo $y$. Sau đó tách $\left|\frac{f(y) - f(x)}{y - x} - g(x)\right|$ thành ba số hạng, như trong chứng minh của @thm:uniform-limit-continuous.
:::

::: hint exr:fs-takagi-modulus
Tách @eq:fs-takagi tại $k = m$. Mỗi số hạng với $k < m$ thay đổi không quá $|x - y|$, vì $|s(2^k x) - s(2^k y)| \le 2^k|x - y|$. Mỗi số hạng với $k \ge m$ nằm trong $[0, 2^{-k-1}]$, nên nó thay đổi không quá $2^{-k-1}$, và tổng các lượng này bằng $2^{-m}$. Với phần cuối, dùng $T(2^{-n}) = n\,2^{-n}$, chính là phép tính $D_n$ tại $x = 0$.
:::

::: hint exr:fs-bernstein-lipschitz
Như trong chứng minh của @thm:weierstrass-approximation, $|f(x) - B_n f(x)| \le K \sum_k |x - k/n|\, b_{n,k}(x)$. Với mỗi $h > 0$, $|t| \le \frac12(t^2/h + h)$, vì $(|t| - h)^2 \ge 0$. Dùng tổng thứ ba của @eq:fs-moments, $x(1 - x) \le \tfrac14$, và chọn $h = 1/(2\sqrt n)$. Với $|x - \tfrac12|$, cận là $0.5/\sqrt n$, và các sai số tính được gần với $0.4/\sqrt n$.
:::

::: hint exr:fs-polynomials-on-r
Theo @prop:uniform-cauchy, có một $N$ sao cho $\lVert p_n - p_N \rVert_{\mathbb{R}} \le 1$ với $n \ge N$. Một đa thức bị chặn trên $\mathbb{R}$ là hằng số, vì số hạng bậc cao nhất của nó lấn át khi $|x|$ lớn. Vậy $p_n = p_N + c_n$ với các hằng số $c_n = p_n(0) - p_N(0)$, và các hằng số này hội tụ. Với $|x|$: một đa thức bằng $x$ với mọi $x > 0$ chính là đa thức $x$.
:::

::: hint exr:fs-weierstrass-nowhere
Tính liên tục suy ra từ tiêu chuẩn M với $M_k = a^k$. Với đạo hàm tại $x$, cố định $m$, gọi $\alpha_m$ là số nguyên thỏa $b^m x - \alpha_m \in [-\tfrac12, \tfrac12)$, và so sánh $W$ tại $x$ với $W$ tại $y_m = (\alpha_m \pm 1)/b^m$. Tách tổng tại $k = m$. Các số hạng với $k < m$ thay đổi không quá $\pi a^m b^m/(ab - 1)$ nhân với $|y_m - x|$, theo @thm:mean-value. Với $k \ge m$, vì $b$ lẻ nên $\cos(b^k \pi y_m) = -(-1)^{\alpha_m}$, nên mọi số hạng này cùng dấu, và riêng số hạng đầu tiên trong chúng đã cho ít nhất $\tfrac23 a^m b^m$ nhân với $|y_m - x|$. Điều kiện $ab > 1 + \tfrac{3\pi}{2}$ làm cho phần thứ hai thắng, và các hệ số góc ở hai phía có dấu ngược nhau và tăng không bị chặn [@duboisreymond1875].
:::
