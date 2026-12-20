---
title: Phân tích Jordan
source: content/N3-real-analysis/12-bounded-variation/02-bv-jordan.md
source_hash: "e97aee3e"
translator: agent
reviewed_by: ""
---

Trong @fig:bv-opening, các lần tăng trừ đi các lần giảm cho $f(3) - f(0)$. Nếu ta đếm các lần tăng tới $x$ trong một hàm tăng và các lần giảm tới $x$ trong một hàm tăng khác, thì $f$ là hiệu của chúng cộng với $f(0)$. Mục này làm cho ý tưởng đó chính xác với mỗi hàm có biến phân bị chặn.

## Hàm biến phân

::: definition def:bv-variation-function (Hàm biến phân)
Cho $f \in BV[a, b]$. **Hàm biến phân** của nó là $v(x) = V_a^x(f)$ với $a < x \le b$, và $v(a) = 0$.
:::

::: lean def:bv-variation-function
:::

Theo @prop:bv-additive, $v(y) - v(x) = V_x^y(f)$ với $a \le x < y \le b$. Vậy $v$ tăng, và nó tăng ít nhất nhanh bằng mức $f$ dịch chuyển:
$$ |f(y) - f(x)| \le V_x^y(f) = v(y) - v(x) . $$ {#eq:bv-variation-dominates}
Với một hàm tăng $f$, hàm biến phân là $f - f(a)$. Với $f(x) = |x|$ trên $[-1, 1]$, hàm biến phân là $v(x) = x + 1$, vì $|x|$ giảm bớt $1$ rồi tăng thêm $1$.

## Định lý Jordan

::: theorem thm:bv-jordan (Phân tích Jordan)
Một hàm số $f \colon [a, b] \to \mathbb{R}$ có biến phân bị chặn đúng khi nó là hiệu của hai hàm tăng. Với $f \in BV[a, b]$ có hàm biến phân $v$, các hàm
$$ p = \tfrac12 (v + f - f(a)) , \qquad n = \tfrac12 (v - f + f(a)) $$ {#eq:bv-jordan}
là các hàm tăng, bằng không tại $a$, và thỏa $f = f(a) + p - n$ và $p + n = v$.
:::

::: proof
Nếu $f = g - h$ với $g$ và $h$ tăng, thì $V_a^b(f) \le V_a^b(g) + V_a^b(h) = g(b) - g(a) + h(b) - h(a)$, là một số hữu hạn. Ngược lại, cho $f \in BV[a, b]$ và $x < y$. Theo @eq:bv-variation-dominates,
$$ 2 \big( p(y) - p(x) \big) = v(y) - v(x) + f(y) - f(x) \ge 0 , $$
và tương tự $2 (n(y) - n(x)) = v(y) - v(x) - (f(y) - f(x)) \ge 0$. Vậy $p$ và $n$ tăng. Các đẳng thức suy ra từ @eq:bv-jordan, và $v(a) = 0$ cho $p(a) = n(a) = 0$.
:::

::: lean thm:bv-jordan
:::

Cặp $(p, n)$ là **phân tích Jordan** của $f$. Hàm $p$ là biến phân dương, tức tổng các lần tăng của $f$ tới $x$, và $n$ là biến phân âm, tức tổng các lần giảm. @fig:bv-jordan cho thấy chúng với hàm số ở đầu chương. Phân tích này không duy nhất: cộng cùng một hàm tăng vào $p$ và $n$ cho một cặp khác. Nó là cặp nhỏ nhất theo một nghĩa mà @exr:bv-jordan-minimal làm cho chính xác.

::: figure fig:bv-jordan {fig=n3-bv-jordan width=0.85}
Hàm số $f(x) = \sin(\pi x) + x/2$ trên $[0, 3]$ (nét liền), biến phân dương $p$ của nó (nét đứt) và biến phân âm $n$ của nó (nét chấm). Nơi $f$ tăng, $p$ tăng theo và $n$ đứng yên. Nơi $f$ giảm, $n$ tăng. Ở cuối, $p(3) = 3.79$, $n(3) = 2.29$ và $f(3) = p(3) - n(3) = 1.5$.
:::

Vì các hàm tăng có giới hạn một phía tại mỗi điểm (@prop:cont-monotone-one-sided), các hàm có biến phân bị chặn cũng vậy. Vì các hàm tăng có nhiều nhất đếm được điểm gián đoạn (@prop:monotone-discontinuities-countable), các hàm có biến phân bị chặn cũng vậy. Vì các hàm tăng khả tích Riemann (@thm:monotone-integrable), các hàm có biến phân bị chặn cũng vậy. Nhờ định lý, mỗi sự kiện này về hàm đơn điệu chuyển sang $BV[a, b]$.

## Tính liên tục của hàm biến phân

Một hàm liên tục có biến phân bị chặn phải có hàm biến phân liên tục: một hàm số không thể có thêm biến phân tại một điểm mà nó không nhảy.

::: proposition prop:bv-variation-continuous (Hàm biến phân tại một điểm liên tục)
Cho $f \in BV[a, b]$ có hàm biến phân $v$, và cho $x \in [a, b]$. Khi đó $v$ liên tục tại $x$ đúng khi $f$ liên tục tại $x$. Vậy một hàm liên tục có biến phân bị chặn là hiệu của hai hàm tăng liên tục.
:::

::: proof
Nếu $v$ liên tục tại $x$, thì $f$ cũng vậy, theo @eq:bv-variation-dominates. Ngược lại, cho $f$ liên tục tại $x < b$, và cho $\varepsilon > 0$. Ta chứng minh rằng $v(y) - v(x) < 2 \varepsilon$ với $y > x$ gần $x$. Chọn $\delta > 0$ sao cho $|f(y) - f(x)| < \varepsilon$ khi $|y - x| < \delta$, và một phân hoạch $P$ của $[x, b]$ với $V(f, P) > V_x^b(f) - \varepsilon$. Theo @eq:bv-refinement, ta có thể thêm một điểm vào $P$ để điểm đầu tiên $x_1$ sau $x$ của nó thỏa $x_1 < x + \delta$. Khi đó
$$ V_x^b(f) - \varepsilon < V(f, P) = |f(x_1) - f(x)| + V(f, P \cap [x_1, b]) < \varepsilon + V_{x_1}^b(f) . $$
Theo @prop:bv-additive, $v(x_1) - v(x) = V_x^b(f) - V_{x_1}^b(f) < 2 \varepsilon$. Vì $v$ tăng, $v(y) - v(x) < 2\varepsilon$ với $x < y \le x_1$. Vậy $v$ liên tục bên phải tại $x$. Chứng minh cho bên trái cũng vậy, với các phân hoạch của $[a, x]$. Khẳng định cuối cùng suy ra từ @eq:bv-jordan, vì khi đó $p$ và $n$ liên tục.
:::

::: check chk:bv-jordan
1. Tìm hàm biến phân và phân tích Jordan của $f(x) = \cos x$ trên $[0, 2\pi]$.
2. Viết $f(x) = x^2 - 2x$ trên $[0, 3]$ thành hiệu của hai hàm tăng theo hai cách khác nhau.
3. Cho $f$ bằng $0$ trên $[0, 1)$ và bằng $1$ trên $[1, 2]$. Tìm hàm biến phân của nó, và kiểm tra @prop:bv-variation-continuous tại $x = 1$.
:::
