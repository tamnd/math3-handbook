---
title: Tính dương và nguyên lý cực đại
source: content/N4-ordinary-differential-equations/07-boundary-value/04-bvp-maximum.md
source_hash: "8c489975"
translator: agent
reviewed_by: ""
---

Các cái lều của @fig:bvp-green đều dương: nhiệt cấp vào bất kỳ chỗ nào của thanh cũng làm tăng nhiệt độ ở mọi nơi. Mục này chứng minh các phát biểu như vậy cho một lớp phương trình bằng một lập luận về cực đại, không cần một công thức cho nghiệm.

## Nguyên lý cực đại

Tại một điểm cực đại bên trong của một hàm $C^2$, đạo hàm cấp một bằng $0$ và đạo hàm cấp hai không quá $0$. Vậy một hàm với $y'' > 0$ trên $(a, b)$ không có cực đại bên trong, và đạt giá trị lớn nhất của nó tại $a$ hoặc tại $b$. Định lý cho phép $y'' + p y' \ge 0$, tức là cho phép dấu bằng.

::: theorem thm:bvp-maximum (Nguyên lý cực đại mạnh)
Cho $p$ liên tục trên $[a, b]$, và cho $y$ thuộc lớp $C^2$ trên $[a, b]$ với
$$ y'' + p(t) \, y' \ge 0 \qquad \text{trên } (a, b) . $$ {#eq:bvp-subsolution}
Nếu $y$ đạt giá trị lớn nhất $M$ của nó trên $[a, b]$ tại một điểm $c \in (a, b)$, thì $y = M$ trên $[a, b]$.
:::

::: proof
Giả sử $y(c) = M$ với một $c \in (a, b)$ nào đó và $y(d) < M$ với một $d$ nào đó. Ta xét $d > c$; trường hợp $d < c$ là tương tự, với vai trò của $a$ và $b$ đổi chỗ cho nhau và $\gamma$ được thay bởi $-\gamma$ ở dưới. Chọn $\gamma > \max_{[a, b]} |p|$ và đặt
$$ z(t) = e^{\gamma (t - c)} - 1 . $$
Khi đó $z(t) < 0$ với $t < c$, $z(c) = 0$, và
$$ z'' + p z' = \gamma \, (\gamma + p) \, e^{\gamma (t - c)} > 0 . $$
Chọn $\varepsilon > 0$ đủ nhỏ để $w = y + \varepsilon z$ có $w(d) < M$. Trên $[a, d]$ ta có $w(a) = y(a) + \varepsilon z(a) < M$, vì $y(a) \le M$ và $z(a) < 0$, và $w(c) = M$. Vậy giá trị lớn nhất của $w$ trên $[a, d]$ ít nhất bằng $M$, và nó đạt tại một điểm $t_1 \in (a, d)$, nơi $w'(t_1) = 0$ và $w''(t_1) \le 0$. Nhưng tại $t_1$
$$ w'' + p w' = (y'' + p y') + \varepsilon (z'' + p z') > 0 , $$
trong khi $w'' + p w' = w''(t_1) \le 0$. Mâu thuẫn này chứng tỏ $y(d) = M$ với mỗi $d$.
:::

Định lý này là **nguyên lý cực đại mạnh**. Nó không cần điều kiện nhỏ nào: $p$ có thể là một hàm liên tục bất kỳ. Áp dụng cho $-y$, định lý nói rằng một nghiệm của $y'' + p y' \le 0$ không có cực tiểu bên trong trừ khi nó là hằng. Có thể thêm một số hạng $q y$ với $q \le 0$. Cho $y'' + p y' + q y \ge 0$ với $q \le 0$, và cho $y$ có một giá trị lớn nhất dương tại một điểm bên trong. Trên khoảng quanh điểm đó nơi $y > 0$, ta có $y'' + p y' \ge -q y \ge 0$, và định lý làm cho $y$ là hằng tại đó và sau đó trên toàn bộ $[a, b]$. Với $q > 0$ phát biểu sai: $y = \sin t$ là nghiệm của $y'' + y = 0$ trên $[0, \pi]$ và có cực đại $1$ tại $\frac{\pi}{2}$ (@exr:bvp-maximum-q).

## Dấu của hàm Green

Ta dùng định lý cho bài toán Dirichlet ở dạng vật lý $-y'' + q y = g$ với $q \ge 0$, như với thanh có mất nhiệt qua mặt bên.

::: proposition prop:bvp-green-sign (So sánh và dấu của hàm Green)
Cho $q \ge 0$ và $g$ liên tục trên $[a, b]$.

1. Nếu $v$ và $w$ thuộc lớp $C^2$ với $-v'' + q v \le -w'' + q w$ trên $(a, b)$, $v(a) \le w(a)$ và $v(b) \le w(b)$, thì $v \le w$ trên $[a, b]$.
2. Bài toán $-y'' + q y = g$, $y(a) = y(b) = 0$ có đúng một nghiệm với mỗi $g$, và hàm Green của nó thỏa $G \ge 0$ trên $[a, b]^2$.
3. Nếu $g \ge 0$, thì nghiệm $y$ thỏa $y \ge 0$.
:::

::: proof
Với phần thứ nhất, đặt $e = v - w$, nên $-e'' + q e \le 0$ và $e \le 0$ tại $a$ và $b$. Giả sử $e$ có một giá trị lớn nhất dương tại một điểm $c$ nào đó; khi đó $c$ ở bên trong. Cho $(\alpha, \beta)$ là khoảng mở lớn nhất quanh $c$ trên đó $e > 0$. Tại hai đầu của nó $e = 0$: một đầu mút nằm trong $(a, b)$ là một không điểm của $e$ do tính liên tục, và tại $a$ hoặc $b$ ta có $e \le 0$ và $e \ge 0$ do tính liên tục. Trên $(\alpha, \beta)$ ta có $e'' \ge q e \ge 0$, nên @thm:bvp-maximum với $p = 0$ trên $[\alpha, \beta]$ làm cho $e$ là hằng tại đó, bằng $e(c) > 0$. Điều này mâu thuẫn với $e(\alpha) = 0$.

Nếu $y$ là nghiệm của bài toán thuần nhất, phần thứ nhất với $(v, w) = (y, 0)$ và với $(v, w) = (0, y)$ cho $y = 0$. Vậy @thm:bvp-alternative cho đúng một nghiệm, và @thm:bvp-green cho hàm Green. Nếu $g \ge 0$, phần thứ nhất với $(v, w) = (0, y)$ cho $y \ge 0$, đó là phần thứ ba. Giả sử $G(t_0, s_0) < 0$ tại một điểm nào đó của hình vuông. Khi đó $G(t_0, s) < 0$ với $s$ trong một khoảng $J$ quanh $s_0$ do tính liên tục. Cho $g \ge 0$ là một hàm liên tục dương trên một khoảng nhỏ hơn nằm trong $J$ và bằng $0$ bên ngoài $J$. Khi đó $y(t_0) = \int_J G(t_0, s) g(s) \, ds < 0$, trái với phần thứ ba. Vậy $G \ge 0$.
:::

Một hàm $v$ với $-v'' + q v \le g$ và $v \le 0$ tại cả hai đầu là một nghiệm dưới, và một hàm $w$ với $-w'' + q w \ge g$ và $w \ge 0$ tại hai đầu là một nghiệm trên. Phần thứ nhất của mệnh đề cho $v \le y \le w$ với nghiệm $y$. Ta có được các cận cho $y$ mà không phải giải gì cả.

::: example ex:bvp-sub-super (Các cận cho thanh)
Với $-u'' = 1$ trên $[0, 1]$ với $u(0) = u(1) = 0$, hàm $v = 0.09 \sin \pi t$ có $-v'' = 0.09 \pi^2 \sin \pi t \le 0.89 < 1$ và $v = 0$ tại hai đầu, nên nó là một nghiệm dưới. Hàm $w = 0.6 \big( t (1 - t) + 0.1 \big)$ có $-w'' = 1.2 \ge 1$ và $w = 0.06 \ge 0$ tại hai đầu, nên nó là một nghiệm trên. Do đó
$$ 0.09 \sin \pi t \le u(t) \le 0.6 \big( t(1 - t) + 0.1 \big) , $$
điều mà @fig:bvp-maximum xác nhận với $u = \frac12 t (1 - t)$.
:::

::: figure fig:bvp-maximum {fig=n4-bvp-maximum width=1.0}
Một nghiệm dưới $v = 0.09 \sin \pi t$ (nét đứt) và một nghiệm trên $w = 0.6 (t(1 - t) + 0.1)$ (nét chấm) của $-u'' = 1$ trên $[0, 1]$ với $u(0) = u(1) = 0$. Nghiệm $u = \frac12 t(1 - t)$ (nét liền) nằm giữa chúng, như @prop:bvp-green-sign dự đoán.
:::

Một nghiệm trên có dạng đơn giản cho một cận mà ta sẽ dùng hai lần về sau. Cho $q \ge 0$, cho $-y'' + q y = g$ với $y(a) = y(b) = 0$, và cho $|g| \le K$. Hàm $w = \frac{K}{2} (t - a)(b - t)$ có $-w'' = K$ và $q w \ge 0$, nên $-w'' + q w \ge \pm g$, và $w = 0$ tại hai đầu. Mệnh đề, áp dụng cho $y$ và cho $-y$, cho
$$ |y(t)| \le \frac{K}{2} (t - a)(b - t) \le \frac{K (b - a)^2}{8} . $$ {#eq:bvp-max-bound}
Cùng lập luận đó trên một lưới sẽ cho cận sai số của phương pháp sai phân hữu hạn trong @sec:bvp-numerics.

::: check chk:bvp-maximum
1. Cho một hàm $y$ với $y'' \ge 0$ trên $(-1, 1)$ có một cực tiểu bên trong. Tại sao điều này không mâu thuẫn với @thm:bvp-maximum?
2. Chứng minh rằng nghiệm của $-y'' + e^t y = 1$ trên $[0, 1]$ với $y(0) = y(1) = 0$ thỏa $0 \le y \le \frac18$.
3. Ở đâu trong chứng minh của @thm:bvp-maximum giả thiết $\gamma > \max |p|$ được dùng?
:::
