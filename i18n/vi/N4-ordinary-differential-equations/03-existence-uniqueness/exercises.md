---
title: Bài tập
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/exercises.md
source_hash: "9e4ceaf3"
translator: agent
reviewed_by: ""
---

::: exercise exr:exu-quadratic-t {level=1}
Giải $y' = 2ty^2$ với $y(0) = c$, và tìm khoảng cực đại với mỗi $c \in \mathbb{R}$. Với những $c$ nào thì nghiệm tồn tại trên toàn bộ $\mathbb{R}$?
:::

::: exercise exr:exu-abs-lipschitz {level=1}
Chứng minh rằng $f(t, y) = |y|$ thỏa một điều kiện Lipschitz theo $y$ trên $\mathbb{R}^2$, dù nó không khả vi trên đường thẳng $y = 0$. Tìm mọi nghiệm của $y' = |y|$ với $y(0) = c$.
:::

::: exercise exr:exu-flow-scalar {level=1}
Tìm dòng $\varphi_t$ của $x' = x$ trên $\mathbb{R}$ và của $x' = -x + 1$ trên $\mathbb{R}$. Kiểm tra @eq:exu-group, và tìm các quỹ đạo và các điểm cân bằng của cả hai.
:::

::: exercise exr:exu-tan-interval {level=2}
Tìm nghiệm cực đại của $y' = 1 + y^2$ với $y(t_0) = y_0$ và khoảng cực đại của nó. Chứng minh rằng độ dài của khoảng là $\pi$ với mọi điểm ban đầu, và so sánh nó với khoảng của @thm:exu-picard-lindelof cho hộp tốt nhất quanh $(t_0, 0)$.
:::

::: exercise exr:exu-t2-y2 {level=2}
Chứng minh rằng không có nghiệm nào của $y' = t^2 + y^2$ tồn tại trên toàn bộ $\mathbb{R}$. Chứng minh rằng khoảng cực đại của mỗi nghiệm nằm trong $(-1 - \pi, 1 + \pi)$. Gợi ý: với $|t| \ge 1$, so sánh với $y' = 1 + y^2$, và xét $\arctan y$.
:::

::: exercise exr:exu-sin-global {level=2}
Chứng minh rằng mỗi nghiệm của $x' = \sin x + t$ tồn tại trên toàn bộ $\mathbb{R}$, và hai nghiệm có giá trị khác nhau tại $t = 0$ không bao giờ gặp nhau. Điều đó có còn đúng với $x' = \sin(x^2) + t^3$ không?
:::

::: exercise exr:exu-flow-matrix {level=2}
Cho $A$ là một ma trận $n \times n$. Dùng @thm:lsys-exp-solution, chứng minh rằng dòng của $\mathbf{x}' = A\mathbf{x}$ là $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$. Sau đó dùng @thm:exu-flow để chứng minh lại $e^{(t + s)A} = e^{tA}e^{sA}$. Chứng minh này dùng những sự kiện nào về $e^{tA}$?
:::

::: exercise exr:exu-log-lipschitz {level=2}
Cho $f(y) = -y\log|y|$ với $y \ne 0$ và $f(0) = 0$.

1. Chứng minh rằng $|f(y) - f(z)| \le 3|y - z| \log(1/|y - z|)$ với $|y|, |z| \le e^{-2}$ và $y \ne z$. Gợi ý: với $y$ và $z$ cùng dấu, viết $f(y) - f(z)$ thành một tích phân của $f'$, và dùng việc $|\log s|$ giảm trên $(0, 1)$.
2. Từ @thm:exu-osgood, suy ra rằng $y = 0$ là nghiệm duy nhất của $y' = f(y)$ đi qua một điểm của đường thẳng $y = 0$.
3. Giải $y' = f(y)$ với $y(0) = y_0 > 0$ bằng phép thế $u = \log y$. Chứng minh rằng nghiệm tồn tại với mọi $t$, không bao giờ tới $0$, và dần tới $1$ khi $t \to \infty$.
:::

::: exercise exr:exu-sqrt-nonunique {level=2}
Tìm mọi nghiệm của $y' = \sqrt{|y|}$ với $y(0) = 0$, và mọi nghiệm với $y(0) = -1$. Chứng minh rằng bài toán với $y(0) = -1$ có đúng một nghiệm trên $(-\infty, 2)$, nhưng có vô hạn nghiệm trên $\mathbb{R}$.
:::

::: exercise exr:exu-hard-spring {level=2}
Viết $x'' = -x - x^3$ thành một hệ, và chứng minh rằng $H = \tfrac12 y^2 + \tfrac12 x^2 + \tfrac14 x^4$ là một tích phân đầu. Chứng minh rằng các tập mức của nó là compact, và suy ra rằng mọi nghiệm tồn tại với mọi thời gian. Vế phải có thỏa điều kiện tăng trưởng của @prop:exu-linear-growth không?
:::

::: exercise exr:exu-blowup-compute {level=2 compute=true}
Theo dõi nghiệm của $y' = y^2 - t$ với $y(0) = 1$ bằng phương pháp Runge-Kutta cổ điển cho tới khi nó bùng nổ, và ước lượng thời điểm bùng nổ tới bốn chữ số. Gần điểm bùng nổ, bước phải co lại, hoặc chương trình phải chuyển sang $w = 1/y$: hãy suy ra phương trình cho $w$ và dùng nó. Làm lại với $y(0) = 0.8$ và $y(0) = 0.75$. Điều gì xảy ra với thời điểm bùng nổ khi $y(0)$ tiến tới $0.7290$, giá trị trong @fig:foe-opening?
:::

::: exercise exr:exu-lean {level=2 lean=true}
Trong Lean với Mathlib, định lý `ODE_solution_unique` nói rằng hai nghiệm của $\mathbf{x}' = \mathbf{v}(t, \mathbf{x})$ trên $[a, b]$ có cùng giá trị tại $a$ thì trùng nhau trên $[a, b]$, khi $\mathbf{v}(t, \cdot)$ Lipschitz trên một tập chứa cả hai nghiệm. Dùng nó để chứng minh rằng hai hàm $f, g \colon \mathbb{R} \to \mathbb{R}$ với $f' = f$, $g' = g$ và $f(0) = g(0)$ trùng nhau trên $[0, b]$ với mỗi $b$. Sau đó suy ra rằng một hàm với $f' = f$ và $f(0) = 1$ là $\exp$ trên $[0, b]$.
:::

::: lean exr:exu-lean
:::

::: exercise exr:exu-comparison {level=3}
Cho $f$ liên tục và Lipschitz địa phương trên $\mathbb{R}^2$, và cho $y$ là nghiệm cực đại của $y' = f(t, y)$ với $y(t_0) = b$, trên $(\omega_-, \omega_+)$.

1. Giả sử $f(t, y) \ge y^2$ với mọi $t$ và mọi $y \ge 1$, và $b \ge 1$. Chứng minh rằng $\omega_+ \le t_0 + 1/b$.
2. Giả sử $|f(t, y)| \le 1 + y^2$ ở mọi nơi. Chứng minh rằng $\omega_+ \ge t_0 + \pi/2 - \arctan|b|$.
3. Áp dụng cả hai phần cho $y' = y^2 + 1/(1 + t^2)$ với $y(0) = 1$.
:::

::: exercise exr:exu-bounded-global {level=3}
Cho $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ Lipschitz địa phương, và cho $\mathbf{x}$ là một nghiệm cực đại của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ trên $(\omega_-, \omega_+)$.

1. Chứng minh rằng nếu $\mathbf{x}$ bị chặn trên $[0, \omega_+)$ thì $\omega_+ = \infty$.
2. Chứng minh rằng nếu $\omega_+ = \infty$ và $\mathbf{x}(t) \to \mathbf{p}$ khi $t \to \infty$ thì $\mathbf{f}(\mathbf{p}) = \mathbf{0}$.
3. Cho một ví dụ về một nghiệm bị chặn với $\omega_+ = \infty$ mà không hội tụ.
:::

::: exercise exr:exu-periodic {level=3}
Cho $\mathbf{x}$ là một nghiệm cực đại của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ với $\mathbf{x}(t_1) = \mathbf{x}(t_2)$ tại một cặp $t_1 < t_2$ nào đó, và đặt $T = t_2 - t_1$. Chứng minh rằng $\mathbf{x}$ xác định trên toàn bộ $\mathbb{R}$, rằng $\mathbf{x}(t + T) = \mathbf{x}(t)$ với mọi $t$, và rằng quỹ đạo là đường cong đóng $\mathbf{x}([t_1, t_2])$. Chứng minh rằng nếu $\mathbf{x}$ không hằng thì có một $p > 0$ nhỏ nhất với $\mathbf{x}(t + p) = \mathbf{x}(t)$ với mọi $t$.
:::

::: exercise exr:exu-sublevel {level=3}
Cho $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^n$ Lipschitz địa phương.

1. Cho $H \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$ với $\nabla H \cdot \mathbf{f} \le 0$ ở mọi nơi, và giả sử mỗi tập $\{ H \le c \}$ là compact. Chứng minh rằng các tập này bất biến dương và mỗi nghiệm tồn tại với mọi $t \ge 0$.
2. Giả sử $\mathbf{x} \cdot \mathbf{f}(\mathbf{x}) < 0$ với mọi $\mathbf{x}$ có $\lVert \mathbf{x} \rVert = R$, với chuẩn Euclid. Chứng minh rằng quả cầu đóng $\bar B(\mathbf{0}, R)$ là bất biến dương.
3. Chứng minh rằng mỗi quả cầu đóng tâm $\mathbf{0}$ là bất biến dương với $x' = -x + y^2$, $y' = -y - xy$, và mỗi nghiệm tồn tại với mọi $t \ge 0$.
:::

::: exercise exr:exu-osgood-paper {level=4 source=osgood1898}
Trong bài báo năm 1898 [@osgood1898], Osgood chứng minh rằng $dy/dx = f(x, y)$ có một nghiệm với $f$ liên tục, không cần điều kiện Lipschitz, và đưa ra một điều kiện yếu hơn lên $f$ để nghiệm là duy nhất. Điều kiện của @def:exu-osgood-condition không thể làm yếu đi theo nghĩa sau. Cho $\omega$ liên tục, tăng và lõm trên $[0, \infty)$, với $\omega(0) = 0$, $\omega(r) > 0$ khi $r > 0$, và $\int_0^1 dr/\omega(r) < \infty$.

1. Chứng minh rằng $|\omega(a) - \omega(b)| \le \omega(|a - b|)$ với $a, b \ge 0$, và $f(y) = \omega(|y|)$ thỏa $|f(y) - f(z)| \le \omega(|y - z|)$.
2. Chứng minh rằng $y' = \omega(|y|)$, $y(0) = 0$ có một nghiệm dương với $t > 0$, ngoài nghiệm $y = 0$.
3. Những hàm $\omega(r) = r^\alpha$ nào thỏa @eq:exu-osgood-integral?
:::

::: exercise exr:exu-lindelof-paper {level=4 source=lindelof1894}
Picard chứng minh rằng các phép lặp của ông hội tụ trên một khoảng $|t - t_0| \le h$ với $h$ nhỏ hơn $a$, $b/M$ và $1/L$, trong đó $L$ là hằng số Lipschitz. Ghi chú của Lindelöf [@lindelof1894] bỏ được cận $1/L$. Hãy chứng minh kết quả của ông cho một phương trình trên hình chữ nhật $|t - t_0| \le a$, $|y - y_0| \le b$, với $h = \min(a, b/M)$. Chứng minh bằng quy nạp rằng các phép lặp nằm trong hình chữ nhật và
$$ |\varphi_{k+1}(t) - \varphi_k(t)| \le \frac{M L^k |t - t_0|^{k+1}}{(k + 1)!} , $$
và suy ra sự hội tụ đều. So sánh với chuẩn có trọng của N3 (@def:cmap-weighted-norm), chuẩn này đạt được cùng khoảng đó.
:::
