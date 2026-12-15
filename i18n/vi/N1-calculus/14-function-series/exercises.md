---
title: Bài tập
source: content/N1-calculus/14-function-series/exercises.md
source_hash: "741eea9a"
translator: agent
reviewed_by: ""
---

::: exercise exr:fs-decide {level=1}
Tìm giới hạn điểm trên tập đã cho, và xét xem sự hội tụ có đều hay không.

1. $f_n(x) = x^2/n$ trên $[0, 2]$.
2. $f_n(x) = \dfrac{1}{1 + nx}$ trên $[0, 1]$, và trên $[1, 2]$.
3. $f_n(x) = x^n - x^{n+1}$ trên $[0, 1]$.
4. $f_n(x) = x/n$ trên $\mathbb{R}$.
:::

::: exercise exr:fs-norms {level=1}
Tính chuẩn đều.

1. $\lVert x - x^3 \rVert_{[0, 1]}$.
2. $\lVert 1/(1 + x^2) \rVert_{\mathbb{R}}$.
3. $\lVert x^2 - x \rVert_{[-1, 1]}$.
:::

::: exercise exr:fs-two-limits {level=1}
1. Cho $a_{m,n} = \dfrac{m}{m + n}$. Tính $\lim_{m \to \infty} \lim_{n \to \infty} a_{m,n}$ và $\lim_{n \to \infty} \lim_{m \to \infty} a_{m,n}$.
2. Cho $f_n(x) = \dfrac{nx}{1 + nx}$ trên $(0, \infty)$. Tính $\lim_{n \to \infty} \lim_{x \to 0^+} f_n(x)$ và $\lim_{x \to 0^+} \lim_{n \to \infty} f_n(x)$. Kết quả nói gì về sự hội tụ đều trên $(0, 1]$?
:::

::: exercise exr:fs-tent-heights {level=1}
Với $c_n > 0$, gọi $G_n$ là hàm lều trên $[0, 1/n]$ có đỉnh cao $c_n$ tại $1/(2n)$, và $G_n = 0$ trên $[1/n, 1]$.

1. Chứng minh rằng $G_n \to 0$ theo từng điểm trên $[0, 1]$ với mọi cách chọn $(c_n)$, và tính $\int_0^1 G_n$ và $\lVert G_n \rVert_{[0, 1]}$.
2. Với những $c_n$ nào thì $\int_0^1 G_n \to 0$? Với những $c_n$ nào thì sự hội tụ là đều? Dùng $c_n = \sqrt n$ để chỉ ra rằng các tích phân có thể dần tới 0 mà không có hội tụ đều.
:::

::: exercise exr:fs-m-test-apply {level=1}
Dùng tiêu chuẩn M để chứng minh sự hội tụ đều trên tập đã cho, và cho một cận của sai số của tổng riêng $s_n$.

1. $\sum_{k \ge 1} x^k/k^3$ trên $[-1, 1]$. Chứng minh rằng $\dfrac{1}{k^3} < \dfrac12\left( \dfrac{1}{(k-1)k} - \dfrac{1}{k(k+1)} \right)$ với $k \ge 2$, và suy ra cận $1/(2n^2)$.
2. $\sum_{k \ge 1} (x/2)^k$ trên $[-1, 1]$.
3. $\sum_{k \ge 1} \dfrac{x^k}{k\,3^k}$ trên $[-2, 2]$.
:::

::: exercise exr:fs-sum-product {level=2}
Cho $f_n \to f$ và $g_n \to g$ đều trên $D$.

1. Chứng minh rằng $f_n + g_n \to f + g$ đều trên $D$.
2. Cho $f_n(x) = g_n(x) = x + 1/n$ trên $\mathbb{R}$. Chứng minh rằng $f_n g_n$ không hội tụ đều về $x^2$.
3. Chứng minh rằng $f_n g_n \to fg$ đều khi $f$ và $g$ bị chặn trên $D$.
:::

::: exercise exr:fs-dini-apply {level=2}
Cho $f_n(x) = \dfrac{nx}{1 + nx}$.

1. Chứng minh rằng $f_n(x) \le f_{n+1}(x)$ với $x \ge 0$, và dùng @prop:fs-dini để chứng minh rằng $f_n \to 1$ đều trên $[1, 2]$.
2. Tính trực tiếp $\lVert f_n - 1 \rVert_{[1, 2]}$.
3. Trên $[0, 1]$, dãy vẫn tăng. Giả thiết nào của @prop:fs-dini không thỏa mãn ở đó?
:::

::: exercise exr:fs-sqrt-bound {level=2}
Cho $p_n$ là các đa thức của @eq:fs-sqrt-iteration.

1. Tính $p_3$, và kiểm tra rằng $p_3(1) = \tfrac{127}{128}$.
2. Chứng minh rằng $0 \le \sqrt x - p_n(x) \le \sqrt x \left(1 - \tfrac{\sqrt x}{2}\right)^n$ với $x \in [0, 1]$.
3. Chứng minh rằng $y(1 - y/2)^n \le 2/(n + 1)$ với $y \in [0, 1]$, và suy ra $\lVert \sqrt x - p_n \rVert_{[0, 1]} \le 2/(n + 1)$. Điều này chứng minh sự hội tụ đều mà không cần định lý Dini.
4. Suy ra $\lVert |t| - p_n(t^2) \rVert_{[-1, 1]} \le 2/(n + 1)$.
:::

::: exercise exr:fs-integral-limit {level=2}
Cho $f_n(x) = nx(1 - x^2)^n$ trên $[0, 1]$.

1. Chứng minh rằng $f_n \to 0$ theo từng điểm trên $[0, 1]$.
2. Tính $\int_0^1 f_n$ bằng nguyên hàm $-\dfrac{n(1 - x^2)^{n+1}}{2(n+1)}$ và @thm:ftc-second, và tìm giới hạn của nó.
3. Giải thích vì sao điều này không mâu thuẫn với @thm:uniform-limit-integral. Dùng bất đẳng thức Bernoulli để chỉ ra $f_n(1/n) \ge 1 - 1/n$, và qua đó khẳng định điều này.
:::

::: exercise exr:fs-termwise {level=2}
Xuất phát từ $\sum_{k \ge 1} k x^{k-1} = 1/(1 - x)^2$ với $|x| < 1$, lấy từ @ex:fs-m-test.

1. Chứng minh rằng $\sum_{k \ge 1} k^2 x^{k-1} = \dfrac{1 + x}{(1 - x)^3}$ với $|x| < 1$, bằng @cor:fs-termwise trên $[-r, r]$.
2. Suy ra $\sum_{k \ge 1} k/2^k = 2$ và $\sum_{k \ge 1} k^2/2^k = 6$.
:::

::: exercise exr:fs-takagi-values {level=2}
Cho $T$ là hàm Takagi của @def:fs-takagi.

1. Chứng minh rằng $T(1 - x) = T(x)$ với mọi $x$.
2. Chứng minh rằng $T(x/2) = x/2 + T(x)/2$ với $x \in [0, 1]$.
3. Tính $T(\tfrac16)$, $T(\tfrac38)$ và $T(\tfrac23)$.
:::

::: exercise exr:fs-one-sided-chords {level=2}
Cho $f(x) = x^2 \sin(1/x)$ với $x \ne 0$ và $f(0) = 0$, với $\sin$ lấy từ Chương 16. Cho $u_n = 1/(2\pi n + \pi/2)$ và $v_n = 1/(2\pi n - \pi/2)$.

1. Chứng minh rằng $f'(0) = 0$.
2. Chứng minh rằng $f(u_n) = u_n^2$ và $f(v_n) = -v_n^2$.
3. Chứng minh rằng $\dfrac{f(v_n) - f(u_n)}{v_n - u_n} \to -\dfrac{2}{\pi}$. Vì sao điều này không mâu thuẫn với @lem:fs-straddle?
:::

::: exercise exr:fs-bernstein-errors {level=2 compute=true}
Dùng gói `examples/N1/bernstein`, hoặc chương trình của riêng bạn cho @alg:bernstein.

1. Với $f(x) = |x - \tfrac12|$, tính $\lVert f - B_n f \rVert_{[0, 1]}$ trên một lưới với $n = 10, 40, 160, 640$. So sánh với $1/\sqrt{2\pi n}$, và kiểm tra rằng tăng bậc lên bốn lần thì sai số giảm một nửa.
2. Với $f(x) = x^2$, so sánh sai số tính được với $1/(4n)$ của @ex:fs-bernstein-small.
3. Cận @eq:fs-bernstein-bound đòi hỏi $n$ bằng bao nhiêu để có $\lVert f - B_n f \rVert < 0.01$ với $f(x) = |x - \tfrac12|$? Dùng $M = \tfrac12$, $\varepsilon = 0.01$ và $\delta = 0.005$. So sánh với giá trị $n$ mà phép tính cho thấy là đủ.
:::

::: exercise exr:fs-integrable-limit {level=3}
Cho $f_n$ khả tích Riemann trên $[a, b]$ (@def:riemann-integral), và cho $f_n \to f$ đều trên $[a, b]$. Chứng minh rằng $f$ khả tích Riemann và $\int_a^b f_n \to \int_a^b f$. Dùng tiêu chuẩn @thm:riemann-criterion với tổng trên và tổng dưới.
:::

::: exercise exr:fs-derivative-mvt {level=3}
Chứng minh @thm:uniform-limit-derivative mà không cần tính liên tục của $f_n'$: cho mỗi $f_n$ khả vi trên $[a, b]$, cho $f_n' \to g$ đều, và cho $(f_n(c))$ hội tụ với một $c \in [a, b]$ nào đó.

1. Áp dụng @thm:mean-value cho $f_n - f_m$ để chứng minh rằng $(f_n)$ hội tụ đều về một hàm $f$ nào đó.
2. Cố định $x$, và chứng minh rằng các tỉ sai phân $\dfrac{f_n(y) - f_n(x)}{y - x}$ hội tụ đều theo $y \ne x$ khi $n \to \infty$. Suy ra $f'(x) = g(x)$.
:::

::: exercise exr:fs-takagi-modulus {level=3}
Cho $T$ là hàm Takagi, và cho $|x - y| \le 2^{-m}$ với $m \ge 1$. Chứng minh rằng
$$ |T(x) - T(y)| \le m|x - y| + 2^{-m} \le (m + 1)\,2^{-m} . $$
Suy ra một $\delta$ ứng với mỗi $\varepsilon$ trong @def:uniformly-continuous. Chứng minh rằng không có cận $|T(x) - T(y)| \le K|x - y|$ nào đúng với mọi $x, y$.
:::

::: exercise exr:fs-bernstein-lipschitz {level=3}
Cho $|f(x) - f(y)| \le K|x - y|$ với $x, y \in [0, 1]$. Chứng minh rằng $\lVert f - B_n f \rVert_{[0, 1]} \le \dfrac{K}{2\sqrt n}$. So sánh cận này với các sai số của $|x - \tfrac12|$ trong @sec:fs-approximation.
:::

::: exercise exr:fs-polynomials-on-r {level=3}
Cho các đa thức $p_n$ hội tụ đều trên $\mathbb{R}$ về một hàm $f$. Chứng minh rằng $f$ là một đa thức. Suy ra định lý xấp xỉ Weierstrass không đúng trên $\mathbb{R}$ với $f(x) = |x|$.
:::

::: exercise exr:fs-weierstrass-nowhere {level=4 source=duboisreymond1875}
Cho $0 < a < 1$, cho $b$ là một số nguyên lẻ, và cho $ab > 1 + \tfrac{3\pi}{2}$. Chứng minh rằng $W(x) = \sum_{k \ge 0} a^k \cos(b^k \pi x)$ liên tục trên $\mathbb{R}$ và không có đạo hàm tại bất kỳ điểm nào. Đây là ví dụ gốc của Weierstrass năm 1872. Hardy chứng minh cùng kết quả đó với $ab \ge 1$ [@hardy1916].
:::

## Cùng trao đổi

- Định nghĩa hội tụ điểm và định nghĩa hội tụ đều dùng cùng những từ ngữ theo một thứ tự khác. Hãy viết cả hai bằng lượng từ, và cùng một người bạn thảo luận xem lựa chọn nào phụ thuộc vào biến nào. So sánh với tính liên tục và tính liên tục đều ở Chương 6.
- Năm 1821, Cauchy tin rằng một chuỗi hội tụ các hàm liên tục có tổng liên tục. Hãy tìm bước trong lập luận của ông cần đến sự hội tụ đều, và thảo luận xem một người đọc cẩn thận vào năm 1821 có thể đã tìm ra lỗ hổng như thế nào.
- Dùng @fig:fs-uniform-band, giải thích cho một người bạn vì sao một dãy hàm liên tục nằm trong mọi dải quanh giới hạn của nó không thể hội tụ về một hàm có bước nhảy.
- Một dự án nhỏ: viết một chương trình vẽ các tổng riêng của hàm Takagi và tính các hệ số góc $D_n$ của @thm:fs-takagi-nowhere tại một điểm $x$ do bạn chọn. Thử $x = \tfrac13$, $x = \tfrac15$ và một $x$ ngẫu nhiên, in ra $D_1, \dots, D_{20}$, và mô tả những gì bạn thấy.
