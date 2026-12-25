---
title: "Công thức Hopf-Lax"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/07-phj-hopf-lax.md
source_hash: "69787a46"
translator: agent
reviewed_by: ""
---

Một đường đi với vận tốc không đổi từ điểm $y$ tại thời điểm $0$ tới điểm $x$ tại thời điểm $t$ có vận tốc $q = \frac{x - y}{t}$. Dọc theo đường đi đó, giá trị tăng từ $g(y)$ với tốc độ $L(q)$. Lửa chọn đường tốt nhất trong mọi đường đi, nên ta lấy cực tiểu theo $y$.

Trong mục này $H$ lồi và siêu tuyến tính, $L$ là Lagrangian @eq:phj-lagrangian của nó, và $g$ là Lipschitz với hằng số $K$. **Công thức Hopf-Lax** là
$$ u(x, t) = \min_{y \in \mathbb{R}^n} \Big\{ tL\Big( \frac{x - y}{t} \Big) + g(y) \Big\} \quad (t > 0) , \qquad u(x, 0) = g(x) . $$ {#eq:phj-hopf-lax}

::: theorem thm:phj-hopf-lax (Công thức Hopf-Lax) {lean="none: Mathlib has no Hopf-Lax formula and no Legendre transform"}
Cho $H \colon \mathbb{R}^n \to \mathbb{R}$ lồi và siêu tuyến tính, cho $g$ là Lipschitz với hằng số $K$, và cho $u$ được định nghĩa bởi @eq:phj-hopf-lax.

1. Có một số $R$ chỉ phụ thuộc vào $H$ và $K$ sao cho cực tiểu tồn tại và mọi điểm cực tiểu $y$ thỏa mãn $|x - y| \le Rt$.
2. Với $0 \le s < t$ và $x \in \mathbb{R}^n$,
$$ u(x, t) = \min_{y \in \mathbb{R}^n} \Big\{ (t - s)L\Big( \frac{x - y}{t - s} \Big) + u(y, s) \Big\} . $$ {#eq:phj-steps}
3. Với $x, x' \in \mathbb{R}^n$ và $s, t \ge 0$, ta có $|u(x, t) - u(x', t)| \le K|x - x'|$ và $|u(x, t) - u(x, s)| \le C|t - s|$ với $C = \max\big( |L(0)|, \max_{|p| \le K} |H(p)| \big)$.
4. Nếu $u$ khả vi tại $(x, t)$ với $t > 0$ thì $u_t + H(\nabla u) = 0$ tại điểm này.
:::

Phần 2 là tính chất chia bước theo thời gian: ta có thể dừng tại thời điểm $s$, lấy $u(\cdot, s)$ làm dữ kiện mới, rồi đi tiếp. Theo phần 1, giá trị tại $(x, t)$ chỉ phụ thuộc vào dữ kiện trên đáy của một hình nón, như trong @fig:phj-cone.

::: figure fig:phj-cone {fig=n9-phj-cone width=0.7}
Công thức Hopf-Lax với $n = 1$, $H(p) = \frac12 p^2$ và $K = 1$, sao cho $R = 2$. Ở đây $g(y) = |y - 1|$, $x = 0$, $t = 1$, $s = \frac25$, và điểm tốt nhất là $y = 1$. Giá trị tại $(x, t)$ là cực tiểu trên các đường đi thẳng xuất phát từ các điểm $y$ của đáy $|x - y| \le Rt$. Đường đi đậm là đường tốt nhất. Tại chỗ nó cắt thời điểm $s$, nó cũng là đường tốt nhất xuất phát từ dữ kiện $u(\cdot, s)$.
:::

::: proof
Phần 1. Đặt $q = \frac{x - y}{t}$. Vì $g(y) \ge g(x) - Kt|q|$ nên giá trị ứng với $y$ ít nhất là $g(x) + t(L(q) - K|q|)$. Giá trị ứng với $y = x$ là $g(x) + tL(0)$. Vì $L$ siêu tuyến tính (@prop:phj-duality), có một số $R$ với $L(q) - K|q| > L(0)$ khi $|q| > R$. Vậy chỉ hình cầu $|x - y| \le Rt$ là đáng kể. Hàm $L$ liên tục, vì là một hàm lồi trên $\mathbb{R}^n$, và cực tiểu trên hình cầu này tồn tại.

Phần 2. Với $s = 0$, đây là định nghĩa. Cho $s > 0$. Trước hết cho $y$ là một điểm bất kỳ và cho $w$ là một điểm cực tiểu của $u(y, s)$. Vì
$$ \frac{x - w}{t} = \Big( 1 - \frac st \Big) \frac{x - y}{t - s} + \frac st \cdot \frac{y - w}{s} $$
và $L$ lồi nên $tL\big( \frac{x - w}{t} \big) \le (t - s)L\big( \frac{x - y}{t - s} \big) + sL\big( \frac{y - w}{s} \big)$. Ta cộng thêm $g(w)$ và được
$$ u(x, t) \le (t - s)L\Big( \frac{x - y}{t - s} \Big) + u(y, s) . $$ {#eq:phj-below}
Bây giờ cho $w$ là một điểm cực tiểu của $u(x, t)$, đặt $q = \frac{x - w}{t}$, và lấy điểm $y = w + sq$ trên đường đi. Khi đó $\frac{x - y}{t - s} = \frac{y - w}{s} = q$. Vậy vế phải của @eq:phj-below không vượt quá $(t - s)L(q) + sL(q) + g(w) = u(x, t)$. Do đó cực tiểu tồn tại và dấu bằng xảy ra.

Phần 3. Cho $t > 0$ và cho $y$ là một điểm cực tiểu của $u(x', t)$. Ta tịnh tiến toàn bộ đường đi một đoạn $x - x'$, tức là ta dùng $y + x - x'$ cho $u(x, t)$. Khi đó $u(x, t) \le tL\big( \frac{x' - y}{t} \big) + g(y + x - x') \le u(x', t) + K|x - x'|$. Đổi vai trò của $x$ và $x'$, ta được cận thứ nhất.

Cho $0 \le s < t$. Với $y = x$ trong @eq:phj-steps, $u(x, t) \le u(x, s) + (t - s)L(0)$. Cho chiều ngược lại, ta dùng $u(y, s) \ge u(x, s) - K|x - y|$ trong @eq:phj-steps. Điều này cho $u(x, t) \ge u(x, s) + (t - s) \min_q (L(q) - K|q|)$. Ở đây $K|q| = \max_{|p| \le K} p \cdot q$, nên $L(q) - K|q| \ge -\max_{|p| \le K} H(p)$ theo @eq:phj-young. Hai cận này cùng nhau cho hằng số $C$.

Phần 4. Cho $q \in \mathbb{R}^n$ và $h > 0$. Theo @eq:phj-below cho các thời điểm $t$ và $t + h$, $u(x + hq, t + h) \le hL(q) + u(x, t)$. Ta chia cho $h$ và cho $h \to 0$. Vì $u$ khả vi tại $(x, t)$ nên
$$ u_t + q \cdot \nabla u \le L(q) \qquad \text{với mọi } q . $$
Cực đại của $q \cdot \nabla u - L(q)$ theo $q$ là $H(\nabla u)$ theo @prop:phj-duality. Vậy $u_t + H(\nabla u) \le 0$.

Bây giờ cho $w$ là một điểm cực tiểu của $u(x, t)$ và $q = \frac{x - w}{t}$. Ta đi ngược lại dọc theo đường đi. Với $0 < h < t$, điểm $x - hq$ thỏa mãn $\frac{(x - hq) - w}{t - h} = q$, nên $u(x - hq, t - h) \le (t - h)L(q) + g(w) = u(x, t) - hL(q)$. Ta lại chia cho $h$, và cho $h \to 0$ ta được $u_t + q \cdot \nabla u \ge L(q)$. Theo @eq:phj-young, $H(\nabla u) \ge q \cdot \nabla u - L(q) \ge -u_t$. Vậy $u_t + H(\nabla u) \ge 0$.
:::

::: example ex:phj-abs (Lại hai điểm gãy)
Cho $n = 1$ và $H(p) = \frac12 p^2$, nên $L(q) = \frac12 q^2$ và $u(x, t) = \min_y \big\{ \frac{(x - y)^2}{2t} + g(y) \big\}$.

Với $g(y) = |y|$, hàm trong dấu ngoặc nhọn lồi theo $y$. Khi $x > t$, đạo hàm $\frac{y - x}{t} + 1$ của nó bằng $0$ tại $y = x - t > 0$, với giá trị $\frac t2 + x - t = x - \frac t2$. Trường hợp $x < -t$ tương tự theo tính đối xứng. Khi $|x| \le t$, cực tiểu đạt tại điểm gãy $y = 0$, với giá trị $\frac{x^2}{2t}$. Đây chính là @eq:phj-ramp.

Với $g(y) = -|y| = \min(y, -y)$, ta có thể lấy lần lượt các cực tiểu cho dữ kiện $y$ và $-y$. Chúng là $x - \frac t2$ và $-x - \frac t2$, và số nhỏ hơn là $-|x| - \frac t2$. Đây chính là @eq:phj-corner. Tại $x = 0$ có hai điểm cực tiểu, $y = t$ và $y = -t$.
:::

## Hầu hết mọi điểm

Có bao nhiêu điểm mà tại đó $u$ khả vi? Câu trả lời là định lý Rademacher [@rademacher1919].

::: proposition prop:phj-rademacher (Định lý Rademacher)
Cho $f \colon \mathbb{R}^m \to \mathbb{R}$ là Lipschitz. Khi đó $f$ khả vi tại hầu hết mọi điểm của $\mathbb{R}^m$.
:::

::: proof
Cho $K$ là một hằng số Lipschitz.

Bước 1: một hướng. Cố định một vectơ đơn vị $v$. Tập mọi $x$ mà tại đó $D_vf(x) = \lim_{h \to 0} \frac{f(x + hv) - f(x)}{h}$ không tồn tại là một tập Borel. Lý do là $f$ liên tục, và chỉ cần các $h$ hữu tỉ là đủ để tính giới hạn trên và giới hạn dưới. Trên mỗi đường thẳng theo hướng $v$, $f$ là một hàm Lipschitz một biến. Vậy nó liên tục tuyệt đối và khả vi hầu khắp nơi (@thm:ldiff-ftc). Sau một phép quay (@prop:cvar-rotation), định lý Tonelli (@thm:fub-tonelli) cho thấy tập đó có độ đo $0$. Nói riêng, $\nabla f = (f_{x_1}, \dots, f_{x_m})$ tồn tại hầu khắp nơi, với các thành phần có giá trị tuyệt đối không vượt quá $K$.

Bước 2: tính tuyến tính. Ta chứng minh rằng $D_vf = v \cdot \nabla f$ hầu khắp nơi. Cho $\varphi$ là một hàm trơn có giá compact. Một phép đổi biến cho
$$ \int \frac{f(x + hv) - f(x)}{h} \varphi(x) \, dx = -\int f(x) \frac{\varphi(x) - \varphi(x - hv)}{h} \, dx . $$
Khi $h \to 0$, các hàm dưới dấu tích phân hội tụ hầu khắp nơi. Với $|h| \le 1$, chúng triệt tiêu bên ngoài một tập bị chặn cố định và bị chặn bởi một hằng số trên tập đó. Theo định lý hội tụ bị trội (@thm:mct-dominated), $\int D_vf \, \varphi = -\int f \, v \cdot \nabla \varphi$. Vế phải tuyến tính theo $v$. Ta dùng cùng công thức cho các vectơ đơn vị $e_i$ và được
$$ \int D_vf \, \varphi \, dx = -\sum_i v_i \int f \varphi_{x_i} \, dx = \int v \cdot \nabla f \, \varphi \, dx . $$
Vậy $w = D_vf - v \cdot \nabla f$ bị chặn và $\int w\varphi = 0$ với mọi $\varphi$ như vậy. Với $\varphi$ là một hàm làm trơn quanh $x$, điều này nói rằng $w * \varphi_\varepsilon = 0$. Vì $w$ khả tích địa phương nên $w * \varphi_\varepsilon \to w$ hầu khắp nơi (@prop:ldiff-approximate-identity), do đó $w = 0$ hầu khắp nơi.

Bước 3: mọi hướng cùng một lúc. Cho $v_1, v_2, \dots$ là một dãy trù mật trên mặt cầu đơn vị. Với hầu hết mọi $x$, gradient tồn tại và $D_{v_k}f(x) = v_k \cdot \nabla f(x)$ với mọi $k$. Ta chứng minh rằng $f$ khả vi tại một điểm $x$ như vậy. Đặt $Q(v, h) = \frac1h (f(x + hv) - f(x)) - v \cdot \nabla f(x)$. Khi đó $|Q(v, h) - Q(v', h)| \le (K + |\nabla f(x)|)|v - v'|$. Cho $\varepsilon > 0$. Vì mặt cầu compact, có hữu hạn vectơ $v_k$ sao cho mỗi vectơ đơn vị $v$ có một trong số chúng ở khoảng cách không quá $\varepsilon$. Với hữu hạn chỉ số $k$ này, ta có $|Q(v_k, h)| < \varepsilon$ nếu $0 < |h| < \delta$. Do đó $|Q(v, h)| \le (1 + K + |\nabla f(x)|)\varepsilon$ với mọi vectơ đơn vị $v$ và $0 < |h| < \delta$. Đây chính là tính khả vi tại $x$.
:::

::: lean prop:phj-rademacher
:::

Ta mở rộng hàm $u$ của @thm:phj-hopf-lax cho $t < 0$ bởi $u(x, -t) = u(x, t)$. Theo phần 3, hàm này là Lipschitz trên $\mathbb{R}^{n+1}$. Vậy $u$ khả vi tại hầu hết mọi điểm của $\mathbb{R}^n \times (0, \infty)$, và phương trình đúng tại các điểm đó.

::: check chk:phj-hopf-lax
1. Cho $H(p) = \frac12 |p|^2$. Hãy chứng minh rằng có thể lấy $R = 2K$ trong phần 1 của định lý.
2. Hãy tính $u$ với $g(x) = b \cdot x$ và một $H$ tổng quát, rồi so sánh với nghiệm tìm bằng phương pháp đường đặc trưng.
:::
