---
title: Thời hạn vô hạn
source: content/C24-control-theory/06-linear-quadratic-regulator/04-lqrg-infinite.md
source_hash: "b21fa270"
translator: agent
reviewed_by: ""
---

Ở phần mở đầu của @sec:lqrg-finite, chi phí tốt nhất cho $x' = u$ trên $[0, T]$ là $(x^0)^2 \tanh T$, với luật điều khiển $u = -\tanh(T - t) \, x$. Khi $T \to \infty$, chi phí tiến tới $(x^0)^2$ và độ lợi tiến tới $-1$. Luật điều khiển $u = -x$ có phải là luật điều khiển tốt nhất cho chi phí $\int_0^\infty (x^2 + u^2) \, dt$ không có thời điểm cuối không? Dọc theo $u = -x$ ta có $x = x^0 e^{-t}$ và chi phí $2 \int_0^\infty (x^0)^2 e^{-2t} \, dt = (x^0)^2$. Mục này chỉ ra rằng giới hạn của các bài toán hữu hạn cho lời giải của bài toán không có thời điểm cuối.

## Bài toán và phương trình đại số

Từ đây trở đi, dữ liệu là hằng: $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, một ma trận đối xứng $Q \succeq 0$ và một ma trận đối xứng $R \succ 0$. Ta viết $G = B R^{-1} B^{\mathsf T}$, một ma trận đối xứng và nửa xác định dương. Các điều khiển là mọi $u \in L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$, tức là mọi hàm đo được $u$ bình phương khả tích trên mỗi khoảng bị chặn. Với $u$ như vậy, @prop:fbck-linear áp dụng trên mỗi $[0, T]$ cho đúng một nghiệm $x$ của $x' = Ax + Bu$, $x(0) = x^0$, trên $[0, \infty)$. Chi phí của nó là
$$ J(x^0, u) = \int_0^\infty \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt \in [0, \infty] . $$ {#eq:lqrg-infinite-cost}

::: definition def:lqrg-are (Phương trình Riccati đại số) {lean="none: Mathlib chưa có các hệ điều khiển"}
**Phương trình Riccati đại số** của dữ liệu $A, B, Q, R$ là phương trình
$$ \operatorname{Ric}(X) = A^{\mathsf T} X + X A - X G X + Q = 0 $$ {#eq:lqrg-are}
với ẩn là một ma trận đối xứng $X \in \mathbb{R}^{n \times n}$. Một nghiệm là một ma trận đối xứng $X$ với $\operatorname{Ric}(X) = 0$.
:::

Một nghiệm hằng của @eq:lqrg-riccati với $S = X$ chính là một nghiệm của @eq:lqrg-are. Với dữ liệu hằng, @eq:lqrg-riccati có dạng $-P' = \operatorname{Ric}(P)$.

## Chi phí nhỏ nhất

::: theorem thm:lqrg-infinite (Thời hạn vô hạn) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho dữ liệu là hằng như trên, và cho $(A, B)$ ổn định hóa được. Với $T > 0$, cho $P_T$ là nghiệm của @eq:lqrg-riccati trên $[0, T]$ với $S = 0$, và đặt $\Pi(T) = P_T(0)$ và $\Pi(0) = 0$.

1. Ma trận $\Pi(T)$ không giảm theo $T$, và khi $T \to \infty$ nó hội tụ tới một ma trận đối xứng $P \succeq 0$ là nghiệm của @eq:lqrg-are.
2. Với mỗi $x^0 \in \mathbb{R}^n$ và mỗi điều khiển $u \in L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$ ta có $J(x^0, u) \ge (x^0)^{\mathsf T} P x^0$. Luật điều khiển phản hồi $u = K x$ với $K = -R^{-1} B^{\mathsf T} P$ cho chi phí $(x^0)^{\mathsf T} P x^0$, và mỗi điều khiển có chi phí này đều bằng điều khiển của luật điều khiển đó hầu khắp nơi.
3. Mỗi nghiệm $\tilde P \succeq 0$ của @eq:lqrg-are thỏa $P \preceq \tilde P$. Vậy $P$ là nghiệm nửa xác định dương nhỏ nhất.
:::

Hướng chứng minh có bốn ý.

- Dữ liệu hằng làm cho các bài toán hữu hạn là các phép dịch của nhau, nên $P_T(t) = \Pi(T - t)$.
- Một thời hạn dài hơn có chi phí lớn hơn, và một luật điều khiển làm ổn định $K_0$ chặn mọi chi phí, nên $\Pi(T)$ tăng tới một giới hạn $P$.
- Nếu $\operatorname{Ric}(P) \ne 0$ thì đạo hàm của $\Pi$ có một giới hạn khác $0$, và $\Pi$ không thể hội tụ.
- Các chi phí hữu hạn chặn dưới $J$, bình phương của @eq:lqrg-square với $P' = 0$ chặn trên chi phí của $u = Kx$, và một đẳng thức hình bình hành cho tính duy nhất.

::: proof
Bước 1: tính bất biến theo thời gian. Cho $0 < T' < T$. Hàm $t \mapsto P_T(t + T - T')$ trên $[0, T']$ là nghiệm của @eq:lqrg-riccati, vì dữ liệu không phụ thuộc vào $t$, và giá trị của nó tại $T'$ là $P_T(T) = 0$. Theo tính duy nhất trong @thm:lqrg-finite, hàm này bằng $P_{T'}$. Tại $t = 0$ điều này cho $P_T(T - T') = \Pi(T')$. Vậy $P_T(t) = \Pi(T - t)$ với $0 \le t < T$, và tại $t = T$ cả hai vế đều bằng $0$. Do đó $\Pi$ thuộc lớp $C^1$ trên $(0, \infty)$ và $\Pi'(\tau) = \operatorname{Ric}(\Pi(\tau))$.

Bước 2: tính đơn điệu. Cho $T' < T$, cho $x^0 \in \mathbb{R}^n$, và cho $u$ là điều khiển tối ưu trên $[0, T]$ trong @thm:lqrg-finite. Vì $Q \succeq 0$ và $R \succ 0$ nên hàm dưới dấu tích phân của @eq:lqrg-finite-cost lớn hơn hoặc bằng $0$. Vậy
$$ (x^0)^{\mathsf T} \Pi(T) x^0 = J_T(x^0, u) \ge J_{T'}(x^0, u|_{[0, T']}) \ge (x^0)^{\mathsf T} \Pi(T') x^0 . $$
Vậy $\Pi(T') \preceq \Pi(T)$.

Bước 3: một cận. Theo @def:stbz-stabilizable, có $K_0$ sao cho $F_0 = A + B K_0$ là ma trận Hurwitz. Luật điều khiển $u = K_0 x$ cho $x(t) = e^{F_0 t} x^0$, và theo @lem:lqrg-lyapunov chi phí của nó là $(x^0)^{\mathsf T} X_0 x^0$, trong đó $X_0$ là nghiệm của $F_0^{\mathsf T} X_0 + X_0 F_0 = -(Q + K_0^{\mathsf T} R K_0)$. Chi phí trên $[0, T]$ nhỏ hơn hoặc bằng chi phí trên $[0, \infty)$, nên $\Pi(T) \preceq X_0$ với mọi $T$.

Bước 4: giới hạn. Với mỗi $\xi$, hàm $T \mapsto \xi^{\mathsf T} \Pi(T) \xi$ không giảm và bị chặn bởi $\xi^{\mathsf T} X_0 \xi$, nên nó hội tụ. Với một ma trận đối xứng $M$ ta có $2 \xi^{\mathsf T} M \eta = (\xi + \eta)^{\mathsf T} M (\xi + \eta) - \xi^{\mathsf T} M \xi - \eta^{\mathsf T} M \eta$. Với $\xi = e_i$ và $\eta = e_j$, đẳng thức này cho thấy mỗi phần tử của $\Pi(T)$ hội tụ. Cho $P$ là giới hạn. Nó đối xứng, và $0 \preceq P \preceq X_0$.

Bước 5: phương trình đại số. Đặt $M = \operatorname{Ric}(P)$. Vì $\operatorname{Ric}$ liên tục nên $\Pi'(\tau) \to M$ khi $\tau \to \infty$. Giả sử $M \ne 0$. Một ma trận đối xứng khác $0$ có một trị riêng khác $0$, nên có $\xi$ với $c = \xi^{\mathsf T} M \xi \ne 0$. Với $\tau \ge \tau_0$, số $\xi^{\mathsf T} \Pi'(\tau) \xi$ cùng dấu với $c$ và có giá trị tuyệt đối lớn hơn hoặc bằng $|c| / 2$. Khi đó $|\xi^{\mathsf T} \Pi(\tau) \xi - \xi^{\mathsf T} \Pi(\tau_0) \xi| \ge |c| (\tau - \tau_0) / 2$, và đại lượng này tiến tới $\infty$. Điều này mâu thuẫn với bước 4. Vậy $\operatorname{Ric}(P) = 0$. Điều này chứng minh phần 1.

Bước 6: cận dưới. Cho $u$ là một điều khiển và $T > 0$. Hàm dưới dấu tích phân lớn hơn hoặc bằng $0$, nên theo @thm:lqrg-finite, $J(x^0, u) \ge J_T(x^0, u|_{[0, T]}) \ge (x^0)^{\mathsf T} \Pi(T) x^0$. Cho $T \to \infty$.

Bước 7: luật điều khiển đạt được cận. Lặp lại phép tính của @eq:lqrg-square với ma trận hằng $P$. Vì $\operatorname{Ric}(P) = 0$ nên với mỗi điều khiển và với hầu hết mọi $t$
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) + x^{\mathsf T} Q x + u^{\mathsf T} R u = \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 . $$ {#eq:lqrg-square-are}
Với $u = Kx$, vế phải bằng $0$, nên $\int_0^T (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt = (x^0)^{\mathsf T} P x^0 - x(T)^{\mathsf T} P x(T) \le (x^0)^{\mathsf T} P x^0$, vì $P \succeq 0$. Cho $T \to \infty$. Cùng với bước 6, chi phí của luật điều khiển là $(x^0)^{\mathsf T} P x^0$.

Bước 8: tính duy nhất. Với các cặp hàm $w = (x, u)$ trên $[0, \infty)$, đặt $q(w) = \int_0^\infty (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt \in [0, \infty]$. Cho $u_1$ và $u_2$ đều có chi phí $c = (x^0)^{\mathsf T} P x^0$, với các nghiệm $x_1$ và $x_2$, và đặt $w_i = (x_i, u_i)$. Hàm dưới dấu tích phân là một dạng toàn phương nửa xác định dương của $(x, u)$, nên tại mỗi $t$ đẳng thức hình bình hành đúng, và sau khi lấy tích phân
$$ q\bigl( \tfrac12 (w_1 + w_2) \bigr) + q\bigl( \tfrac12 (w_1 - w_2) \bigr) = \tfrac12 q(w_1) + \tfrac12 q(w_2) = c . $$
Cặp $\frac12 (w_1 + w_2)$ là điều khiển $\frac12 (u_1 + u_2)$ cùng với nghiệm của nó từ $x^0$, nên theo bước 6 chi phí của nó lớn hơn hoặc bằng $c$. Do đó $q(\frac12 (w_1 - w_2)) = 0$, nên $\int_0^\infty (u_1 - u_2)^{\mathsf T} R (u_1 - u_2) \, dt = 0$, và $u_1 = u_2$ hầu khắp nơi. Theo bước 7, điều khiển của luật điều khiển là một điều khiển có chi phí $c$. Điều này chứng minh phần 2.

Bước 9: nghiệm nhỏ nhất. Cho $\tilde P \succeq 0$ là nghiệm của @eq:lqrg-are. Hàm hằng $\tilde P$ là nghiệm của @eq:lqrg-riccati với $S = \tilde P$. Theo @thm:lqrg-finite, $(x^0)^{\mathsf T} \tilde P x^0$ là chi phí nhỏ nhất trên $[0, T]$ với chi phí cuối $x(T)^{\mathsf T} \tilde P x(T)$. Với mỗi điều khiển, chi phí này lớn hơn hoặc bằng chi phí với $S = 0$, và chi phí đó lớn hơn hoặc bằng $(x^0)^{\mathsf T} \Pi(T) x^0$. Vậy $\Pi(T) \preceq \tilde P$ với mọi $T$, và $P \preceq \tilde P$. Điều này chứng minh phần 3.
:::

Bước 1 cũng cho biết bài toán hữu hạn trông như thế nào khi nhìn từ xa. Với $t$ cố định và $T \to \infty$, $P_T(t) = \Pi(T - t) \to P$. Vậy luật điều khiển tối ưu của một thời hạn hữu hạn dài gần với $u = Kx$ cho tới khi thời điểm cuối đến gần. @fig:lqrg-riccati cho thấy điều này với bộ tích phân kép.

::: example ex:lqrg-scalar-infinite (Một biến trạng thái)
Cho $x' = ax + bu$ với $b \ne 0$, $q > 0$ và $r > 0$. Khi đó @eq:lqrg-are có dạng $2ap - (b^2 / r) p^2 + q = 0$. Tích hai nghiệm của nó là $-qr/b^2 < 0$, nên có đúng một nghiệm dương:
$$ p = \frac{a r + \sqrt{a^2 r^2 + q r b^2}}{b^2} , \qquad a - \frac{b^2}{r} p = -\sqrt{a^2 + \frac{q b^2}{r}} . $$
Vòng kín ổn định với mỗi $a$, kể cả với một đối tượng điều khiển không ổn định có $a > 0$. Với $a = b = r = 1$ và $q = 3$ ta có $p = 3$, luật điều khiển $u = -3x$ và vòng kín $x' = -2x$.
:::

::: example ex:lqrg-double-are (Bộ tích phân kép)
Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $Q = \operatorname{diag}(1, 0)$ và $R = \rho > 0$. Cặp $(A, B)$ điều khiển được, nên nó ổn định hóa được. Với $X = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ ta có $A^{\mathsf T} X + X A = \begin{bmatrix} 0 & a \\ a & 2b \end{bmatrix}$ và $X G X = \rho^{-1} \begin{bmatrix} b^2 & bc \\ bc & c^2 \end{bmatrix}$. Vậy @eq:lqrg-are là hệ
$$ 1 - b^2 / \rho = 0 , \qquad a - bc / \rho = 0 , \qquad 2b - c^2 / \rho = 0 . $$
Phương trình thứ ba cần $b \ge 0$, nên $b = \sqrt\rho$ và $c = \pm \sqrt2 \, \rho^{3/4}$. Với dấu trừ, $a = bc/\rho < 0$, và $X$ không nửa xác định dương. Vậy nghiệm nửa xác định dương duy nhất là
$$ P = \begin{bmatrix} \sqrt2 \, \rho^{1/4} & \rho^{1/2} \\ \rho^{1/2} & \sqrt2 \, \rho^{3/4} \end{bmatrix} , \qquad K = -\rho^{-1} B^{\mathsf T} P = \begin{bmatrix} -\rho^{-1/2} & -\sqrt2 \, \rho^{-1/4} \end{bmatrix} . $$
Với $\rho = 1$, đây là luật điều khiển $u = -x - \sqrt2 \, x'$ của @ex:lqrg-two-laws, và bây giờ ta đã chứng minh nó tối ưu trong mọi điều khiển. Với $\rho = 0.01$, nó là $u = -10 x - 4.472 x'$. Vòng kín có đa thức đặc trưng $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$.
:::

## Khi bộ điều chỉnh không làm ổn định

@thm:lqrg-infinite không nói gì về tính ổn định. Luật điều khiển là tối ưu, nhưng chi phí có thể không nhìn thấy trạng thái. Cho $x' = x + u$ với $Q = 0$ và $R = 1$. Khi đó @eq:lqrg-are có dạng $2p - p^2 = 0$, với các nghiệm $p = 0$ và $p = 2$. Nghiệm nhỏ nhất là $p = 0$, nên điều khiển tối ưu là $u = 0$ với chi phí $0$, và trạng thái $x^0 e^t$ tăng không bị chặn. Nghiệm kia cho $u = -2x$, trạng thái $x^0 e^{-t}$ và chi phí $\int_0^\infty 4 (x^0)^2 e^{-2t} \, dt = 2 (x^0)^2$. Luật điều khiển đó làm ổn định, nhưng nó không tối ưu. Chuyển động không ổn định $e^t$ không tốn chi phí, vì $Q$ không nhìn thấy nó. Định lý tiếp theo nói rằng đây là cách thất bại duy nhất.

Với $Q \succeq 0$, ta nói $(Q, A)$ phát hiện được hoặc quan sát được nếu cặp với ma trận đầu ra $Q$ có tính chất đó. Vì $Q z = 0$ khi và chỉ khi $Q^{1/2} z = 0$, các cặp $(Q, A)$ và $(Q^{1/2}, A)$ có cùng các chuyển động không quan sát được, nên chúng cùng phát hiện được hoặc cùng quan sát được. Điều tương tự đúng với $(C, A)$ cho mỗi $C$ với $Q = C^{\mathsf T} C$, vì $z^* Q z = |C z|^2$ với $z \in \mathbb{C}^n$.

::: theorem thm:lqrg-detectable (Tính phát hiện được kéo theo tính ổn định) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho các giả thiết của @thm:lqrg-infinite được thỏa mãn, cho $P$ và $K$ như ở đó, và cho $(Q, A)$ phát hiện được.

1. Ma trận $A + BK$ là ma trận Hurwitz.
2. Ma trận $P$ là nghiệm nửa xác định dương duy nhất của @eq:lqrg-are.
3. Nếu $(Q, A)$ quan sát được thì $P \succ 0$.
:::

::: proof
Đặt $F = A + BK = A - GP$. Vì $\operatorname{Ric}(P) = 0$,
$$ F^{\mathsf T} P + P F = A^{\mathsf T} P + P A - 2 P G P = -Q - P G P . $$ {#eq:lqrg-closed-lyapunov}

Phần 1. Cho $F v = \lambda v$ với $v \in \mathbb{C}^n$, $v \ne 0$, và giả sử $\operatorname{Re} \lambda \ge 0$. Nhân @eq:lqrg-closed-lyapunov với $v^*$ ở bên trái và với $v$ ở bên phải:
$$ 2 \operatorname{Re} \lambda \; v^* P v = -v^* Q v - \bigl| R^{-1/2} B^{\mathsf T} P v \bigr|^2 . $$
Vế trái lớn hơn hoặc bằng $0$ và vế phải nhỏ hơn hoặc bằng $0$, nên cả hai vế đều bằng $0$. Khi đó $|Q^{1/2} v|^2 = v^* Q v = 0$ cho $Q v = 0$, và $B^{\mathsf T} P v = 0$ cho $K v = 0$. Vậy $A v = F v - B K v = \lambda v$, và ma trận có các khối $\lambda I - A$ và $Q$ biến $v$ thành $0$. Điều này mâu thuẫn với @thm:obsv-detectable (b). Vậy mỗi trị riêng của $F$ có phần thực âm.

Phần 2. Cho $\tilde P \succeq 0$ là nghiệm của @eq:lqrg-are, và đặt $D = \tilde P - P$. Theo @thm:lqrg-infinite, $D \succeq 0$. Trừ hai phương trình cho nhau và dùng $\tilde P G \tilde P - P G P = D G D + D G P + P G D$:
$$ F^{\mathsf T} D + D F = D G D . $$
Ma trận $F$ là ma trận Hurwitz theo phần 1, và $D G D \succeq 0$. Theo @lem:lqrg-lyapunov với $M = -DGD$, $D = -\int_0^\infty e^{F^{\mathsf T} t} D G D \, e^{F t} \, dt \preceq 0$. Vậy $D = 0$.

Phần 3. Cho $(x^0)^{\mathsf T} P x^0 = 0$. Khi đó luật điều khiển $u = Kx$ có chi phí $0$. Vậy $\int_0^\infty u^{\mathsf T} R u \, dt = 0$, điều này cho $u = 0$ hầu khắp nơi, và trạng thái là $x(t) = e^{At} x^0$. Ngoài ra $\int_0^\infty |Q^{1/2} e^{At} x^0|^2 \, dt = 0$, và hàm dưới dấu tích phân liên tục, nên $Q^{1/2} e^{At} x^0 = 0$ với mọi $t \ge 0$. Theo @eq:obsv-kernels và tính quan sát được của $(Q^{1/2}, A)$, $x^0 = 0$. Vậy $P \succ 0$.
:::

Trong ví dụ $x' = x + u$ với $Q = 0$, cặp $(Q, A) = (0, 1)$ không phát hiện được, và cả hai kết luận đều không đúng: vòng kín tối ưu không ổn định, và phương trình có hai nghiệm nửa xác định dương. Trong @ex:lqrg-double-are, cặp $(Q, A)$ quan sát được, vì $Q e^{At} z = 0$ với mọi $t$ buộc $z_1 + t z_2 = 0$. Vậy ở đó $P \succ 0$, và quả thật $\det P = 2\rho - \rho = \rho > 0$.

::: check chk:lqrg-infinite
1. Với $x' = -x + u$, $q = 3$ và $r = 1$, tìm nghiệm nhỏ nhất $p \ge 0$ của @eq:lqrg-are, độ lợi và vòng kín.
2. Trong bước 3 của chứng minh của @thm:lqrg-infinite, vì sao $\Pi(T) \preceq X_0$ với mỗi $K_0$ làm ổn định, chứ không chỉ với $K_0$ tốt nhất?
3. Cho $A$ là ma trận Hurwitz và $Q = 0$. $P$ và điều khiển tối ưu là gì, và vòng kín có ổn định không?
:::
