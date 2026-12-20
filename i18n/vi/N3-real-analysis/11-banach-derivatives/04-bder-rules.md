---
title: Quy tắc dây chuyền và bất đẳng thức giá trị trung bình
source: content/N3-real-analysis/11-banach-derivatives/04-bder-rules.md
source_hash: "3cd0d47f"
translator: agent
reviewed_by: ""
---

Các quy tắc của phép tính vi phân chuyển sang các ánh xạ giữa các không gian định chuẩn với cùng các chứng minh như trong N1. Định lý giá trị trung bình là ngoại lệ. Dạng đẳng thức của nó không đúng cho các ánh xạ vào mặt phẳng, và một bất đẳng thức thế chỗ nó.

## Quy tắc dây chuyền

::: theorem thm:bder-chain-rule (Quy tắc dây chuyền)
Cho $U \subseteq X$ và $V \subseteq Y$ mở, và cho $f \colon U \to Y$ và $g \colon V \to Z$ với $f(U) \subseteq V$. Cho $f$ khả vi tại $a$, và cho $g$ khả vi tại $b = f(a)$. Khi đó $g \circ f$ khả vi tại $a$, và
$$ D(g \circ f)(a) = Dg(b) \, Df(a) . $$ {#eq:bder-chain-rule}
:::

::: proof
Đặt $A = Df(a)$ và $B = Dg(b)$, và gọi $r_f$ và $r_g$ là các phần dư của $f$ tại $a$ và của $g$ tại $b$. Với $h$ nhỏ, đặt $k = f(a + h) - f(a) = A h + r_f(h)$. Khi đó
$$ g(f(a + h)) - g(f(a)) - B A h = B \, r_f(h) + r_g(k) . $$
Số hạng thứ nhất có chuẩn nhiều nhất là $\lVert B \rVert \, \lVert r_f(h) \rVert$, tức là $o(\lVert h \rVert)$. Với số hạng thứ hai, chọn $\eta > 0$ với $\lVert r_f(h) \rVert \le \lVert h \rVert$ khi $\lVert h \rVert < \eta$. Khi đó $\lVert k \rVert \le (\lVert A \rVert + 1) \lVert h \rVert$. Cho $\varepsilon > 0$, và chọn $\delta > 0$ với $\lVert r_g(k) \rVert \le \varepsilon \lVert k \rVert$ khi $\lVert k \rVert < \delta$. Với $\lVert h \rVert < \min(\eta, \delta / (\lVert A \rVert + 1))$ ta được $\lVert r_g(k) \rVert \le \varepsilon (\lVert A \rVert + 1) \lVert h \rVert$. Vậy số hạng thứ hai cũng là $o(\lVert h \rVert)$, và $BA$ là một ánh xạ tuyến tính bị chặn theo @thm:nsp-bounded-continuous.
:::

::: lean thm:bder-chain-rule
:::

Nói bằng lời, đạo hàm của một hàm hợp là hợp của các đạo hàm. Với $X = Y = Z = \mathbb{R}$, đây là quy tắc dây chuyền của N1 (@thm:chain-rule). Với $f$ đi từ $\mathbb{R}$, $Df(a) h = h f'(a)$, trong đó $f'(a) \in Y$ là vận tốc của đường cong $f$.

Tổng và bội của các ánh xạ khả vi là khả vi, với $D(f + g) = Df + Dg$ và $D(c f) = c \, Df$, vì các phần dư cộng lại. Một ánh xạ $x \mapsto (f(x), g(x))$ vào $Y_1 \times Y_2$ với chuẩn max khả vi tại $a$ đúng khi $f$ và $g$ khả vi tại đó, và đạo hàm của nó là $h \mapsto (Df(a) h, Dg(a) h)$. Cùng với @eq:bder-bilinear và quy tắc dây chuyền, điều này cho quy tắc đạo hàm tích.

::: corollary cor:bder-product-rule (Quy tắc đạo hàm tích)
Cho $b \colon Y_1 \times Y_2 \to Z$ là một ánh xạ song tuyến tính bị chặn, và cho $f \colon U \to Y_1$ và $g \colon U \to Y_2$ khả vi tại $a$. Khi đó $p(x) = b(f(x), g(x))$ khả vi tại $a$, và
$$ Dp(a) h = b(Df(a) h, g(a)) + b(f(a), Dg(a) h) . $$
:::

::: lean cor:bder-product-rule
:::

Quy tắc đạo hàm tích bao gồm tích của các hàm thực, tích vô hướng của hai đường cong trong $\mathbb{R}^n$, và tích của hai ánh xạ có giá trị trong $L(X)$.

## Bất đẳng thức giá trị trung bình

Với một hàm khả vi $f \colon [a, b] \to \mathbb{R}$, định lý giá trị trung bình cho $f(b) - f(a) = f'(\xi)(b - a)$ với một $\xi$ nào đó (@thm:mean-value). Với các đường cong trong mặt phẳng, điều này không đúng. @fig:bder-mean-value cho thấy đường tròn $f(t) = (\cos t, \sin t)$ trên $[0, 2\pi]$: ở đây $f(2\pi) - f(0) = 0$, nhưng vận tốc $f'(t)$ có độ dài $1$ với mọi $t$. Điều còn lại là một bất đẳng thức.

::: figure fig:bder-mean-value {fig=n3-bder-mean-value width=0.85}
(a) Đường tròn đơn vị $f(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$, với các mũi tên vận tốc. Đường cong trở về điểm xuất phát, và không vận tốc nào bằng không. (b) Một phần tư đường tròn trên $[0, \pi/2]$. Dây cung $f(\pi/2) - f(0)$ có độ dài $\sqrt2$, và vectơ $\frac{\pi}{2} f'(\pi/4)$ có cùng hướng và độ dài $\pi/2$. Dây cung không có dạng $\frac{\pi}{2} f'(\xi)$, nhưng độ dài của nó nhiều nhất là $\frac{\pi}{2} \max |f'|$.
:::

::: lemma lem:bder-mean-value-curve (Bất đẳng thức giá trị trung bình cho đường cong)
Cho $\varphi \colon [0, 1] \to Y$ liên tục và khả vi tại mỗi điểm của $(0, 1)$, với $\lVert \varphi'(t) \rVert \le M$ ở đó. Khi đó $\lVert \varphi(1) - \varphi(0) \rVert \le M$.
:::

::: proof
Cho $\varepsilon > 0$, và gọi $T$ là tập các $t \in [0, 1]$ với
$$ \lVert \varphi(s) - \varphi(0) \rVert \le (M + \varepsilon) s + \varepsilon \qquad \text{với mọi } s \in [0, t] . $$
Tập $T$ là một khoảng chứa $0$. Đặt $c = \sup T$. Mỗi bất đẳng thức đúng tại $s = c$ do tính liên tục, nên $c \in T$. Do tính liên tục tại $0$, $T$ chứa một khoảng nhỏ $[0, \eta]$, nên $c > 0$. Giả sử $c < 1$. Khi đó $\varphi$ khả vi tại $c$, và với $s > c$ gần $c$,
$$ \lVert \varphi(s) - \varphi(c) \rVert \le \lVert \varphi'(c) \rVert (s - c) + \varepsilon (s - c) \le (M + \varepsilon)(s - c) . $$
Cùng với $c \in T$, điều này cho $\lVert \varphi(s) - \varphi(0) \rVert \le (M + \varepsilon) s + \varepsilon$ với các $s$ đó. Vậy $T$ chứa những điểm lớn hơn $c$, mâu thuẫn. Do đó $c = 1$, và $\lVert \varphi(1) - \varphi(0) \rVert \le M + 2 \varepsilon$. Cho $\varepsilon \to 0$.
:::

::: lean lem:bder-mean-value-curve
:::

Chứng minh không dùng một điểm $\xi$, nên nó đúng trong mọi không gian định chuẩn. [Đoạn thẳng]{.idx} từ $a$ đến $b$ trong $X$ là tập $[a, b] = \{ a + t (b - a) : 0 \le t \le 1 \}$.

::: theorem thm:bder-mean-value (Bất đẳng thức giá trị trung bình)
Cho $U \subseteq X$ mở, cho $f \colon U \to Y$ khả vi, và cho đoạn thẳng $[a, b]$ nằm trong $U$. Khi đó
$$ \lVert f(b) - f(a) \rVert \le \sup_{x \in [a, b]} \lVert Df(x) \rVert \; \lVert b - a \rVert . $$
Tổng quát hơn, với mỗi $T \in L(X, Y)$,
$$ \lVert f(b) - f(a) - T (b - a) \rVert \le \sup_{x \in [a, b]} \lVert Df(x) - T \rVert \; \lVert b - a \rVert . $$ {#eq:bder-mean-value}
:::

::: proof
Dạng thứ nhất là trường hợp $T = 0$ của dạng thứ hai. Đặt $g(x) = f(x) - T x$, nên $Dg(x) = Df(x) - T$, và gọi $M$ là cận trên đúng trong @eq:bder-mean-value. Đặt $\varphi(t) = g(a + t(b - a))$ với $t \in [0, 1]$. Ánh xạ $t \mapsto a + t(b - a)$ có đạo hàm $s \mapsto s (b - a)$, nên theo quy tắc dây chuyền $\varphi'(t) = Dg(a + t(b - a))(b - a)$, và $\lVert \varphi'(t) \rVert \le M \lVert b - a \rVert$. Ánh xạ $\varphi$ liên tục theo @prop:bder-unique. @lem:bder-mean-value-curve cho $\lVert g(b) - g(a) \rVert \le M \lVert b - a \rVert$, đó chính là @eq:bder-mean-value.
:::

::: lean thm:bder-mean-value
:::

Dạng thứ hai là dạng ta dùng nhiều nhất. Nó nói rằng $f$ gần với phần tuyến tính $T$ của nó trên một tập mà ở đó $Df$ gần $T$. Một tập $C$ là [lồi]{.idx} khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó. Trên một tập mở lồi với $\lVert Df \rVert \le M$, ánh xạ $f$ là Lipschitz với hằng số $M$. Các hình cầu là lồi, nên một ánh xạ có đạo hàm bị chặn gần mỗi điểm là Lipschitz địa phương.

## Đạo hàm bằng không

Bất đẳng thức giá trị trung bình cùng với tính liên thông cho kết quả sau, mà Chương 6 đã báo trước.

::: proposition prop:bder-zero-derivative (Đạo hàm bằng không)
Cho $U \subseteq X$ mở và liên thông, và cho $f \colon U \to Y$ khả vi với $Df(x) = 0$ với mỗi $x \in U$. Khi đó $f$ là hằng trên $U$.
:::

::: proof
Cho $x \in U$, và cho $B(x, r) \subseteq U$. Hình cầu là lồi, nên @thm:bder-mean-value với cận $0$ cho thấy $f$ là hằng trên $B(x, r)$. Cố định $x_0 \in U$, và đặt $A = \{ x \in U : f(x) = f(x_0) \}$. Mỗi điểm của $A$ có một hình cầu nằm trong $A$, và mỗi điểm của $U \setminus A$ có một hình cầu nằm trong $U \setminus A$. Vậy $A$ và $U \setminus A$ mở, và $A$ chứa $x_0$. Vì $U$ liên thông (@def:mcon-connected), $U \setminus A$ rỗng, và $f = f(x_0)$ trên $U$.
:::

::: lean prop:bder-zero-derivative
:::

Chứng minh này là phần 1 của @exr:mcon-discrete-values cho các hàm hằng địa phương. Tập $U$ phải liên thông: trên hợp của hai hình cầu rời nhau, một hàm nhận hai giá trị có đạo hàm bằng không.

::: check chk:bder-rules
1. Cho $\gamma \colon \mathbb{R} \to \mathbb{R}^n$ khả vi với $|\gamma(t)| = 1$ với mọi $t$. Dùng quy tắc đạo hàm tích để chứng minh rằng $\gamma(t) \cdot \gamma'(t) = 0$.
2. Đặt $f(A) = A^3$ trên $L(X)$. Tính $Df(A) H$.
3. Cho $f \colon U \to Y$ có $\lVert Df(x) \rVert \le 2$ trên hình cầu mở $U = B(0, 1)$. Chứng minh rằng $\lVert f(x) - f(0) \rVert \le 2$ với $x \in U$.
:::
