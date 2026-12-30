---
title: Lời giải
source: content/C24-control-theory/01-feedback/solutions.md
source_hash: "f33cbda7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fbck-opening
1. $\lambda = \sqrt{9.81 / 2} = 2.2147$ trên giây, nên $1 / \lambda = 0.452$ s, và thời gian là $\operatorname{arccosh} 1000 / \lambda = 7.601 / 2.2147 = 3.43$ s.
2. Vòng kín là $\theta'' = \lambda^2 \theta - a / \ell = -\theta - 2 \theta'$, nên $\theta'' + 2 \theta' + \theta = 0$, và đa thức đặc trưng có nghiệm kép $-1$. Khi đó $\theta(t) = \theta_0 (1 + t) e^{-t}$.
3. Cả hai góc đều tuân theo $\theta'' = \lambda^2 \theta - a / \ell$ với cùng một $a$. Số hạng $a / \ell$ triệt tiêu trong hiệu, nên $e'' = \lambda^2 e$.
:::

::: answer chk:fbck-systems
1. $x(t) = 1 - e^{-t}$ trên $[0, 1]$ và $x(t) = (e - 1) e^{-t}$ với $t \ge 1$. Tại $t = 1$, đạo hàm trái là $e^{-1}$ và đạo hàm phải là $e^{-1} - 1$, nên $x$ không có đạo hàm tại đó.
2. Có. Với $|v| \le r$ ta được $|x v^2| \le r^2 |x| \le r^2 (1 + |x|)$, nên $c_r = r^2$ dùng được.
3. $J_{\max} = [0, \pi / 2)$, vì $\tan t \to \infty$ khi $t \to \pi / 2$.
:::

::: answer chk:fbck-endpoint
1. $E_T(0, u) = \int_0^T e^{-(T - s)} u(s) \, ds$. Ánh xạ này tuyến tính theo $u$, nên $D E_T(0, u)(0, v) = \int_0^T e^{-(T - s)} v(s) \, ds$, đúng như @eq:fbck-endpoint-derivative cho với $\Phi(T, s) = e^{-(T - s)}$ và $B = 1$.
2. Khi đó $z(t) \le 0 \cdot e^{\int_0^t \beta} = 0$, và $z \ge 0$, nên $z = 0$.
3. $x_k(T) = \exp \int_0^T u_k^2 = e^{1/k}$ với $T \ge 1/k$, nên $x_k(T) \to 1$. Đây là điểm cuối của $u = 0$, và $u_k \to 0$ trong $L^1$, như @prop:fbck-continuity đòi hỏi.
:::

::: answer chk:fbck-linear
1. Ở đây $A^2 = 0$, nên $A_d = I + h A = \begin{bmatrix} 1 & 0.5 \\ 0 & 1 \end{bmatrix}$ và $B_d = (h^2 / 2, h)^T = (0.125, 0.5)^T$.
2. Tại $(0, 0)$: $A = 1 - 3 \cdot 0^2 = 1$ và $B = 1$, nên $x' = x + u$. Tại $(1, 0)$, nơi $f(1, 0) = 0$: $A = 1 - 3 = -2$ và $B = 1$.
3. $A_d = e^{-h}$ và $B_d = \int_0^h e^{-s} \, ds = 1 - e^{-h}$.
:::

::: answer chk:fbck-feedback
1. Vòng kín là $x' = -2 x + d$, nên $x \to d / 2$.
2. Ở đây $a = -1$, $b = 1$ và $\kappa = 0$, nên $b \kappa > a$ đúng. Khi đó @prop:fbck-integral đòi hỏi $\kappa_I > 0$.
3. Theo chứng minh của @prop:fbck-integral, $x$ chạy qua các nghiệm của $x'' + p x' + q x = 0$ với $p = b \kappa - a$ và $q = b \kappa_I$. Vậy $s^2 + p s + q$ phải là đa thức Hurwitz. Với $q = 0$, đa thức này có nghiệm $0$, và các hằng số $x = c$ là những nghiệm của phương trình không dần tới $0$. Với $q < 0$, đa thức có một nghiệm thực dương, và các nghiệm của phương trình tăng.
:::

::: answer chk:fbck-routh
1. Ở đây $a_1 = 3$, $a_2 = 3$ và $a_3 = 1$, nên $\Delta_1 = 3$, $\Delta_2 = 9 - 1 = 8$ và $\Delta_3 = a_3 \Delta_2 = 8$. Mọi định thức con đều dương, và đa thức là đa thức Hurwitz. Thật vậy, nó bằng $(s + 1)^3$.
2. Phép kiểm tra với $n = 3$ đòi hỏi $K > 0$ và $2 \cdot 3 > K$, nên $0 < K < 6$.
3. Đa thức không có bậc, và mỗi số là một nghiệm của nó. Vậy các nghiệm của $p_k$ không cần đi theo điều gì: $p_k = (s - c) / k$ dần tới $0$ với mỗi $c$ cố định, và nghiệm của nó là $c$.
:::

::: answer chk:fbck-limits
1. Các điểm xuất phát với $|x^0| < 1/2$, theo @prop:fbck-bounded với $a = 2$. Với $x^0 = 0.25$, thời gian là $T = \frac12 \ln \frac{1}{1 - 0.5} = \frac12 \ln 2 = 0.34657$.
2. Không. Ở đây $a \tau = 2 \ge 1$, nên theo @prop:fbck-delay, mỗi $\kappa$ thực để lại một nghiệm $e^{\lambda t}$ với $\operatorname{Re} \lambda \ge 0$.
3. $g(0) = 0 - a + \kappa e^0 = \kappa - a = 0$. Mệnh đề đòi hỏi $a < \kappa < 1 / \tau$, và $\kappa = a$ không nằm trong khoảng này. Vậy nghiệm $\lambda = 0$ của $g$ chỉ cho thấy rằng cận $\kappa > a$ là cần thiết.
:::

::: answer chk:fbck-map
1. Hàng thứ hai, “Có tìm được trạng thái từ đầu ra không?”, của Chương 3. Khi chỉ đo góc, luật điều khiển của Mục 1.1 còn cần tốc độ thay đổi $\theta'$ của góc. Một luật điều khiển còn giữ xe ở gần điểm xuất phát của nó thì cần vị trí và vận tốc của xe. Vậy trước hết ta phải tìm trạng thái.
2. Hàng thứ sáu, “Nếu mô hình sai thì sao?”. Mô hình $x' = a x + u$ không có độ trễ, vòng thật thì có, và @prop:fbck-delay chỉ ra rằng sai số này có thể biến một vòng ổn định thành một vòng không ổn định.
:::

## Bài tập

::: solution exr:fbck-spring
Với $x = (y, y')$, ta được $x_1' = x_2$ và $x_2' = (F - k x_1 - c x_2) / m$. Vậy
$$ A = \begin{bmatrix} 0 & 1 \\ -k / m & -c / m \end{bmatrix} , \quad B = \begin{bmatrix} 0 \\ 1 / m \end{bmatrix} , \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix} , \quad D = 0 . $$
:::

::: solution exr:fbck-time-constant
1. $x(t) = 1 - e^{-t / 4}$. Nó đạt tới $0.95$ khi $e^{-t/4} = 0.05$, tại $t = 4 \ln 20 = 11.98$ s.
2. Giới hạn là $0.9$. Một sai số $10$ phần trăm trong độ lợi cho một sai số $10$ phần trăm trong kết quả, vì không có gì trong vòng hở nhìn vào $x$.
:::

::: solution exr:fbck-gain
Vòng kín là $x' = (2 - \kappa) x$, nên mỗi nghiệm dần tới $0$ khi và chỉ khi $\kappa > 2$. Tốc độ $10$ cần $\kappa - 2 = 10$, nên $\kappa = 12$. Với hệ thật, $x' = (2 - 0.9 \cdot 12) x = -8.8 x$, và vòng vẫn tắt dần, chậm hơn một chút.
:::

::: solution exr:fbck-sample-scalar
$A_d = e^{a h}$. Với $a \ne 0$, $B_d = \int_0^h e^{a s} \, ds = (e^{a h} - 1) / a$. Với $a = 0$, $B_d = h$. Vì $e^{a h} = 1 + a h + O(a^2)$ khi $a \to 0$, ta có $(e^{a h} - 1) / a \to h$.
:::

::: solution exr:fbck-three-polys
- $s^2 + 3 s + 2$: $\Delta_1 = 3$ và $\Delta_2 = a_2 \Delta_1 = 6$, nên đây là đa thức Hurwitz. Các nghiệm là $-1$ và $-2$.
- $s^3 + s^2 + s + 1$: $\Delta_2 = a_1 a_2 - a_3 = 0$, nên đây không phải là đa thức Hurwitz. Nó bằng $(s + 1)(s^2 + 1)$, với các nghiệm $\pm i$ trên trục ảo.
- $s^3 + 4 s^2 + 5 s + 2$: $\Delta_1 = 4$, $\Delta_2 = 20 - 2 = 18$ và $\Delta_3 = 2 \cdot 18 = 36$, nên đây là đa thức Hurwitz. Nó bằng $(s + 1)^2 (s + 2)$.
:::

::: solution exr:fbck-pendulum
Với $x = (\theta, \theta')$, hệ là $x_1' = x_2$, $x_2' = -(g / \ell) \sin x_1 - c x_2 + u$. Cả hai điểm đều là điểm cân bằng với $u = 0$, và tại cả hai điểm ta có $B = (0, 1)^T$. Đạo hàm của $-(g / \ell) \sin x_1$ là $-(g / \ell) \cos x_1$, bằng $-g / \ell$ tại $0$ và bằng $g / \ell$ tại $\pi$. Vậy
$$ A_{\mathrm{bottom}} = \begin{bmatrix} 0 & 1 \\ -g / \ell & -c \end{bmatrix} , \qquad A_{\mathrm{top}} = \begin{bmatrix} 0 & 1 \\ g / \ell & -c \end{bmatrix} . $$
Đa thức đặc trưng tại điểm cao nhất là $\lambda^2 + c \lambda - g / \ell$. Tích các nghiệm của nó là $-g / \ell < 0$, nên các nghiệm này là thực và trái dấu, và một nghiệm dương.
:::

::: solution exr:fbck-same-endpoint
Theo @eq:fbck-linear-solution, $x(T) = \int_0^T e^{T - s} u(s) \, ds$. Với $k = 1, 2, \dots$, đặt $v_k(s) = e^s \sin(2 \pi k s / T)$. Khi đó $\int_0^T e^{T - s} v_k(s) \, ds = e^T \int_0^T \sin(2 \pi k s / T) \, ds = 0$. Vậy mỗi điều khiển $u + c v_k$ với $c \in \mathbb{R}$ có cùng điểm cuối với $u$. Các điều khiển này bị chặn và đo được, nên chúng chấp nhận được, và chúng đôi một khác nhau.
:::

::: solution exr:fbck-nowhere-c1
Mỗi tổng riêng là một hàm bậc thang, và chuỗi hội tụ đều vì $\sum_j 2^{-j} = 1$. Vậy $u$ đo được, không giảm và có giá trị trong $[0, 1]$, và $u$ chấp nhận được. Theo @prop:fbck-linear với $A = 0$ và $b = u$, nghiệm là $x(t) = \int_0^t u$, và @thm:ldiff-ftc cho $x' = u$ hầu khắp nơi.

Cố định $j$ và đặt $q = q_j$. Với $t > q$, tổng $u(t)$ chứa số hạng $2^{-j}$ và mọi số hạng có $q_i \le q$. Các số hạng còn lại của $u(t)$ có $q < q_i < t$. Cho $N \ge 1$. Với $t$ gần $q$ hơn mỗi $q_i \ne q$ có $i \le N$, các số hạng này đều có $i > N$, và tổng của chúng không vượt quá $2^{-N}$. Vậy $u(q+) = \sum_{q_i \le q} 2^{-i}$, và tương tự $u(q-) = \sum_{q_i < q} 2^{-i}$. Do đó $u(q+) - u(q-) = 2^{-j}$.

Vì $u$ không giảm, $u(q+) \le u(s) \le u(q + h)$ với $q < s < q + h$. Vậy
$$ u(q+) \le \frac{x(q + h) - x(q)}{h} \le u(q + h) \to u(q+) \quad (h \downarrow 0) , $$
và đạo hàm phải của $x$ tại $q$ là $u(q+)$. Tương tự, đạo hàm trái là $u(q-)$. Hai đạo hàm này khác nhau một lượng $2^{-j}$, nên $x$ không có đạo hàm tại $q$. Các điểm hữu tỉ trù mật trong $(0, 1)$.
:::

::: solution exr:fbck-actuator
1. Vòng kín là tuyến tính với hệ số hằng và một đầu vào hằng, nên các nghiệm của nó trơn. Từ $T v' = -v - \kappa x - \kappa_I z$ và $b v = x' - a x - d$, ta được
$$ T x'' = a T x' + b T v' = a T x' - x' + a x + d - b \kappa x - b \kappa_I z . $$
Lấy đạo hàm thêm một lần và dùng $z' = x$ và $d' = 0$:
$$ T x''' + (1 - a T) x'' + (b \kappa - a) x' + b \kappa_I x = 0 . $$
2. Trước hết, mỗi bộ ba $(y_0, y_1, y_2)$ là $(x(0), x'(0), x''(0))$ với một $x(0)$, $v(0)$ và $d$ nào đó, với $z(0) = 0$. Thật vậy, $x'(0) = a x(0) + b v(0) + d$ và $T x''(0) = a T x'(0) - b v(0) - b \kappa x(0)$. Lấy $x(0) = y_0$, rồi lấy $v(0)$ từ phương trình thứ hai, rồi lấy $d$ từ phương trình thứ nhất; điều này làm được vì $b \ne 0$. Vậy các nghiệm $x$ đúng là các nghiệm của phương trình ở phần 1. Theo @thm:lsys-order-n-basis, chúng là các tổ hợp của các hàm $t^j e^{\lambda t}$ với $\lambda$ là các nghiệm của đa thức đặc trưng, nên mọi nghiệm của phương trình dần tới $0$ khi và chỉ khi đa thức là đa thức Hurwitz. Một nghiệm $\lambda$ của đa thức với $\operatorname{Re} \lambda \ge 0$ cho nghiệm thực $\operatorname{Re} e^{\lambda t}$ của phương trình, và nghiệm này không dần tới $0$. Sau khi chia cho $T$, phép kiểm tra với $n = 3$ của Mục 1.6 đòi hỏi $(1 - a T) / T > 0$, $b \kappa_I / T > 0$ và $(1 - a T)(b \kappa - a) / T^2 > b \kappa_I / T$. Đây là bốn điều kiện, và $b \kappa > a$ suy ra từ điều kiện cuối cùng với hai điều kiện đầu.
3. Ở đây $1 - a T = 0.9$ và $b \kappa - a = 2$, nên $0 < \kappa_I < 18$. Tại $\kappa_I = 18$, đa thức là $0.1 (s + 9)(s^2 + 20)$, và $x$ dao động với $\omega = \sqrt{20} = 4.47$ mà không tắt dần. Khi động cơ không phản ứng chậm, @prop:fbck-integral cho phép mọi $\kappa_I > 0$.
:::

::: solution exr:fbck-positive-coeffs
Đa thức bằng $(s^5 - 1)/(s - 1)$, nên các nghiệm của nó là $e^{2 \pi i k / 5}$ với $k = 1, 2, 3, 4$. Với $k = 1$ và $k = 4$, phần thực là $\cos(2 \pi / 5) = 0.309 > 0$. Các định thức con là $\Delta_1 = 1$ và $\Delta_2 = a_1 a_2 - a_0 a_3 = 1 - 1 = 0$, nên $\Delta_2$ không dương.
:::

::: solution exr:fbck-pendulum-sampled
Với $\omega = \sqrt{9.81} = 3.1321$ và $\omega h = 0.31321$, @prop:fbck-sampling cho
$$ A_d = \begin{bmatrix} \cos \omega h & \sin(\omega h) / \omega \\ -\omega \sin \omega h & \cos \omega h \end{bmatrix} = \begin{bmatrix} 0.9513 & 0.0984 \\ -0.9650 & 0.9513 \end{bmatrix} , $$
và $B_d = ((1 - \cos \omega h) / \omega^2, \sin(\omega h) / \omega)^T = (0.0050, 0.0984)^T$. Định thức là $\cos^2 \omega h + \sin^2 \omega h = 1$; với các phần tử đã làm tròn, nó là $0.90497 + 0.09496 = 0.99993$.
:::

::: solution exr:fbck-affine
1. Ánh xạ $(x, u) \mapsto G(x) u$ là một tổng các tích $G_{ij}(x) u_j$ của các hàm thuộc lớp $C^1$, nên $f$ thuộc lớp $C^1$. Dọc theo một nghiệm, $A(s) = D g(x(s)) + \sum_j u_j(s) \, D G_j(x(s))$, trong đó $G_j$ là cột $j$ của $G$, và $B(s) = G(x(s))$.
2. Phương trình là $x' = (u - 1) x$, nên $E_T(\xi, u) = \xi \exp(-T + \int_0^T u)$. Đạo hàm của nó tại $(1, 0)$ theo hướng $(\eta, v)$ là $e^{-T} \eta + e^{-T} \int_0^T v$. Mặt khác, $x(s) = e^{-s}$, $A(s) = -1$, $B(s) = e^{-s}$ và $\Phi(T, s) = e^{-(T - s)}$. Vậy @eq:fbck-endpoint-derivative cho $e^{-T} \eta + \int_0^T e^{-(T - s)} e^{-s} v(s) \, ds$, cùng một giá trị.
:::

::: solution exr:fbck-quadratic-bounded
Cho $x^0 \le 1$ và lấy $u = -1$, nên $x' = x^2 - 1$. Các hằng số $1$ và $-1$ là nghiệm, và theo phần 1 của @thm:fbck-caratheodory, không nghiệm nào khác gặp chúng. Vậy một nghiệm xuất phát từ $(-1, 1)$ ở lại trong $(-1, 1)$, và một nghiệm xuất phát từ $(-\infty, -1)$ tăng và ở lại trong $[x^0, -1)$. Trong mỗi trường hợp, nghiệm ở lại trong một tập compact, nên theo phần 3 của @thm:fbck-caratheodory, nó sống trên $[0, \infty)$ và bị chặn.

Cho $x^0 > 1$, và cho $x$ là nghiệm với một điều khiển nào đó. Đặt $t^* = \frac12 \ln \frac{x^0 + 1}{x^0 - 1}$ và $w(t) = \coth(t^* - t)$ với $0 \le t < t^*$. Khi đó $w(0) = x^0$, $w' = w^2 - 1$, và $w \to \infty$ khi $t \to t^*$. Trên khoảng chung, $z = x - w$ liên tục tuyệt đối với $z(0) = 0$ và $z' = x^2 + u - w^2 + 1 \ge (x + w) z$ hầu khắp nơi. Với $m(t) = \exp(-\int_0^t (x + w))$, ta được $(m z)' \ge 0$, nên $z \ge 0$ và $x \ge w$. Vậy hoặc thời gian sống của $x$ kết thúc trước $t^*$, hoặc $x(t) \to \infty$ khi $t \to t^*$. Trong cả hai trường hợp, $x$ không phải là một nghiệm bị chặn trên $[0, \infty)$.
:::

::: solution exr:fbck-hurwitz-four
@thm:fbck-routh với $n = 4$ cho: $p$ là đa thức Hurwitz khi và chỉ khi $a_1 > 0$ và
$$ q = p - \frac{a_0}{a_1} s O(s) = p - \frac{a_0}{a_1} (a_1 s^4 + a_3 s^2) = a_1 s^3 + b_1 s^2 + a_3 s + a_4 , \qquad b_1 = \frac{a_1 a_2 - a_0 a_3}{a_1} , $$
là đa thức Hurwitz. Phép kiểm tra với $n = 3$, sau khi chia cho hệ số cao nhất $a_1 > 0$, đòi hỏi $b_1 > 0$, $a_4 > 0$ và $b_1 a_3 > a_1 a_4$. Nhân với $a_1$, ta được $a_1 a_2 - a_0 a_3 > 0$, $a_4 > 0$ và $a_3 (a_1 a_2 - a_0 a_3) - a_1^2 a_4 > 0$. Các định thức con của $H(p)$ là $\Delta_1 = a_1$, $\Delta_2 = a_1 a_2 - a_0 a_3$, $\Delta_3 = a_3 \Delta_2 - a_1^2 a_4$ và $\Delta_4 = a_4 \Delta_3$, nên bốn điều kiện nói rằng các định thức con này dương.
:::

::: solution exr:fbck-weak
1. Ở đây $|u_k| \le 1$, nên $r = 1$ dùng được. Cho $F_k(t) = \int_0^t u_k$. Trên mỗi khoảng $[j / k, (j + 1) / k]$, hàm $F_k$ tăng từ $0$ tới $1 / (2 k)$ rồi giảm về $0$, nên $0 \le F_k \le 1 / (2 k)$. Do đó $|\int_a^b u_k| = |F_k(b) - F_k(a)| \le 1 / (2 k) \to 0$.
2. $u_k^2 = 1$ hầu khắp nơi, nên $x_k(T) = T$ với mỗi $k$, trong khi $u = 0$ cho $x(T) = 0$.
3. Vì $|g(y) + G(y) v| \le |g(0)| + \lVert G(0) \rVert r + L (1 + r) |y|$ với $|v| \le r$, @cor:fbck-linear-growth cho các nghiệm trên $[0, T]$. Trừ các phương trình tích phân cho nhau:
$$ x_k(t) - x(t) = \int_0^t ( (g(x_k) - g(x)) + (G(x_k) - G(x)) u_k ) + w_k(t) , $$
trong đó
$$ w_k(t) = \int_0^t G(x(s)) (u_k - u)(s) \, ds . $$
Tích phân thứ nhất không vượt quá $L (1 + r) \int_0^t |x_k - x|$. Ta chỉ ra rằng $\max_t |w_k(t)| \to 0$. Cho $\varepsilon > 0$. Hàm $G \circ x$ liên tục đều trên $[0, T]$, nên có một hàm bậc thang $S$ với $\lVert G(x(s)) - S(s) \rVert \le \varepsilon$. Với mỗi $t$, tích phân của $S (u_k - u)$ trên $[0, t]$ là một tổng hữu hạn các ma trận nhân với các tích phân của $u_k - u$ trên các khoảng, và nó dần tới $0$. Phần còn lại không vượt quá $2 r T \varepsilon$. Vậy $w_k(t) \to 0$ với mỗi $t$. Ngoài ra $|w_k(t) - w_k(t')| \le 2 r M |t - t'|$ với $M = \max \lVert G \circ x \rVert$. Lấy một lưới trên $[0, T]$ với bước $\delta$. Giá trị lớn nhất trên lưới dần tới $0$, và giữa các điểm lưới, $w_k$ thay đổi không quá $2 r M \delta$. Vậy $\max_t |w_k(t)| \to 0$. Bây giờ @lem:fbck-gronwall cho $|x_k(t) - x(t)| \le \max |w_k| \, e^{L (1 + r) T} \to 0$.
:::

::: solution exr:fbck-lipschitz-bound
Cho $z = |x - y|$, một hàm liên tục. Theo @eq:fbck-integral-form cho cả hai nghiệm, $z(t) \le z(t_0) + \int_{t_0}^t L z$. Áp dụng @lem:fbck-gronwall cho $z(t_0 + \cdot)$ trên $[0, t_1 - t_0]$ với $\alpha = z(t_0)$ và $\beta = L$, ta được $z(t) \le z(t_0) e^{L (t - t_0)}$. Với $x' = L x + u$, hiệu của hai nghiệm thỏa $e' = L e$, nên $e(t) = e^{L (t - t_0)} e(t_0)$, và cận trở thành đẳng thức. Với $x' = -L x + u$, cùng hằng số $L$ đó dùng được, nhưng $|e(t)| = e^{-L (t - t_0)} |e(t_0)|$, nhỏ hơn cận một thừa số $e^{-2 L (t - t_0)}$.
:::

::: solution exr:fbck-lean-quadratic
Nếu $b > 0$, $c > 0$ và $z = \mu + i \omega$ là một nghiệm, thì phần ảo cho $\omega (2 \mu + b) = 0$. Nếu $\mu \ge 0$, thì $\omega = 0$ và $\mu^2 + b \mu + c > 0$, điều này sai. Ngược lại, với $b^2 \ge 4 c$, hai nghiệm thực đều âm, nên tổng $-b$ của chúng âm và tích $c$ của chúng dương. Với $b^2 < 4 c$, ta được $c > 0$, và nghiệm $-b/2 + i \sqrt{4 c - b^2}/2$ cho $b > 0$.

```lean
import Mathlib

/-- All complex roots of `s ^ 2 + b * s + c` have a negative real part
exactly when `b > 0` and `c > 0`. -/
theorem quadratic_hurwitz (b c : ℝ) :
    (∀ z : ℂ, z ^ 2 + (b : ℂ) * z + (c : ℂ) = 0 → z.re < 0) ↔ (0 < b ∧ 0 < c) := by
  constructor
  · intro h
    by_cases hD : 0 ≤ b ^ 2 - 4 * c
    · -- two real roots
      set s := Real.sqrt (b ^ 2 - 4 * c) with hs_def
      have hs : s ^ 2 = b ^ 2 - 4 * c := Real.sq_sqrt hD
      have hs0 : 0 ≤ s := Real.sqrt_nonneg _
      have root : ∀ r : ℝ, r ^ 2 + b * r + c = 0 → r < 0 := by
        intro r hr
        have hz : ((r : ℂ)) ^ 2 + (b : ℂ) * r + (c : ℂ) = 0 := by
          have : ((r : ℂ)) ^ 2 + (b : ℂ) * r + (c : ℂ) = ((r ^ 2 + b * r + c : ℝ) : ℂ) := by
            push_cast; ring
          rw [this, hr]; simp
        simpa using h r hz
      have h1 := root ((-b + s) / 2) (by linear_combination (1 / 4 : ℝ) * hs)
      have h2 := root ((-b - s) / 2) (by linear_combination (1 / 4 : ℝ) * hs)
      refine ⟨by linarith, ?_⟩
      have : c = ((-b + s) / 2) * ((-b - s) / 2) := by linear_combination (1 / 4 : ℝ) * hs
      rw [this]
      exact mul_pos_of_neg_of_neg h1 h2
    · -- a pair of complex roots
      rw [not_le] at hD
      set s := Real.sqrt (4 * c - b ^ 2) with hs_def
      have hs : s ^ 2 = 4 * c - b ^ 2 := Real.sq_sqrt (by linarith)
      have hz : (⟨-b / 2, s / 2⟩ : ℂ) ^ 2 + (b : ℂ) * ⟨-b / 2, s / 2⟩ + (c : ℂ) = 0 := by
        apply Complex.ext
        · simp [pow_two]
          linear_combination (-1 / 4 : ℝ) * hs
        · simp [pow_two]
          ring
      have := h _ hz
      simp at this
      constructor
      · linarith
      · nlinarith [sq_nonneg b]
  · rintro ⟨hb, hc⟩ z hz
    have hre := congrArg Complex.re hz
    have him := congrArg Complex.im hz
    simp [pow_two] at hre him
    by_contra hneg
    rw [not_lt] at hneg
    have hy : z.im = 0 := by
      have : z.im * (2 * z.re + b) = 0 := by linarith
      rcases mul_eq_zero.mp this with h0 | h0
      · exact h0
      · linarith
    rw [hy] at hre
    nlinarith
```
:::
