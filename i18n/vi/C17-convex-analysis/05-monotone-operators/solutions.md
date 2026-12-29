---
title: "Lời giải"
source: content/C17-convex-analysis/05-monotone-operators/solutions.md
source_hash: "5d222299"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mxmn-opening
1. Với $\lambda = 1$, @eq:mxmn-rotation-resolvent cho $(I + A)^{-1} (2, 0) = \frac12 (2, -2) = (1, -1)$, với chuẩn $\sqrt{2} < 2$.
2. Bước hiện là $x \mapsto (1 - 2 \lambda) x$. Nó làm giảm $\lvert x \rvert$ với mọi $x \ne 0$ khi và chỉ khi $\lvert 1 - 2 \lambda \rvert < 1$, tức là $0 < \lambda < 1$.
3. Bước ẩn giải $y + 2 \lambda y = x$, nên $y = x/(1 + 2 \lambda)$ và $\lvert y \rvert = \lvert x \rvert / (1 + 2 \lambda)$ với mọi $\lambda > 0$.
:::

::: answer chk:mxmn-monotone
1. Có: $(x - y)(x^3 - y^3) = (x - y)^2 (x^2 + x y + y^2) \ge 0$, vì $x^2 + x y + y^2 = (x + y/2)^2 + 3 y^2/4$. Không: $(x - y)(-x + y) = -(x - y)^2 < 0$ với $x \ne y$.
2. $F_I(x, u) = \sup_a ( \langle x + u, a \rangle - \lVert a \rVert^2 ) = \frac14 \lVert x + u \rVert^2$, đạt được tại $a = (x + u)/2$. Khi đó $F_I(x, u) - \langle x, u \rangle = \frac14 \lVert x - u \rVert^2$, nên đẳng thức xảy ra khi và chỉ khi $u = x$, tức là trên $\operatorname{gra} I$.
3. $\operatorname{ran}(I + A) = [0, 1]$, nên $y = 2$ nằm ngoài tập này. Cặp $(1, 1)$ thỏa mãn $(1 - a)(1 - 0) \ge 0$ với mọi $a \in [0, 1]$, nên bạn có thể thêm nó vào.
:::

::: answer chk:mxmn-resolvents
1. $\lambda N_C = N_C$, nên $J_{\lambda A} = J_{N_C} = P_C$ với mọi $\lambda$, và $A_\lambda x = (x - P_C x)/\lambda$.
2. $J_{\lambda A} x = x/(1 + 2 \lambda)$ và $A_\lambda x = 2 x/(1 + 2 \lambda)$. Phần (2) đòi hỏi $2 (x - y)^2/(1 + 2 \lambda) \ge 4 \lambda (x - y)^2/(1 + 2 \lambda)^2$, tức là $2 (1 + 2 \lambda) \ge 4 \lambda$, và điều này đúng.
3. $J_{\lambda A} 1 (x) = \frac{1}{\lambda} \int_0^x e^{-(x - s)/\lambda} \, ds = 1 - e^{-x/\lambda}$.
:::

::: answer chk:mxmn-subdifferential
1. $\operatorname{prox}_{\lambda f}$ là ngưỡng mềm với ngưỡng $\lambda$. Vậy $M_{\lambda f}(x) = x^2/(2 \lambda)$ với $\lvert x \rvert \le \lambda$ và $M_{\lambda f}(x) = \lvert x \rvert - \lambda/2$ trong trường hợp khác. Đạo hàm của nó là $x/\lambda$ với $\lvert x \rvert \le \lambda$ và là $\operatorname{sign} x$ trong trường hợp khác, đúng bằng $A_\lambda$ của @ex:mxmn-yosida-sign.
2. $\langle M x, x \rangle = x_1^2 + x_1 x_2 + x_2^2 \ge 0$, nên nó đơn điệu. Nó không đối xứng, nên theo @prop:mxmn-linear nó không là dưới vi phân.
3. $N_C = \partial \iota_C$ và $N_D = \partial \iota_D$, nên $\iota_C = \iota_D + c$. Hai hàm nhận giá trị $+\infty$ tại cùng các điểm, nên $C = D$, và khi đó $c = 0$.
:::

::: answer chk:mxmn-sums
1. Có: $\operatorname{dom} B = \mathbb{R}$ mở và gặp $\operatorname{dom} A = [0, 1]$. $(A + B)(0) = (-\infty, 0] + [-1, 1] = (-\infty, 1]$.
2. Cận thứ hai. Nó cần một điểm của $\operatorname{dom} A$ có một hình cầu quanh nó nằm trong $\operatorname{dom} B$, và điểm chung duy nhất $0$ không có hình cầu nào như vậy.
3. $x = 1$: tại đó $F(1) = -1$ và $-(y - 1) \ge 0$ với mọi $y \le 1$. Với $x < 1$, chọn $y = 1$ thì được $(x - 2)(1 - x) < 0$.
:::

::: answer chk:mxmn-browder-minty
1. Có. $A' = 1 + \cos u \ge 0$, nên $A$ đơn điệu, và nó liên tục, nên nó hemi-liên tục. $u A(u)/\lvert u \rvert \ge \lvert u \rvert - 1 \to \infty$, nên $A$ cưỡng bức. $A'$ chỉ bằng không tại các điểm cô lập, nên $A$ tăng ngặt, và nghiệm là duy nhất.
2. $\sin^4 \theta = \frac38 - \frac12 \cos 2 \theta + \frac18 \cos 4 \theta$, và tích phân của các số hạng côsin trên $[0, \pi]$ bằng $0$. Vậy $\int_0^1 \sin^4(\pi x) \, dx = \frac38$.
3. Dạng yếu cho $\varphi(u') = c - x$, và tính đối xứng cho $c = \frac12$. Vì $\varphi(t) = \lvert t \rvert t$, $u'(x) = \operatorname{sign}(\frac12 - x) \lvert \frac12 - x \rvert^{1/2}$. Khi đó $u(x) = \frac23 \bigl( (\frac12)^{3/2} - \lvert \frac12 - x \rvert^{3/2} \bigr)$.
:::

::: answer chk:mxmn-fejer
1. $I = (1 - \alpha) I + \alpha I$, nên $I$ là $\alpha$-trung bình hóa với mọi $\alpha$. $-I = (1 - \alpha) I + \alpha N$ buộc $N = -\frac{2 - \alpha}{\alpha} I$, và ánh xạ này có chuẩn lớn hơn $1$. Vậy $-I$ không là trung bình hóa với bất kỳ $\alpha \in (0, 1)$ nào.
2. $\alpha = (\frac43 - \frac89)/(1 - \frac49) = \frac45$.
3. $(1 - \alpha)/\alpha = 3$, và $\frac14 (x - y)^2 + 3 \cdot \frac14 (x - y)^2 = (x - y)^2$, nên đẳng thức xảy ra. Ở đây $N = -I$.
:::

::: answer chk:mxmn-splitting
1. $J_A x = x/2$, nên $x_1 = 2$ và $x_2 = 1$.
2. Các bước $\gamma \in [\varepsilon, 2 - \varepsilon]$ với một $\varepsilon \in (0, 1]$ nào đó, tức là mỗi hằng số $\gamma \in (0, 2)$. Với $\gamma = 1$, $\alpha = 2/(4 - 1) = \frac23$.
3. Với $\theta = \pi/2$, $\cos \theta = 0$, nên $T = 0$ và $z_1 = 0$: một bước là đủ. Khi $\theta \to 0$, tốc độ $\cos \theta$ dần tới $1$, và phương pháp trở nên chậm.
:::

::: answer chk:mxmn-flow
1. $u' = -u$ cho $S_t x = e^{-t} x$. Ở đây $S = \{ 0 \}$ và $d = \lvert x \rvert$. Phần (1) đòi hỏi $\frac12 e^{-2t} x^2 \le x^2/(2t)$, tức là $t e^{-2t} \le 1$, và điều này đúng vì $t e^{-2t} \le 1/(2e)$.
2. $J_{\lambda A} x = x/(1 + \lambda)$ và $A_\lambda x = x/(1 + \lambda)$. Vậy $u_\lambda(t) = x e^{-t/(1 + \lambda)}$, và nó dần tới $u(t) = x e^{-t}$.
3. $-u' = A u$ nghĩa là $u_1' = u_2$ và $u_2' = -u_1$. Vậy $S_t x = (x_1 \cos t + x_2 \sin t, -x_1 \sin t + x_2 \cos t)$, tức là phép quay góc $-t$. Chuẩn không đổi. Nó không là một dòng gradient: ma trận không đối xứng (@prop:mxmn-linear), và $S_t x$ không hội tụ, trái với @prop:mxmn-gradient-flow.
:::

## Bài tập

::: solution exr:mxmn-five-maps
Trên $\mathbb{R}$, một toán tử đơn điệu là cực đại khi và chỉ khi $\operatorname{ran}(I + A) = \mathbb{R}$, theo @thm:mxmn-minty.

(a) Đạo hàm $1 + \cos x$ không nhỏ hơn $0$, nên ánh xạ đơn điệu. $2 x + \sin x$ liên tục và dần tới $\pm \infty$, nên nó là toàn ánh lên $\mathbb{R}$. Cực đại.

(b) Đơn điệu, vì ánh xạ dấu không giảm. $\operatorname{ran}(I + A) = (-\infty, -1) \cup \{ 0 \} \cup (1, \infty)$, nên nó không cực đại. Bạn có thể thêm $(0, \frac12)$.

(c) Với $x, y > 0$, $(x - y)(-1/x + 1/y) = (x - y)^2/(x y) \ge 0$. Ánh xạ $x \mapsto x - 1/x$ liên tục trên $(0, \infty)$ và đi từ $-\infty$ đến $+\infty$, nên nó là toàn ánh. Cực đại.

(d) $(0 - (-1))(0^2 - (-1)^2) = -1 < 0$. Không đơn điệu.

(e) $N_{[0, 1]} = \partial \iota_{[0, 1]}$ là cực đại theo @thm:mxmn-subdifferential. Kiểm tra trực tiếp: $\operatorname{ran}(I + A) = (-\infty, 0] \cup (0, 1) \cup [1, \infty) = \mathbb{R}$.
:::

::: solution exr:mxmn-matrix-resolvent
$\langle G x, x \rangle = x_1^2 + x_1 x_2 - x_1 x_2 + x_2^2 = \lVert x \rVert^2$. Ma trận $I + G$ có các hàng $(2, 1)$ và $(-1, 2)$, nên $J_G = (I + G)^{-1}$ có các hàng $\frac15 (2, -1)$ và $\frac15 (1, 2)$. Khi đó $G_1 = I - J_G$ có các hàng $\frac15 (3, 1)$ và $\frac15 (-1, 3)$.

Các hàng của mỗi ma trận trực giao và có cùng độ dài, nên $\lVert J_G w \rVert^2 = \frac15 \lVert w \rVert^2$ và $\lVert G_1 w \rVert^2 = \frac25 \lVert w \rVert^2$. @eq:mxmn-firm với $w = x - y$ trở thành $\frac15 + \frac25 = \frac35 \le 1$. Phần (2) của @prop:mxmn-yosida trở thành $\langle G_1 w, w \rangle = \frac35 \lVert w \rVert^2 \ge \frac25 \lVert w \rVert^2$.
:::

::: solution exr:mxmn-ball-normal-cone
$\lambda N_B = N_B$, nên $J_{\lambda A} = P_B$ với mọi $\lambda$, với $P_B x = x$ khi $\lVert x \rVert \le 1$ và $P_B x = x/\lVert x \rVert$ trong trường hợp khác. Vậy $A_\lambda x = 0$ khi $\lVert x \rVert \le 1$ và $A_\lambda x = (1 - 1/\lVert x \rVert) x/\lambda$ trong trường hợp khác.

(2) $\operatorname{dom} A = B$. Với $\lVert x \rVert > 1$, $\lVert A_\lambda x \rVert = (\lVert x \rVert - 1)/\lambda \to \infty$. (3) $J_{\lambda A} x = P_B x$ với mọi $\lambda$, và bao đóng của $\operatorname{dom} A$ là $B$.
:::

::: solution exr:mxmn-two-projections
$P_E x = \frac{x_1 + x_2}{2} (1, 1)$, nên $T x = (\frac{x_1 + x_2}{2}, 0)$. Tại $x = (0, 1)$ và $y = 0$: $T x = (\frac12, 0)$ và $x - T x = (-\frac12, 1)$. Với $(1 - \alpha)/\alpha = \frac12$, @eq:mxmn-averaged trở thành $\frac14 + \frac12 \cdot \frac54 = \frac78 \le 1$.

$T$ không là $\frac12$-trung bình hóa. Theo @eq:mxmn-firm, một ánh xạ tuyến tính $\frac12$-trung bình hóa $T$ có $\lVert T x \rVert^2 \le \langle T x, x \rangle$. Tại $x = (0, 1)$, điều này trở thành $\frac14 \le 0$, và đó là điều sai.
:::

::: solution exr:mxmn-euler-flow
$J_{h \partial f} x = x/(1 + h)$, nên $x_k = (1 + h)^{-k} x$ và $x_n = (1 + t/n)^{-n} x$. Vì $n \log(1 + t/n) \to t$, $x_n \to e^{-t} x = S_t x$, theo @chk:mxmn-flow.
:::

::: solution exr:mxmn-inverse
Phép đổi chỗ $\sigma(x, u) = (u, x)$ biến $\operatorname{gra} A$ thành $\operatorname{gra} A^{-1}$. Biểu thức $\langle x - y, u - v \rangle$ không thay đổi khi bạn đổi chỗ cả hai cặp. Vậy $\sigma$ biến các đồ thị đơn điệu thành các đồ thị đơn điệu, và nó giữ nguyên các quan hệ bao hàm. Do đó $\operatorname{gra} A$ là một đồ thị đơn điệu cực đại khi và chỉ khi $\operatorname{gra} A^{-1}$ là một đồ thị như vậy.

Các nghiệm của $u \in A x$ tạo thành tập $A^{-1} u$. Với $A$ cực đại, $A^{-1}$ cực đại, và @prop:mxmn-closed-graph chứng tỏ rằng $A^{-1} u$ là đóng và lồi.
:::

::: solution exr:mxmn-moreau-identity
Cho $x \in H$ và $p = J_A x$, nên $u = x - p \in A p$. Khi đó $p \in A^{-1} u$ và $x = u + p \in u + A^{-1} u$. $A^{-1}$ cực đại theo @exr:mxmn-inverse, nên $J_{A^{-1}}$ đơn trị, và $J_{A^{-1}} x = u$. Do đó $J_A x + J_{A^{-1}} x = p + u = x$.

Với $f \in \Gamma_0(H)$, @prop:cvsd-inverse cho $(\partial f)^{-1} = \partial f^*$, và $f^* \in \Gamma_0(H)$. Theo @thm:mxmn-subdifferential, $J_{\partial f} = \operatorname{prox}_f$ và $J_{\partial f^*} = \operatorname{prox}_{f^*}$. Vậy $\operatorname{prox}_f + \operatorname{prox}_{f^*} = I$.
:::

::: solution exr:mxmn-fitzpatrick-linear
Vì $\langle a, M a \rangle = \langle S a, a \rangle$ và $\langle x, M a \rangle = \langle M^\top x, a \rangle$,
$$ F_M(x, u) = \sup_a \bigl( \langle a, w \rangle - \langle S a, a \rangle \bigr) , \qquad w = M^\top x + u . $$
(a) $S$ nửa xác định dương vì $M$ đơn điệu, và nó khả nghịch, nên nó xác định dương. Hàm bậc hai lõm đạt giá trị lớn nhất tại điểm mà $2 S a = w$. Giá trị tại $a = \frac12 S^{-1} w$ là $\frac12 \langle S^{-1} w, w \rangle - \frac14 \langle S^{-1} w, w \rangle = \frac14 \langle S^{-1} w, w \rangle$. Với $M = I$, điều này cho $\frac14 \lVert x + u \rVert^2$, như trong @chk:mxmn-monotone.

(b) Với phép quay, $S = 0$, nên $F_M(x, u) = \sup_a \langle a, w \rangle$. Giá trị này là $0$ nếu $w = 0$ và là $+\infty$ trong trường hợp khác. Vì $M^\top = -M$, $w = 0$ nghĩa là $u = M x$. Vậy $F_M = \iota_{\operatorname{gra} M}$. Trên đồ thị $\langle x, M x \rangle = 0$, nên điều này phù hợp với @prop:mxmn-fitzpatrick.
:::

::: solution exr:mxmn-bounded-domain
(a) Cho $u \in H$ và $n \ge 1$. Toán tử $x \mapsto \{ n(v - u) : v \in A x \}$ đơn điệu cực đại, vì nó nhân các hiệu giữa các giá trị của $A$ với $n$. Theo @thm:mxmn-minty, có $x_n$ và $v_n \in A x_n$ với $x_n + n(v_n - u) = 0$, tức là $v_n = u - x_n/n$. Các điểm $x_n$ nằm trong tập bị chặn $\operatorname{dom} A$, nên $v_n \to u$ theo chuẩn. Theo @thm:wtop-reflexive-ball, một dãy con hội tụ yếu tới một $x$ nào đó, và @prop:mxmn-closed-graph cho $u \in A x$. Trên $\mathbb{R}$, ánh xạ không $A x = \{ 0 \}$ đơn điệu cực đại theo @prop:mxmn-hemicontinuous, và miền giá trị của nó là $\{ 0 \}$.

(b) $N_C$ đơn điệu cực đại theo @thm:mxmn-subdifferential, nên $F + N_C$ đơn điệu cực đại theo @lem:mxmn-lipschitz-sum. Miền hữu hiệu của nó là tập bị chặn $C$. Theo (a), có $x$ với $0 \in F(x) + N_C(x)$, và đó là @eq:mxmn-vi.
:::

::: solution exr:mxmn-linear-bounded
$\operatorname{dom} M = H$, nên $0$ là một điểm trong của miền hữu hiệu. Theo @thm:mxmn-locally-bounded, có $\delta > 0$ và $K$ với $\lVert M x \rVert \le K$ khi $\lVert x \rVert \le \delta$. Theo tính tuyến tính, $\lVert M x \rVert \le (K/\delta) \lVert x \rVert$ với mọi $x$.
:::

::: solution exr:mxmn-strongly-monotone
Cho $p = J_{\lambda A} x$ và $q = J_{\lambda A} y$. Khi đó $(x - p)/\lambda \in A p$ và $(y - q)/\lambda \in A q$. Tính đơn điệu của $A - \mu I$ cho
$$ \langle (x - p) - (y - q), p - q \rangle \ge \lambda \mu \lVert p - q \rVert^2 , \qquad \text{nên} \qquad \langle x - y, p - q \rangle \ge (1 + \lambda \mu) \lVert p - q \rVert^2 . $$
Bất đẳng thức Cauchy-Schwarz cho $\lVert p - q \rVert \le (1 + \lambda \mu)^{-1} \lVert x - y \rVert$. $J_{\lambda A}$ xác định trên $H$ theo @thm:mxmn-resolvent, nên định lý Banach (@thm:cmap-banach) cho một điểm bất động $z$. $J_{\lambda A} z = z$ nghĩa là $0 \in A z$. Nếu $z'$ là một không điểm khác, thì $0 = \langle z - z', 0 - 0 \rangle \ge \mu \lVert z - z' \rVert^2$, nên $z' = z$. Cuối cùng $x_k - z = J_{\lambda_k A} x_{k - 1} - J_{\lambda_k A} z$, nên $\lVert x_k - z \rVert \le (1 + \lambda_k \mu)^{-1} \lVert x_{k - 1} - z \rVert$. Quy nạp cho cận cần chứng minh.
:::

::: solution exr:mxmn-subspaces
$T = P_D P_E$ là $\frac23$-trung bình hóa theo @prop:mxmn-composition. Lập luận của @ex:mxmn-alternating dùng được trong mọi không gian Hilbert và cho $\operatorname{Fix} T = D \cap E$, và tập này chứa $0$. Theo @thm:mxmn-krasnoselskii-mann, $x_k \rightharpoonup x$ với một $x \in D \cap E$ nào đó.

Đặt $Q = P_{D \cap E}$. Phép chiếu lên một không gian con đóng là tuyến tính, và nó biến mỗi vectơ trực giao với không gian con đó thành $0$. Với $y \in H$, $y - P_D y$ trực giao với $D$, nên cũng trực giao với $D \cap E$. Do đó $Q P_D y = Q y$, và tương tự $Q P_E y = Q y$. Vậy $Q x_{k + 1} = Q x_k = \dots = Q x_0$. $Q$ tự liên hợp, nên $\langle Q x_k, w \rangle = \langle x_k, Q w \rangle \to \langle x, Q w \rangle = \langle Q x, w \rangle$ với mỗi $w$. Vậy $Q x_0 = Q x = x$.
:::

::: solution exr:mxmn-obstacle
(a) $V$ là một không gian Hilbert với tích trong này (@prop:hilb-h01). Với $v \in V$, $\lvert v(x) \rvert \le \int_0^1 \lvert v' \rvert \le \lVert v \rVert_V$. Vậy hội tụ trong $V$ kéo theo hội tụ đều, và $K$ đóng. $K$ lồi, và nó chứa $x (1 - x) = \frac14 - (x - \frac12)^2 \ge \psi(x)$. Bất đẳng thức nói rằng $\langle 0 - u, v - u \rangle_V \le 0$ với mọi $v \in K$. Theo @thm:lsp-projection, điều này đúng với đúng một $u \in K$, đó là $u = P_K 0$.

(b) Trước hết, $\psi'(x_0) = -4 (x_0 - \frac12) = 2 - \sqrt2 = m$, và $\psi(x_0) = \frac14 - \frac{6 - 4 \sqrt2}{8} = \frac{\sqrt2 - 1}{2} = m x_0$. Vậy $u$ liên tục, $u'$ liên tục, và $u(0) = u(1) = 0$. Do đó $u \in V$. Trên $[0, x_0]$, hàm $m x - \psi(x)$ lồi, và giá trị cùng đạo hàm của nó bằng không tại $x_0$. Vậy nó không nhỏ hơn $0$ trên đoạn đó. Theo tính đối xứng, $u \ge \psi$ trên $[1 - x_0, 1]$, và vì vậy $u \in K$.

Cho $v \in K$ và $w = v - u$, nên $w(0) = w(1) = 0$. Trên mỗi đoạn trong ba đoạn, $u'$ trơn, với $u'' = 0$ trên hai đoạn ngoài và $u'' = -4$ trên đoạn giữa. Lấy tích phân từng phần trên mỗi đoạn với @thm:ldiff-ftc. Các số hạng biên ở trong triệt tiêu nhau vì $u'$ liên tục, và các số hạng biên ở ngoài bằng không vì $w(0) = w(1) = 0$. Vậy
$$ \int_0^1 u' w' = - \int_0^1 u'' w = 4 \int_{x_0}^{1 - x_0} (v - \psi) \ge 0 . $$
:::

::: solution exr:mxmn-dr-compute
(a) Theo @ex:mxmn-two-lines, $T$ là phép nhân với $\cos \frac{\pi}{3} \, e^{i \pi/3} = \frac12 e^{i \pi/3}$. Vậy $z_1 = (0.5, 0.8660)$, $z_2 = (-0.25, 0.4330)$ và $z_3 = (-0.25, 0)$, với các chuẩn $2$, $1$, $0.5$, $0.25$. Các điểm bóng là $x_0 = (2, 0)$, $x_1 = (0.5, 0)$, $x_2 = (-0.25, 0)$ và $x_3 = (-0.25, 0)$. Bạn có thể kiểm tra $z_1$ bằng tay: $x_0 = (2, 0)$, $2 x_0 - z_0 = (2, 0)$, và $y_1 = P_{L_{\pi/3}} (2, 0) = (0.5, 0.8660)$. Vậy $z_1 = z_0 + y_1 - x_0 = y_1$.

(b) $x_k = P_{L_0} z_k = (z_{k, 1}, 0)$ và $2 x_k - z_k = (z_{k, 1}, -z_{k, 2})$. Khi đó $y_{k + 1} = (z_{k, 1}, 1)$, và $z_{k + 1} = z_k + (0, 1)$. Vậy $z_k = z_0 + k (0, 1)$ và $\lVert z_k \rVert \to \infty$. Điểm bóng $x_k = (z_{0, 1}, 0)$ không di chuyển. Ở đây $\operatorname{zer}(A + B) = L_0 \cap L = \emptyset$, nên không áp dụng được @thm:mxmn-douglas-rachford. Hiệu $y_{k + 1} - x_k = (0, 1)$ là vectơ ngắn nhất từ $L_0$ đến $L$.
:::

::: solution exr:mxmn-admm
(a) Trong @eq:mxmn-dr, đặt $z = u_k = x_{k + 1} + w_k$, với $J_B = \operatorname{prox}_g$ và $J_A = \operatorname{prox}_f$ theo @thm:mxmn-subdifferential. Khi đó $J_B u_k = \operatorname{prox}_g(x_{k + 1} + w_k) = z_{k + 1}$. Tiếp theo, $2 z_{k + 1} - u_k = z_{k + 1} - (w_k + x_{k + 1} - z_{k + 1}) = z_{k + 1} - w_{k + 1}$, và $J_A$ biến nó thành $\operatorname{prox}_f(z_{k + 1} - w_{k + 1}) = x_{k + 2}$. Điểm mới là $u_k + x_{k + 2} - z_{k + 1} = x_{k + 2} + w_{k + 1} = u_{k + 1}$.

(b) Theo @exr:mxmn-moreau-identity, $R_{A^{-1}} = 2 (I - J_A) - I = -R_A$. Tiếp theo, $(y, v) \in \operatorname{gra} A^\vee$ nghĩa là $(-v, -y) \in \operatorname{gra} A$. Ánh xạ này trên các cặp giữ nguyên $\langle x - y, u - v \rangle$, nên $A^\vee$ cực đại. Giải $x - p \in A^\vee p$, ta được $J_{A^\vee} x = -J_{A^{-1}}(-x)$, nên $R_{A^\vee} x = -R_{A^{-1}}(-x) = R_A(-x)$. Do đó
$$ R_{A^\vee} R_{B^{-1}} z = R_A(-R_{B^{-1}} z) = R_A R_B z . $$
Vậy phương pháp cho $(A^\vee, B^{-1})$ có cùng ánh xạ $T$ và cùng các điểm $u_k$. Bóng của nó là $J_{B^{-1}} u_k = u_k - z_{k + 1} = w_{k + 1}$, tức là nhân tử co giãn.

Với $A = \partial f$, $A^\vee y = -\partial f^*(-y)$, và đó là $\partial (f^* \circ (-I))(y)$ theo định nghĩa của dưới gradient. $B^{-1} = \partial g^*$ theo @prop:cvsd-inverse. Nếu $0 \in \partial (f^* \circ (-I))(y) + \partial g^*(y)$, thì cộng hai bất đẳng thức dưới gradient lại, ta thấy $y$ cực tiểu hóa $f^*(-y) + g^*(y)$. Vậy ADMM là phương pháp Douglas-Rachford cho bài toán đối ngẫu.
:::

::: solution exr:mxmn-odd
$T 0 = -T 0$, nên $T 0 = 0$ và $0 \in \operatorname{Fix} T$. Theo @thm:mxmn-krasnoselskii-mann, $\lVert x_k \rVert$ không tăng, gọi giới hạn của nó là $r$, và $x_k - x_{k + 1} \to 0$. $T^p$ lẻ và không giãn, nên
$$ \lVert x_{n + m + p} + x_{n + p} \rVert = \lVert T^p x_{n + m} - T^p(-x_n) \rVert \le \lVert x_{n + m} + x_n \rVert . $$
Ngoài ra $\lVert x_{n + m + p} + x_{n + p} \rVert \ge 2 \lVert x_{n + p} \rVert - \sum_{i < m} \lVert x_{n + p + i + 1} - x_{n + p + i} \rVert$. Khi $p \to \infty$, vế phải dần tới $2 r$. Vậy $\lVert x_{n + m} + x_n \rVert \ge 2 r$ với mọi $n, m$. Đẳng thức hình bình hành và $\lVert x_{n + m} \rVert \le \lVert x_n \rVert$ cho
$$ \lVert x_{n + m} - x_n \rVert^2 = 2 \lVert x_{n + m} \rVert^2 + 2 \lVert x_n \rVert^2 - \lVert x_{n + m} + x_n \rVert^2 \le 4 \lVert x_n \rVert^2 - 4 r^2 , $$
và vế phải dần tới $0$ đều theo $m$. Vậy $(x_k)$ là một dãy Cauchy với một giới hạn $x$, và $x = T x$ vì $T$ liên tục.
:::

::: solution exr:mxmn-interior
(a) Với $\lVert w \rVert \le 1$, điểm $z + r w$ nằm trong $S$, nên $\lVert x_{k + 1} - z - r w \rVert^2 \le \lVert x_k - z - r w \rVert^2$. Khai triển cả hai vế. Các số hạng $r^2 \lVert w \rVert^2$ triệt tiêu nhau, và
$$ 2 r \langle x_k - x_{k + 1}, w \rangle \le \lVert x_k - z \rVert^2 - \lVert x_{k + 1} - z \rVert^2 . $$
Lấy $w = (x_k - x_{k + 1})/\lVert x_k - x_{k + 1} \rVert$ khi $x_k \ne x_{k + 1}$. Khi lấy tổng theo $k$, các số hạng ở giữa triệt tiêu nhau, nên $\sum_k \lVert x_k - x_{k + 1} \rVert \le \lVert x_0 - z \rVert^2/(2 r)$. Do đó $(x_k)$ là một dãy Cauchy, và nó hội tụ theo chuẩn.

(b) $N_D$ và $N_E$ cực đại theo @thm:mxmn-subdifferential. Theo chứng minh của @thm:mxmn-douglas-rachford, $\operatorname{Fix} T$ chứa $x + 0$ với mỗi $x \in D \cap E$, nên nó chứa một hình cầu. Dãy $(z_k)$ đơn điệu Fejér đối với $\operatorname{Fix} T$ theo @thm:mxmn-krasnoselskii-mann, nên theo (a) nó hội tụ theo chuẩn tới một $\bar z$ nào đó. Dãy bóng $x_k = P_E z_k$ hội tụ theo chuẩn tới $P_E \bar z$, vì $P_E$ không giãn.
:::

::: solution exr:mxmn-flow-rate
(a) $A$ có đúng một không điểm $z$ theo @exr:mxmn-strongly-monotone. Đặt $u(t) = S_t x$ và $\varphi(t) = \lVert u(t) - z \rVert^2$. Trên mỗi $[0, T]$, $\varphi$ là Lipschitz, vì $u$ là Lipschitz và bị chặn. Tại các điểm mà $u$ khả vi,
$$ \varphi(t + h) - \varphi(t) = 2 \langle u(t + h) - u(t), u(t) - z \rangle + \lVert u(t + h) - u(t) \rVert^2 , $$
nên $\varphi'(t) = 2 \langle u'(t), u(t) - z \rangle$. Vì $-u'(t) \in A u(t)$ và $0 \in A z$, tính đơn điệu của $A - \mu I$ cho $\varphi'(t) \le -2 \mu \varphi(t)$ với hầu hết $t$. Hàm $e^{2 \mu t} \varphi(t)$ là Lipschitz trên $[0, T]$, với đạo hàm $e^{2 \mu t} (\varphi' + 2 \mu \varphi) \le 0$ hầu khắp nơi. Theo @thm:ldiff-ftc, nó không tăng. Vậy $\varphi(t) \le e^{-2 \mu t} \varphi(0)$.

(b) Phép quay là cực đại theo @prop:mxmn-linear, với $\operatorname{dom} A = \mathbb{R}^2$. Đường cong $u(t) = (x_1 \cos t + x_2 \sin t, -x_1 \sin t + x_2 \cos t)$ có $u' = (u_2, -u_1) = -A u$, và nó là $\lVert x \rVert$-Lipschitz. Theo tính duy nhất trong @thm:mxmn-flow, $S_t x = u(t)$. Chuẩn của nó là $\lVert x \rVert$. Vì $u(2 \pi n) = x$ và $u(2 \pi n + \pi) = -x$, nó không có giới hạn khi $x \ne 0$.
:::

::: solution exr:mxmn-kirszbraun
Đặt $F = \frac12 (I + T)$ trên $D$. Với $x, y \in D$, đặt $a = F x - F y$ và $d = x - y$. Khi đó $\lVert T x - T y \rVert^2 = \lVert 2 a - d \rVert^2 = 4 \lVert a \rVert^2 - 4 \langle a, d \rangle + \lVert d \rVert^2 \le \lVert d \rVert^2$, nên $\langle a, d - a \rangle \ge 0$. Do đó toán tử $A_0$ với $\operatorname{gra} A_0 = \{ (F x, x - F x) : x \in D \}$ đơn điệu.

Các toán tử đơn điệu có đồ thị chứa $\operatorname{gra} A_0$ tạo thành một họ, được sắp thứ tự theo quan hệ bao hàm giữa các đồ thị. Hợp của một xích là đơn điệu, vì hai cặp bất kỳ của nó cùng nằm trong một phần tử của xích. Bổ đề Zorn cho một phần tử cực đại $A$. Mỗi mở rộng đơn điệu của $A$ đều nằm trong họ này, nên $A$ đơn điệu cực đại.

Theo @thm:mxmn-resolvent, $J_A$ xác định trên $H$, đơn trị và không giãn chặt. Với $x \in D$, $(F x, x - F x) \in \operatorname{gra} A$ nghĩa là $x \in F x + A(F x)$, nên $J_A x = F x$. Theo @eq:mxmn-firm, $2 J_A - I$ không giãn trên $H$, và trên $D$ nó bằng $2 F - I = T$.
:::

::: solution exr:mxmn-lean
Viết $a = p - q$ và $b = u - v$. Khi đó $(p + u) - (q + v) = a + b$, và $\lVert a + b \rVert^2 = \lVert a \rVert^2 + 2 \langle a, b \rangle + \lVert b \rVert^2 \ge \lVert a \rVert^2$. Cả hai chuẩn đều không nhỏ hơn $0$, nên $\lVert a \rVert \le \lVert a + b \rVert$.

```lean
import Mathlib

open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (p q u v : E)
    (h : 0 ≤ ⟪p - q, u - v⟫) : ‖p - q‖ ≤ ‖(p + u) - (q + v)‖ := by
  have e : (p + u) - (q + v) = (p - q) + (u - v) := by abel
  rw [e]
  have s := norm_add_sq_real (p - q) (u - v)
  nlinarith [norm_nonneg (p - q), norm_nonneg ((p - q) + (u - v)), sq_nonneg ‖u - v‖]
```

Nếu $p = J_A x$ và $q = J_A y$, thì $u = x - p \in A p$ và $v = y - q \in A q$. Tính đơn điệu cho giả thiết, và kết luận là $\lVert J_A x - J_A y \rVert \le \lVert x - y \rVert$.
:::
