---
title: Bài tập
source: content/N1-calculus/08-mean-value/exercises.md
source_hash: "fa44e07d"
translator: agent
reviewed_by: ""
---

::: exercise exr:mvt-extrema-practice {level=1}
Tìm giá trị lớn nhất và giá trị nhỏ nhất của mỗi hàm trên khoảng đã cho, và các điểm mà tại đó hàm đạt các giá trị này.

1. $x^3 - 6x^2 + 9x$ trên $[0, 4]$.
2. $x + 4/x$ trên $[1, 4]$.
3. $x\sqrt{1 - x^2}$ trên $[-1, 1]$.
:::

::: exercise exr:mvt-rolle-practice {level=1}
Với mỗi hàm, kiểm tra các giả thiết của định lý giá trị trung bình trên khoảng đã cho, và tìm mọi điểm $c$ mà định lý cho.

1. $x^2 - 4x + 3$ trên $[1, 3]$.
2. $x^3 - x$ trên $[0, 2]$.
3. $1/x$ trên $[1, 3]$.
4. $|x|$ trên $[-1, 2]$.
:::

::: exercise exr:mvt-bounds {level=1}
1. Chứng minh rằng $|\sqrt x - \sqrt y| \le \tfrac12 |x - y|$ với mọi $x, y \ge 1$.
2. Chứng minh rằng $3 + \tfrac1{48} < \sqrt[3]{28} < 3 + \tfrac1{27}$.
3. Với $\sin' = \cos$ và $|\cos t| \le 1$ của Chương 16, chứng minh rằng $|\sin x - \sin y| \le |x - y|$ với mọi số thực $x$ và $y$.
:::

::: exercise exr:mvt-monotone-practice {level=1}
Tìm các khoảng trên đó mỗi hàm tăng và các khoảng trên đó nó giảm, và tìm các cực trị địa phương của nó.

1. $x^3 - 3x^2 - 9x + 1$.
2. $x^4 - 8x^2$.
3. $x/(x^2 + 4)$.
4. Chứng minh rằng $x^5 + x^3 + x$ tăng ngặt trên $\mathbb{R}$.
:::

::: exercise exr:mvt-lhopital-practice {level=1}
Tính các giới hạn.

1. $\displaystyle\lim_{x \to 1} \frac{x^3 - 3x + 2}{x^2 - 2x + 1}$.
2. $\displaystyle\lim_{x \to 0} \frac{\sqrt{1 + x} - \sqrt{1 - x}}{x}$.
3. $\displaystyle\lim_{x \to 8} \frac{\sqrt[3]{x} - 2}{x - 8}$.
4. $\displaystyle\lim_{x \to 0} \frac{\sin 3x}{\sin 5x}$, với các đạo hàm của Chương 16.
:::

::: exercise exr:mvt-poly-roots {level=2}
1. Chứng minh bằng quy nạp theo $n$ rằng một đa thức bậc $n \ge 0$ khác đa thức không có nhiều nhất $n$ nghiệm thực. Hãy dùng định lý Rolle, không dùng phép chia đa thức.
2. Chứng minh rằng với mọi số thực $c$, phương trình $x^4 + 4x + c = 0$ có nhiều nhất hai nghiệm thực.
:::

::: exercise exr:mvt-exp-unique {level=2}
Cho $f$ khả vi trên $\mathbb{R}$ với $f' = f$ và $f(0) = 0$.

1. Gọi $M$ là giá trị lớn nhất của $|f|$ trên $[0, \tfrac12]$. Dùng định lý giá trị trung bình để chứng minh rằng $|f(x)| \le M/2$ với $x \in [0, \tfrac12]$, và kết luận rằng $f = 0$ trên $[0, \tfrac12]$.
2. Chứng minh rằng $f = 0$ trên $\mathbb{R}$.
3. Suy ra rằng hai hàm thỏa mãn $f' = f$ trên $\mathbb{R}$ và có cùng giá trị tại 0 thì bằng nhau. Chương 16 dùng điều này cho hàm mũ.
:::

::: exercise exr:mvt-inequalities {level=2}
1. Chứng minh rằng $1 + \tfrac x2 - \tfrac{x^2}8 \le \sqrt{1 + x} \le 1 + \tfrac x2$ với mọi $x \ge 0$.
2. Chứng minh rằng $\dfrac{b - a}{2\sqrt b} < \sqrt b - \sqrt a < \dfrac{b - a}{2\sqrt a}$ với $0 < a < b$.
3. Chứng minh rằng $(1 + x)^r \ge 1 + rx$ với $x > -1$ và mọi số hữu tỉ $r \ge 1$.
:::

::: exercise exr:mvt-cauchy-practice {level=2}
Cho $f(x) = x^3$ và $g(x) = x^2$ trên $[1, 2]$.

1. Tìm điểm $c$ của định lý giá trị trung bình Cauchy.
2. Tìm các điểm $c_1$ và $c_2$ mà định lý giá trị trung bình cho với $f$ và với $g$ một cách riêng rẽ. Chứng tỏ rằng chia hai đẳng thức cho nhau ta được $\big(f(2) - f(1)\big)/\big(g(2) - g(1)\big) = f'(c_1)/g'(c_2)$ với $c_1 \ne c_2$, một kết quả yếu hơn định lý Cauchy.
:::

::: exercise exr:mvt-convex-practice {level=2}
1. Tìm các khoảng trên đó $x^4 - 6x^2$ lồi và các khoảng trên đó nó lõm, và các điểm uốn của nó. Làm tương tự với $1/(1 + x^2)$.
2. Cho $f$ và $g$ lồi trên $I$. Chứng minh rằng $f + g$ và $\max(f, g)$ lồi trên $I$.
3. Cho $f$ lồi trên $I$ và đạt cực tiểu địa phương tại $c$. Chứng minh rằng $f$ đạt giá trị nhỏ nhất trên $I$ tại $c$.
:::

::: exercise exr:mvt-cancellation {level=2 compute=true}
Theo @ex:mvt-lhopital, $q(x) = \big(\sqrt{1 + x} - 1 - x/2\big)/x^2$ dần tới $-\tfrac18$ khi $x \to 0$.

1. Tính $q(10^{-k})$ với $k = 1, \dots, 10$ bằng số dấu phẩy động độ chính xác kép, như trong Python hoặc Go. Với $k$ nào thì kết quả thôi tiến gần $-0.125$?
2. Giải thích sai số. Giá trị $\sqrt{1 + x}$ tính được có sai số tương đối khoảng $10^{-16}$.
3. Chứng minh rằng $q(x) = -1/\big(2(1 + \sqrt{1 + x})^2\big)$ với $x > -1$, $x \ne 0$, và tính $q(10^{-k})$ theo công thức này.
:::

::: exercise exr:mvt-positive-at-point {level=3}
Cho $f(x) = x + 2x^2 \sin(1/x)$ khi $x \ne 0$ và $f(0) = 0$. Dùng các đạo hàm của $\sin$ và $\cos$ của Chương 16.

1. Chứng minh rằng $f'(0) = 1$.
2. Chứng minh rằng mỗi khoảng $(-\delta, \delta)$ chứa những điểm mà tại đó $f' < 0$, và suy ra rằng $f$ không tăng trên bất kỳ khoảng nào chứa 0.
:::

::: exercise exr:mvt-darboux-monotone {level=3}
1. Cho $f$ khả vi trên một khoảng $I$ với $f'(x) \ne 0$ với mọi $x \in I$. Chứng minh rằng $f$ đơn điệu ngặt trên $I$.
2. Cho $f$ khả vi trên một khoảng $I$, và giả sử $f'$ chỉ nhận các giá trị 0 và 1. Chứng minh rằng $f(x) = c$ hoặc $f(x) = x + c$ trên $I$ với một hằng số $c$.
:::

::: exercise exr:mvt-jensen-amgm {level=3}
Dùng hàm $\ln$ của Chương 16, với $\ln(xy) = \ln x + \ln y$, $\ln'' (x) = -1/x^2$, và $\ln$ tăng ngặt trên $(0, \infty)$.

1. Chứng minh rằng $\ln$ lõm, và suy ra từ @prop:jensen-finite rằng $\sqrt[n]{x_1 x_2 \cdots x_n} \le (x_1 + x_2 + \dots + x_n)/n$ với các số dương $x_1, \dots, x_n$.
2. Chứng minh rằng dấu bằng chỉ xảy ra khi mọi $x_i$ bằng nhau. Hãy dùng việc $\ln$ lõm ngặt.
:::

::: exercise exr:mvt-lhopital-infinity {level=3}
Cho $f$ và $g$ khả vi trên $(a, b)$, với $g'(x) \ne 0$ với mọi $x \in (a, b)$. Giả sử $|g(x)| \to \infty$ khi $x \to a^+$, và $f'(x)/g'(x) \to L$, một số thực.

1. Chứng minh rằng $f(x)/g(x) \to L$ khi $x \to a^+$.
2. Với $\ln' (x) = 1/x$ của Chương 16, chứng minh rằng $x^r \ln x \to 0$ khi $x \to 0^+$, với mọi số hữu tỉ $r > 0$.
:::

::: exercise exr:mvt-contraction {level=3}
Cho $f$ khả vi trên $\mathbb{R}$, với $|f'(x)| \le q$ với mọi $x$, trong đó $q$ là một số nhỏ hơn 1.

1. Chứng minh rằng $f$ có nhiều nhất một điểm bất động.
2. Cho $x_0 \in \mathbb{R}$ và $x_{n+1} = f(x_n)$. Chứng minh rằng $|x_{n+1} - x_n| \le q^n |x_1 - x_0|$, rằng $(x_n)$ là một dãy Cauchy, và rằng giới hạn của nó là một điểm bất động của $f$.
3. Áp dụng điều này cho $f(x) = 1/(2 + x^2)$ với $x_0 = 0$, và tính $x_1, \dots, x_4$.
:::

::: exercise exr:mvt-convex-continuous {level=3}
Cho $f$ lồi trên một khoảng mở $I$, và cho $c \in I$.

1. Chứng minh rằng hệ số góc $s(c, x)$ giảm khi $x$ giảm dần về $c$, và nó bị chặn dưới. Suy ra rằng đạo hàm bên phải $f'_+(c)$ tồn tại. Làm tương tự với $f'_-(c)$, và chứng minh $f'_-(c) \le f'_+(c)$.
2. Suy ra rằng $f$ liên tục trên $I$.
3. Cho một ví dụ về một hàm lồi trên $[0, 1]$ không liên tục tại 1.
:::

::: exercise exr:mvt-landau {level=4 source=landau1913}
1. Cho $f$ khả vi hai lần trên $\mathbb{R}$, với $f'' \ge 0$, và giả sử $f$ bị chặn. Chứng minh rằng $f$ là hàm hằng.
2. Cho $f$ khả vi hai lần trên $(0, \infty)$, với $|f(x)| \le M_0$ và $|f''(x)| \le M_2$ với mọi $x > 0$. Cho $x > 0$ và $h > 0$. Áp dụng định lý giá trị trung bình Cauchy cho $\varphi(t) = f(x + t) - f(x) - t f'(x)$ và $\psi(t) = t^2$ trên $[0, 2h]$ để chứng minh rằng $f(x + 2h) = f(x) + 2h f'(x) + 2h^2 f''(\xi)$ với một $\xi \in (x, x + 2h)$ nào đó.
3. Suy ra rằng $|f'(x)| \le M_0/h + h M_2$ với mọi $h > 0$, và rằng $|f'(x)|^2 \le 4 M_0 M_2$. Đây là bất đẳng thức Landau năm 1913.
:::
