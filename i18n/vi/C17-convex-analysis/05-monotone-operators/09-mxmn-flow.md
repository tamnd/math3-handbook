---
title: "Phương trình tiến hóa và dòng gradient"
source: content/C17-convex-analysis/05-monotone-operators/09-mxmn-flow.md
source_hash: "0aa29a56"
translator: agent
reviewed_by: ""
---

Cho $f(x) = \lvert x \rvert$ trên $\mathbb{R}$, và bắt đầu tại $x = 1$. Dòng gradient phải thỏa mãn $u' = -1$ khi $u > 0$, rồi đứng yên tại $0$, nơi $0 \in \partial f(0)$. Vậy $u(t) = \max(1 - t, 0)$, và dòng dừng lại sau thời gian hữu hạn. Phương trình là $-u'(t) \in \partial f(u(t))$, với một tập ở vế phải. Mục này giải $-u' \in A u$ với mọi toán tử đơn điệu cực đại $A$. Phương pháp là thay $A$ bằng $A_\lambda$ và cho $\lambda \downarrow 0$.

## Đường cong trong một không gian Hilbert

Cho $v \colon [a, b] \to H$ liên tục. Ánh xạ $e \mapsto \int_a^b \langle v(t), e \rangle \, dt$ tuyến tính, với cận $(b - a) \max_t \lVert v(t) \rVert \, \lVert e \rVert$. Theo @thm:hilb-riesz-frechet, có đúng một $w \in H$ với $\langle w, e \rangle = \int_a^b \langle v(t), e \rangle \, dt$ với mọi $e$, và ta viết $w = \int_a^b v$. Với $e = w/\lVert w \rVert$, ta được $\lVert \int_a^b v \rVert \le \int_a^b \lVert v \rVert$. Nếu $U(t) = x + \int_0^t v$, thì
$$ \Bigl\lVert \frac{U(t + s) - U(t)}{s} - v(t) \Bigr\rVert \le \frac{1}{\lvert s \rvert} \Bigl\lvert \int_t^{t + s} \lVert v(r) - v(t) \rVert \, dr \Bigr\rvert \to 0 , $$
nên $U$ khả vi với $U' = v$. Ngược lại, một đường cong $U$ thuộc lớp $C^1$ thỏa mãn $U(t) - U(0) = \int_0^t U'$, theo định lý cơ bản của giải tích cho hàm thực áp dụng cho $\langle U(t), e \rangle$. Với các đường cong $w$ thuộc lớp $C^1$, quy tắc tích cho $\frac{d}{dt} \lVert w \rVert^2 = 2 \langle w', w \rangle$.

::: lemma lem:mxmn-lipschitz-curve (Các đường cong Lipschitz) {lean="none: Mathlib không có tính khả vi hầu khắp nơi của các đường cong Lipschitz trong một không gian Hilbert"}
Cho $u \colon [0, T] \to H$ là $M$-Lipschitz. Khi đó $u$ khả vi tại hầu hết $t \in [0, T]$, và $\lVert u'(t) \rVert \le M$ tại các điểm đó.
:::

::: proof
Ảnh $u([0, T])$ là compact, nên nó khả li theo @prop:cpt-separable. Bao tuyến tính đóng $H_0$ của nó là một không gian Hilbert khả li, và @thm:hilb-separable cho một hệ trực chuẩn đầy đủ đếm được $(e_k)$ trong $H_0$. Nếu hệ này hữu hạn, thì khẳng định suy ra từ trường hợp thực dưới đây, nên cho nó vô hạn. Mỗi $u_k(t) = \langle u(t), e_k \rangle$ là $M$-Lipschitz, do đó liên tục tuyệt đối. Theo @thm:ldiff-ftc, $u_k$ khả vi hầu khắp nơi, $u_k' \in L^1$, $\lvert u_k' \rvert \le M$, và $u_k(t) - u_k(s) = \int_s^t u_k'$.

*Một cận.* Với $s < t$, đẳng thức Parseval trong $H_0$ cho $\sum_k \lvert u_k(t) - u_k(s) \rvert^2 = \lVert u(t) - u(s) \rVert^2 \le M^2 (t - s)^2$. Chia cho $(t - s)^2$, giữ lại $N$ số hạng đầu, và cho $s \to t$ tại một điểm mà ở đó $u_1, \dots, u_N$ khả vi. Điều này cho $\sum_{k \le N} \lvert u_k'(t) \rvert^2 \le M^2$. Ngoài một tập có độ đo không, điều này đúng với mọi $N$. Tại các điểm đó, ta đặt $w(t) = \sum_k u_k'(t) e_k$, với $\lVert w(t) \rVert \le M$, và $g_N(t) = \sum_{k > N} \lvert u_k'(t) \rvert^2$, và đại lượng này dần tới $0$ khi $N \to \infty$.

*Đạo hàm.* Cố định $N$, và cho $q_h = (u(t + h) - u(t))/h$. Các tọa độ của $q_h$ là $a_k = \frac1h \int_t^{t + h} u_k'$, và $\lvert a_k \rvert^2 \le \frac1h \int_t^{t + h} \lvert u_k' \rvert^2$ theo bất đẳng thức Cauchy-Schwarz, với $h > 0$ và tương tự với $h < 0$. Do đó
$$ \lVert q_h - w(t) \rVert^2 \le \sum_{k \le N} \lvert a_k - u_k'(t) \rvert^2 + \frac{2}{h} \int_t^{t + h} g_N + 2 g_N(t) . $$
Hàm $g_N$ khả tích, với $g_N \le M^2$. Theo @thm:ldiff-ftc, $\frac1h \int_t^{t + h} g_N \to g_N(t)$ với hầu hết $t$. Tại các điểm mà $u_1, \dots, u_N$ cũng khả vi, $\limsup_{h \to 0} \lVert q_h - w(t) \rVert^2 \le 4 g_N(t)$. Ngoài một tập có độ đo không, điều này đúng với mọi $N$. Cho $N \to \infty$: $q_h \to w(t)$, nên $u'(t) = w(t)$.
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:mxmn-flow (Phương trình tiến hóa cho toán tử cực đại) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại trên $H$, cho $x \in \operatorname{dom} A$, và đặt $M = \lVert A^0 x \rVert$. Có đúng một đường cong Lipschitz $u \colon [0, \infty) \to H$ sao cho

1. $u(0) = x$;
2. $u(t) \in \operatorname{dom} A$ với mọi $t \ge 0$;
3. với hầu hết $t$, $u$ khả vi tại $t$ và $-u'(t) \in A u(t)$.

Đường cong này là $M$-Lipschitz. Nếu $v$ là nghiệm từ $y \in \operatorname{dom} A$, thì $\lVert u(t) - v(t) \rVert \le \lVert x - y \rVert$ với mọi $t$. Các nghiệm $u_\lambda$ của $u_\lambda' = -A_\lambda u_\lambda$, $u_\lambda(0) = x$, thỏa mãn $\lVert u_\lambda(t) - u(t) \rVert^2 \le \lambda M^2 t/2$.
:::

Kế hoạch của chứng minh. Xấp xỉ Yosida $A_\lambda$ là Lipschitz, nên $u_\lambda' = -A_\lambda u_\lambda$ có nghiệm theo định lý điểm bất động Banach. Tính đơn điệu chặn $\lVert u_\lambda' \rVert$ bởi $M$, và nó cho một ước lượng Cauchy khi $\lambda \downarrow 0$. Giới hạn $u$ là Lipschitz, nên nó khả vi hầu khắp nơi theo @lem:mxmn-lipschitz-curve. Một bất đẳng thức dạng tích phân và tính cực đại cho $-u' \in A u$.

::: proof
Viết $J_\lambda = J_{\lambda A}$.

*Bước 1: phương trình Yosida.* Cho $E$ là không gian các hàm liên tục $v \colon [0, \infty) \to H$ với $\lVert v \rVert_E = \sup_t e^{-2t/\lambda} \lVert v(t) \rVert < \infty$. Đó là một không gian Banach. Đặt $\Phi(v)(t) = x - \int_0^t A_\lambda v(s) \, ds$. Vì $A_\lambda$ là $(1/\lambda)$-Lipschitz theo @prop:mxmn-yosida, $\lVert A_\lambda v(s) \rVert \le \lVert A_\lambda 0 \rVert + \lVert v(s) \rVert / \lambda$. Vậy $\Phi$ biến $E$ vào $E$, và
$$ \lVert \Phi(v)(t) - \Phi(w)(t) \rVert \le \frac1\lambda \int_0^t e^{2s/\lambda} \, ds \, \lVert v - w \rVert_E \le \frac12 e^{2t/\lambda} \lVert v - w \rVert_E . $$
Vậy $\Phi$ là một ánh xạ co với hằng số $\frac12$, và @thm:cmap-banach cho một điểm bất động $u_\lambda$. Nó thuộc lớp $C^1$ với $u_\lambda' = -A_\lambda u_\lambda$ và $u_\lambda(0) = x$.

*Bước 2: cận cho đạo hàm.* Cố định $h > 0$. Các đường cong $u_\lambda(t + h)$ và $u_\lambda(t)$ là nghiệm của cùng một phương trình, nên $\frac{d}{dt} \lVert u_\lambda(t + h) - u_\lambda(t) \rVert^2 = -2 \langle A_\lambda u_\lambda(t + h) - A_\lambda u_\lambda(t), u_\lambda(t + h) - u_\lambda(t) \rangle \le 0$. Do đó $\lVert u_\lambda(t + h) - u_\lambda(t) \rVert \le \lVert u_\lambda(h) - x \rVert$. Chia cho $h$ và cho $h \downarrow 0$. Cùng với @prop:mxmn-yosida,
$$ \lVert A_\lambda u_\lambda(t) \rVert = \lVert u_\lambda'(t) \rVert \le \lVert A_\lambda x \rVert \le M . $$ {#eq:mxmn-flow-bound}

*Bước 3: ước lượng Cauchy.* Cho $\lambda, \mu > 0$, và viết $\alpha = \lVert A_\lambda u_\lambda(t) \rVert$ và $\beta = \lVert A_\mu u_\mu(t) \rVert$. Dùng $u_\lambda = J_\lambda u_\lambda + \lambda A_\lambda u_\lambda$ và $A_\lambda u_\lambda \in A(J_\lambda u_\lambda)$, như trong chứng minh của @thm:mxmn-sum:
$$ \langle A_\lambda u_\lambda - A_\mu u_\mu, u_\lambda - u_\mu \rangle \ge \lambda \alpha^2 + \mu \beta^2 - (\lambda + \mu) \alpha \beta \ge - \tfrac14 (\lambda \beta^2 + \mu \alpha^2) \ge - \tfrac14 (\lambda + \mu) M^2 . $$
Vậy $\frac{d}{dt} \frac12 \lVert u_\lambda - u_\mu \rVert^2 \le \frac14 (\lambda + \mu) M^2$, và
$$ \lVert u_\lambda(t) - u_\mu(t) \rVert^2 \le \tfrac12 (\lambda + \mu) M^2 t . $$ {#eq:mxmn-flow-cauchy}

*Bước 4: giới hạn.* Theo @eq:mxmn-flow-cauchy, $u_\lambda$ hội tụ đều trên mỗi $[0, T]$ tới một hàm liên tục $u$ với $u(0) = x$. Cho $\mu \downarrow 0$ trong @eq:mxmn-flow-cauchy, ta được cận cho $\lVert u_\lambda(t) - u(t) \rVert^2$. Theo @eq:mxmn-flow-bound, mỗi $u_\lambda$ là $M$-Lipschitz, nên $u$ là $M$-Lipschitz. Ngoài ra $\lVert J_\lambda u_\lambda(t) - u_\lambda(t) \rVert = \lambda \lVert A_\lambda u_\lambda(t) \rVert \le \lambda M$, nên $J_\lambda u_\lambda(t) \to u(t)$. Các giá trị $A_\lambda u_\lambda(t) \in A(J_\lambda u_\lambda(t))$ có chuẩn không vượt quá $M$. Một dãy con hội tụ yếu và @prop:mxmn-closed-graph cho một điểm của $A u(t)$. Điều này chứng minh (2).

*Bước 5: bao hàm thức.* Cho $(a, b) \in \operatorname{gra} A$. Vì $u_\lambda - a = (J_\lambda u_\lambda - a) + \lambda A_\lambda u_\lambda$ và $A$ đơn điệu,
$$ \langle A_\lambda u_\lambda, u_\lambda - a \rangle \ge \langle b, J_\lambda u_\lambda - a \rangle \ge \langle b, u_\lambda - a \rangle - \lambda M \lVert b \rVert . $$
Vậy $\frac{d}{dt} \frac12 \lVert u_\lambda - a \rVert^2 \le \langle b, a - u_\lambda \rangle + \lambda M \lVert b \rVert$. Lấy tích phân từ $s$ đến $t$ và cho $\lambda \downarrow 0$:
$$ \tfrac12 \lVert u(t) - a \rVert^2 - \tfrac12 \lVert u(s) - a \rVert^2 \le \int_s^t \langle b, a - u(r) \rangle \, dr \qquad (s < t) . $$ {#eq:mxmn-flow-integral}
Theo @lem:mxmn-lipschitz-curve, $u$ khả vi tại hầu hết $s$. Tại một $s$ như vậy, chia @eq:mxmn-flow-integral cho $t - s$ và cho $t \downarrow s$. Điều này cho $\langle u'(s), u(s) - a \rangle \le \langle b, a - u(s) \rangle$, tức là $\langle u(s) - a, -u'(s) - b \rangle \ge 0$. Điều này đúng với mọi $(a, b) \in \operatorname{gra} A$, nên tính cực đại cho $-u'(s) \in A u(s)$.

*Bước 6: tính duy nhất và tính co.* Cho $u$ và $v$ là các đường cong Lipschitz thỏa mãn (1) đến (3) từ $x$ và $y$. Hàm $\varphi(t) = \lVert u(t) - v(t) \rVert^2$ là Lipschitz trên mỗi $[0, T]$, nên nó liên tục tuyệt đối. Tại hầu hết $t$, $\varphi'(t) = -2 \langle -u'(t) + v'(t), u(t) - v(t) \rangle \le 0$ theo tính đơn điệu. Theo @thm:ldiff-ftc, $\varphi(t) - \varphi(0) = \int_0^t \varphi' \le 0$. Vậy $\lVert u(t) - v(t) \rVert \le \lVert x - y \rVert$, và $x = y$ cho $u = v$.
:::

Viết $S_t x = u(t)$. Nếu $u$ là nghiệm từ $x$, thì đường cong $t \mapsto u(t + s)$ là Lipschitz và thỏa mãn (1) đến (3) từ $u(s)$. Vậy tính duy nhất cho $S_{t + s} = S_t S_s$. Mỗi $S_t$ là không giãn trên $\operatorname{dom} A$. Vậy nó mở rộng được thành một ánh xạ không giãn trên bao đóng của $\operatorname{dom} A$, và nhờ tính liên tục, luật nửa nhóm vẫn đúng.

::: example ex:mxmn-abs-flow (Dòng của giá trị tuyệt đối)
Với $A = \partial \lvert \cdot \rvert$ và $x > 0$, đường cong $u(t) = \max(x - t, 0)$ là $1$-Lipschitz và thỏa mãn (1) đến (3). Vậy nó là nghiệm. Lược đồ Euler ẩn $x_k = J_{h A} x_{k - 1}$ là thuật toán điểm gần kề với các bước không đổi. Với $h = 0.25$ từ $x_0 = 1$, ngưỡng mềm cho $0.75, 0.5, 0.25, 0, 0$, và các số này bằng đúng $u(k h)$. Dòng Yosida với $\lambda = 0.1$ có $u_\lambda' = -1$ cho đến khi $u_\lambda = 0.1$ tại $t = 0.9$, và sau đó $u_\lambda(t) = 0.1 e^{-(t - 0.9)/0.1}$. Nó không bao giờ tới $0$. Tại $t = 1$, $\lvert u_\lambda(1) - u(1) \rvert^2 = 0.00135$, nhỏ hơn nhiều so với cận $\lambda M^2 t/2 = 0.05$.
:::

Hàm `ImplicitEuler` trong `examples/C17/splitting/` chạy lược đồ này. Nó gọi chương trình điểm gần kề của @sec:mxmn-splitting với các bước không đổi $\lambda_k = h$.

Khi thiếu tính cực đại, bài toán có thể không có nghiệm. Cho $A$ là $\partial \lvert \cdot \rvert$ bỏ đi giá trị tại $0$, nên $A x = \{ \operatorname{sign} x \}$ với $x \ne 0$. Từ $x = 1$, một nghiệm sẽ thỏa mãn $u' = -1$ khi $u > 0$. Nó tới $0$ tại $t = 1$, nơi $A 0 = \emptyset$. Vậy không có đường cong Lipschitz nào thỏa mãn (1) đến (3) từ $x = 1$.

## Dòng gradient

::: proposition prop:mxmn-gradient-flow (Dòng gradient của các hàm lồi) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $f \in \Gamma_0(H)$ có điểm cực tiểu, cho $S$ là tập các điểm cực tiểu, và cho $S_t$ là nửa nhóm của $A = \partial f$, mở rộng lên bao đóng của $\operatorname{dom} f$. Cho $x$ nằm trong bao đóng đó, và đặt $d = \operatorname{dist}(x, S)$.

1. Với mọi $t > 0$, $f(S_t x) - \min f \le d^2/(2t)$. Nói riêng, $S_t x \in \operatorname{dom} f$.
2. $S_t x$ hội tụ yếu tới một điểm của $S$ khi $t \to \infty$.
:::

Đường cong $t \mapsto S_t x$ là **dòng gradient của hàm lồi** $f$ từ $x$.

::: proof
Theo @cor:cvsd-dense-domain, $\operatorname{dom} \partial f$ trù mật trong $\operatorname{dom} f$. Vậy bao đóng của $\operatorname{dom} \partial f$ và của $\operatorname{dom} f$ trùng nhau, và mở rộng của $S_t$ xác định trên bao đóng của $\operatorname{dom} f$.

(1) Trước hết cho $x \in \operatorname{dom} \partial f$, và cho $z \in S$. Dùng các đường cong Yosida $u_\lambda$, và viết $p = J_{\lambda A} u_\lambda(t)$ và $g = A_\lambda u_\lambda(t) \in \partial f(p)$. Bất đẳng thức dưới gradient cho $\langle g, z - p \rangle \le f(z) - f(p)$. Với $u_\lambda = p + \lambda g$ và $M_{\lambda f}(u_\lambda) = f(p) + \frac\lambda2 \lVert g \rVert^2$ từ @thm:mxmn-subdifferential,
$$ \frac{d}{dt} \tfrac12 \lVert u_\lambda - z \rVert^2 = \langle g, z - p \rangle - \lambda \lVert g \rVert^2 \le f(z) - M_{\lambda f}(u_\lambda(t)) . $$
Theo @thm:mxmn-subdifferential, $\nabla M_{\lambda f} = A_\lambda$, nên quy tắc dây chuyền cho $\frac{d}{dt} M_{\lambda f}(u_\lambda(t)) = - \lVert A_\lambda u_\lambda(t) \rVert^2 \le 0$. Lấy tích phân bất đẳng thức trên theo $[0, t]$ và dùng tính chất $M_{\lambda f}(u_\lambda(\cdot))$ không tăng:
$$ f(J_{\lambda A} u_\lambda(t)) - f(z) \le M_{\lambda f}(u_\lambda(t)) - f(z) \le \frac{\lVert x - z \rVert^2}{2t} . $$
Khi $\lambda \downarrow 0$, $J_{\lambda A} u_\lambda(t) \to S_t x$ theo Bước 4 của chứng minh @thm:mxmn-flow. Tính nửa liên tục dưới của $f$ cho $f(S_t x) - f(z) \le \lVert x - z \rVert^2/(2t)$. Lấy infimum theo $z \in S$.

Bây giờ cho $x$ nằm trong bao đóng của $\operatorname{dom} f$, và lấy $x_n \in \operatorname{dom} \partial f$ với $x_n \to x$. Khi đó $S_t x_n \to S_t x$, và $\operatorname{dist}(x_n, S) \to d$. Tính nửa liên tục dưới cho $f(S_t x) \le \liminf f(S_t x_n) \le \min f + d^2/(2t)$.

(2) Mỗi $z \in S$ có $0 \in \partial f(z)$, nên đường cong hằng $z$ là nghiệm từ $z$, và $S_t z = z$. Vậy $\lVert S_{t + s} x - z \rVert = \lVert S_s S_t x - S_s z \rVert \le \lVert S_t x - z \rVert$, và $\lVert S_t x - z \rVert$ hội tụ khi $t \to \infty$. Cho $t_n \to \infty$. Theo (1), $f(S_{t_n} x) \to \min f$. Một điểm tụ yếu $y$ của $(S_{t_n} x)$ có $f(y) \le \min f$ theo @prop:lcvf-weak-lsc, nên $y \in S$. @lem:mxmn-opial chứng tỏ rằng $S_{t_n} x$ hội tụ yếu tới một điểm của $S$. Hai dãy $t_n \to \infty$ và $t_n' \to \infty$ cho cùng một giới hạn, vì dãy trộn $t_1, t_1', t_2, t_2', \dots$ cũng dần tới $\infty$. Vậy $S_t x$ hội tụ yếu.
:::

Với $f = \lvert \cdot \rvert$ và $x > 0$, phần (1) nói rằng $\max(x - t, 0) \le x^2/(2t)$. Điều này đúng vì $x^2 - 2t(x - t) = (x - t)^2 + t^2 \ge 0$.

Trên $\mathbb{R}^2$, dòng của $f(x) = \lvert x_1 \rvert + \frac12 x_2^2$ tác động riêng lên từng tọa độ. Tọa độ thứ nhất đi theo @ex:mxmn-abs-flow, và tọa độ thứ hai giảm như $e^{-t}$. @fig:mxmn-flow cho thấy năm đường cong như vậy.

::: figure fig:mxmn-flow {fig=c17-mxmn-flow width=0.75}
Các tập mức của $f(x) = \lvert x_1 \rvert + \frac12 x_2^2$ và dòng gradient của nó từ năm điểm xuất phát. Dòng là $u_1(t) = \operatorname{sign}(x_1) \max(\lvert x_1 \rvert - t, 0)$ và $u_2(t) = x_2 e^{-t}$. Mỗi đường cong tới trục $x_1 = 0$ tại thời điểm $t = \lvert x_1 \rvert$, rồi đi dọc theo trục về phía điểm cực tiểu $0$.
:::

Nói chung, sự hội tụ yếu trong (2) không thể cải thiện thành hội tụ theo chuẩn.

::: theorem thm:mxmn-baillon (Ví dụ của Baillon, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Có một không gian Hilbert $H$, một hàm $f \in \Gamma_0(H)$ có điểm cực tiểu, và một điểm $x \in \operatorname{dom} f$ với tính chất sau. Khi $t \to \infty$, $S_t x$ hội tụ yếu tới một điểm cực tiểu của $f$, và nó không hội tụ theo chuẩn.

Định lý này được phát biểu theo Peypouquet và Sorin [@peypouquetsorin2009, Section 7], hai tác giả mô tả ví dụ của Baillon [@baillon1978] trên $\ell^2$. Nó không được chứng minh ở đây.
:::

::: check chk:mxmn-flow
1. Tìm $S_t x$ với $f(x) = \frac12 x^2$ trên $\mathbb{R}$. Kiểm tra phần (1) của @prop:mxmn-gradient-flow.
2. Với $A x = \{ x \}$ trên $\mathbb{R}$, tìm $u_\lambda$ và giới hạn $u$.
3. Với phép quay của @sec:mxmn-opening, tìm $S_t x$. Nó có là một dòng gradient không?
:::
