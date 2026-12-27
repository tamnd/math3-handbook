---
title: Tích phân bất biến
source: content/N10-dynamical-systems/11-ergodic-basics/02-erg-invariant-integrals.md
source_hash: "06202fba"
translator: agent
reviewed_by: ""
---

Trong @fig:erg-two-integrals, quỹ đạo của $0.45$ cho $A_n \varphi(0.45) \to \varphi(0)$ với mọi $\varphi$, và quỹ đạo của $0.55$ cho $\varphi(1)$. Mỗi giới hạn là một quy tắc biến một hàm thành một số. Nó tuyến tính, nó $\ge 0$ trên các hàm $\ge 0$, nó cho $1$ tại hằng số $1$, và theo @eq:erg-shift nó không thay đổi khi thay $\varphi$ bằng $\varphi \circ f$. Bốn tính chất này là những tính chất quan trọng.

::: definition def:erg-invariant-integral (Tích phân bất biến)
Một **tích phân bất biến** của $f$ là một ánh xạ tuyến tính $J \colon C(X) \to \mathbb{R}$ sao cho

1. $J(\varphi) \ge 0$ mỗi khi $\varphi \ge 0$, và $J(1) = 1$;
2. $J(\varphi \circ f) = J(\varphi)$ với mọi $\varphi \in C(X)$.
:::

Vì $\|\varphi\| \pm \varphi \ge 0$, điều kiện thứ nhất cho $|J(\varphi)| \le \|\varphi\|$, nên $J$ liên tục. Tích phân Riemann là mô hình: trên đường tròn, $J(\varphi) = \int_0^1 \varphi(x) \, dx$ bất biến dưới mọi phép quay, vì phép dịch một hàm tuần hoàn không làm thay đổi tích phân của nó. Mục Liên kết giải thích cái tên này. Ở đây ta chỉ làm việc với các phiếm hàm trên $C(X)$.

::: proposition prop:erg-periodic-integral (Tích phân của một quỹ đạo tuần hoàn)
Cho $x$ là một điểm tuần hoàn chu kỳ $p$. Khi đó
$$ J_x(\varphi) = \frac1p \sum_{k=0}^{p-1} \varphi\bigl(f^k(x)\bigr) $$
là một tích phân bất biến của $f$, và $A_n \varphi(x) \to J_x(\varphi)$ với mọi $\varphi \in C(X)$. Mọi tổ hợp lồi $\sum_j t_j J_j$ của các tích phân bất biến, với $t_j \ge 0$ và $\sum_j t_j = 1$, lại là một tích phân bất biến.
:::

::: proof
$J_x$ tuyến tính, dương và $J_x(1) = 1$. Thay $\varphi$ bằng $\varphi \circ f$ dời mỗi điểm của chu trình tới điểm kế tiếp, và $f^p(x) = x$, nên tổng không đổi. Với $n = qp + r$ và $0 \le r < p$, tổng $n A_n \varphi(x)$ bằng $q p J_x(\varphi)$ cộng thêm $r$ số hạng, mỗi số hạng không quá $\|\varphi\|$. Vậy $|A_n \varphi(x) - J_x(\varphi)| \le 2p \|\varphi\| / n$. Khẳng định cuối cùng đúng vì mỗi điều kiện của @def:erg-invariant-integral được giữ nguyên qua các tổ hợp lồi.
:::

Vậy ánh xạ $S$ của @fig:erg-two-integrals có các tích phân bất biến $(1 - t) \varphi(0) + t \varphi(1)$ với $t \in [0, 1]$, và ngoài ra còn $\varphi(\frac12)$. Ánh xạ nhân đôi có một tích phân bất biến cho mỗi chu trình, và còn có tích phân $\int_0^1 \varphi \, dx$. Trên mỗi nửa của $[0, 1]$, phép thế $u = 2x$ hoặc $u = 2x - 1$ cho
$$ \int_0^1 \varphi(D x) \, dx = \frac12 \int_0^1 \varphi(u) \, du + \frac12 \int_0^1 \varphi(u) \, du = \int_0^1 \varphi(u) \, du . $$
Cách chia này cũng dùng được cho ánh xạ lều $T(y) = 1 - |2y - 1|$, ánh xạ có hai nhánh với hệ số góc $\pm 2$.

Biểu đồ tần suất của @fig:erg-histogram gợi ý thêm một tích phân bất biến nữa.

::: proposition prop:erg-logistic-density (Mật độ bất biến của ánh xạ logistic)
Tích phân suy rộng
$$ J(\varphi) = \int_0^1 \frac{\varphi(x)}{\pi \sqrt{x(1 - x)}} \, dx $$
là một tích phân bất biến của $L(x) = 4x(1 - x)$. Nó cho $J(x) = \frac12$ và $J(\cos 2\pi x) = -J_0(\pi) = 0.30424$.
:::

::: proof
Cho $h(y) = \sin^2(\pi y/2)$, một song ánh tăng của $[0, 1]$, với $L \circ h = h \circ T$ theo @prop:orb-tent-logistic. Với $x = h(y)$ ta có $dx = \pi \sin(\pi y/2) \cos(\pi y/2) \, dy = \pi \sqrt{x(1 - x)} \, dy$. Vậy với mọi $\psi \in C[0, 1]$
$$ \int_0^1 \frac{\psi(x)}{\pi \sqrt{x(1 - x)}} \, dx = \int_0^1 \psi\bigl(h(y)\bigr) \, dy , $$ {#eq:erg-change}
và tích phân suy rộng hội tụ. Với $\psi = 1$ ta được $J(1) = 1$, và $J$ tuyến tính và dương. Với $\psi = \varphi \circ L$ ta được $J(\varphi \circ L) = \int_0^1 \varphi(h(T y)) \, dy$. Số này bằng $\int_0^1 \varphi(h(y)) \, dy = J(\varphi)$, do tính bất biến của $\int_0^1 dy$ dưới $T$. Giá trị $J(x) = \frac12$ suy ra từ tính đối xứng $x \mapsto 1 - x$ của $\rho$. Với hàm côsin, $2 h(y) = 1 - \cos \pi y$, nên @eq:erg-change cho $\int_0^1 \cos(\pi - \pi \cos \pi y) \, dy = -\frac1\pi \int_0^\pi \cos(\pi \cos t) \, dt = -J_0(\pi)$.
:::

Mọi ánh xạ trong mục này đều có một tích phân bất biến. Krylov và Bogolyubov đã chứng minh rằng mọi ánh xạ đều có, bằng cách lấy giới hạn của các trung bình.

::: theorem thm:erg-krylov-bogolyubov (Krylov và Bogolyubov)
Cho $x_1, x_2, \ldots$ là các điểm của $X$, và cho $n_i \to \infty$. Tồn tại một dãy con $i_1 < i_2 < \cdots$ có tính chất là $J(\varphi) = \lim_{j \to \infty} A_{n_{i_j}} \varphi(x_{i_j})$ tồn tại với mọi $\varphi \in C(X)$. Mọi giới hạn như vậy là một tích phân bất biến của $f$. Đặc biệt, mọi ánh xạ liên tục của một không gian mêtric compact đều có một tích phân bất biến.
:::

::: proof
Theo @cor:sw-separable, không gian $C(X)$ có một dãy trù mật $\varphi_1, \varphi_2, \ldots$. Các số $A_{n_i} \varphi_1(x_i)$ nằm trong $[-\|\varphi_1\|, \|\varphi_1\|]$, nên có một dãy con của chúng hội tụ. Từ dãy con đó chọn tiếp một dãy con mà trên đó các trung bình của $\varphi_2$ hội tụ, và cứ thế tiếp tục. Dãy đường chéo, gồm số hạng thứ $j$ của dãy con thứ $j$, từ một lúc nào đó trở đi là một dãy con của mỗi dãy con ấy. Dọc theo nó, các trung bình của mọi $\varphi_m$ đều hội tụ.

Viết $a_j(\varphi)$ cho các trung bình dọc theo dãy đường chéo. Cho $\varphi \in C(X)$ và $\varepsilon > 0$, và chọn $m$ với $\|\varphi - \varphi_m\| < \varepsilon$. Khi đó $|a_j(\varphi) - a_j(\varphi_m)| < \varepsilon$ với mọi $j$, và $a_j(\varphi_m)$ hội tụ. Vậy giới hạn trên và giới hạn dưới của $a_j(\varphi)$ sai khác nhau không quá $2\varepsilon$, với mọi $\varepsilon$, và $J(\varphi) = \lim a_j(\varphi)$ tồn tại.

Mỗi $a_j$ tuyến tính và dương, và $a_j(1) = 1$, nên $J$ có các tính chất này. Theo @eq:erg-shift, $|a_j(\varphi \circ f) - a_j(\varphi)| \le 2\|\varphi\|/n_{i_j}$, số này dần tới $0$. Vậy $J(\varphi \circ f) = J(\varphi)$. Với khẳng định cuối cùng, lấy $x$ bất kỳ và $x_i = x$, $n_i = i$.
:::

Chứng minh không cho cách nào để tính $J$, và các điểm đầu khác nhau có thể cho các giới hạn khác nhau, như với $S$. Nó cũng cho thấy rằng một trung bình theo thời gian, ở nơi nó tồn tại với mọi $\varphi$, là một tích phân bất biến. Mục tiếp theo hỏi khi nào chỉ có một tích phân bất biến.

::: check chk:erg-invariant-integrals
1. Tìm mọi tích phân bất biến của ánh xạ $x \mapsto x^2$ của $[0, 1]$.
2. Vì sao chứng minh của @thm:erg-krylov-bogolyubov cần một tập trù mật đếm được thay vì toàn bộ $C(X)$ cùng một lúc?
3. $\varphi \mapsto \varphi(\frac12)$ có phải là một tích phân bất biến của ánh xạ lều không? Của $L$ thì sao?
:::
