---
title: "Tính bị chặn địa phương và tổng"
source: content/C17-convex-analysis/05-monotone-operators/05-mxmn-sums.md
source_hash: "a3a8fd30"
translator: agent
reviewed_by: ""
---

Hai hình tròn đóng trong $\mathbb{R}^2$ tiếp xúc nhau tại một điểm. Mỗi toán tử [[normal-cone|nón pháp tuyến]] là đơn điệu cực đại. Tổng của chúng có cực đại không? @ex:cvsd-sum-fails đã chứng tỏ rằng quy tắc tổng không còn đúng với hai tập tiếp xúc nhau. Mục này chứng tỏ rằng tổng của hai toán tử cực đại có thể không cực đại, và chứng minh rằng sự có mặt của một điểm trong khắc phục được điều này.

## Tính bị chặn địa phương

Trong phần này, $X$ là một không gian Banach thực, và các toán tử đơn điệu $X \rightrightarrows X^*$ được hiểu như trong @sec:mxmn-subdifferential. Trong một không gian Hilbert, ta đồng nhất $X^*$ với $X$ như trước.

::: theorem thm:mxmn-locally-bounded (Tính bị chặn địa phương) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Banach"}
Cho $A \colon X \rightrightarrows X^*$ đơn điệu, và cho $x_0 \in \operatorname{int} \operatorname{dom} A$. Khi đó có $\delta > 0$ và $K$ với $\lVert x^* \rVert \le K$ với mọi $x^* \in A x$ và mọi $x$ thỏa mãn $\lVert x - x_0 \rVert \le \delta$.
:::

::: proof
Toán tử $x \mapsto A(x + x_0)$ đơn điệu, nên ta có thể lấy $x_0 = 0$. Chọn $\rho > 0$ sao cho $\lVert x \rVert < 2 \rho$ kéo theo $x \in \operatorname{dom} A$. Với $x \in X$, đặt
$$ f(x) = \sup \{ \langle x - a, a^* \rangle : a^* \in A a, \ \lVert a \rVert \le \rho \} . $$
Là supremum của các hàm afin liên tục, $f$ lồi và nửa liên tục dưới. Điểm $a = 0$ nằm trong $\operatorname{dom} A$, nên $f(0) \ge 0$ và $f > -\infty$. Cho $x \in \operatorname{dom} A$ và $v \in A x$. Tính đơn điệu cho $\langle x - a, a^* \rangle \le \langle x - a, v \rangle \le (\lVert x \rVert + \rho) \lVert v \rVert$, nên $f(x) < \infty$. Do đó $f$ hữu hạn trên hình cầu mở bán kính $2 \rho$, và $f \in \Gamma_0(X)$. Theo @thm:lcvf-core, $f$ liên tục trên $\operatorname{int} \operatorname{dom} f$. Bước này dùng tính đầy đủ của $X$, qua định lý Baire (@thm:baire-category) trong chứng minh của @thm:lcvf-core. Vậy có $\delta \in (0, \rho]$ với $f \le M = f(0) + 1$ trên hình cầu bán kính $\delta$.

Cho $\lVert a \rVert \le \delta/2$ và $a^* \in A a$. Với $\lVert z \rVert \le \delta/2$, điểm $a + z$ có chuẩn không vượt quá $\delta$, nên $\langle z, a^* \rangle \le f(a + z) \le M$. Lấy supremum theo các $z$ này, ta được $(\delta/2) \lVert a^* \rVert \le M$. Vậy $K = 2M/\delta$ dùng được trên hình cầu bán kính $\delta/2$.
:::

Tại một điểm biên, cận này không còn đúng. Trên $\mathbb{R}$, nón pháp tuyến $N_{[0, 1]}$ đơn điệu cực đại, $0 \in \operatorname{dom} N_{[0, 1]}$, và $N_{[0, 1]}(0) = (-\infty, 0]$ không bị chặn.

## Các toán tử hemi-liên tục

Một ánh xạ $A \colon X \to X^*$, xác định trên toàn bộ $X$, là *hemi-liên tục* khi nó liên tục từ mỗi đường thẳng vào $X^*$ với tôpô yếu-sao. Nghĩa là $t \mapsto \langle z, A(x + t y) \rangle$ liên tục trên $\mathbb{R}$ với mọi $x, y, z \in X$.

::: proposition prop:mxmn-hemicontinuous (Các ánh xạ đơn điệu hemi-liên tục) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Banach"}
Cho $A \colon X \to X^*$ đơn điệu và hemi-liên tục, với $\operatorname{dom} A = X$.

1. Nếu $u \in X$ và $h \in X^*$ thỏa mãn $\langle u - v, h - A v \rangle \ge 0$ với mọi $v \in X$, thì $A u = h$. Vậy $A$ đơn điệu cực đại.
2. Nếu $x_n \to x$ theo chuẩn, thì $\langle z, A x_n \rangle \to \langle z, A x \rangle$ với mọi $z \in X$.
:::

::: proof
(1) Cho $z \in X$ và $t > 0$, và đặt $v = u - t z$. Khi đó $\langle t z, h - A(u - t z) \rangle \ge 0$. Chia cho $t$ và cho $t \downarrow 0$. Tính hemi-liên tục cho $\langle z, h - A u \rangle \ge 0$. Điều tương tự đúng với $-z$, nên $\langle z, h - A u \rangle = 0$ với mọi $z$, và $h = A u$.

(2) Mọi điểm đều nằm trong phần trong của $\operatorname{dom} A = X$, nên @thm:mxmn-locally-bounded cho $K$ với $\lVert A x_n \rVert \le K$ khi $n$ đủ lớn. Cố định $z$ và $t > 0$. Tính đơn điệu tại $x_n$ và $x - t z$ cho
$$ t \langle z, A x_n \rangle \ge - K \lVert x_n - x \rVert + \langle x_n - x + t z, A(x - t z) \rangle . $$
Cho $n \to \infty$: $\liminf_n \langle z, A x_n \rangle \ge \langle z, A(x - t z) \rangle$. Cho $t \downarrow 0$: $\liminf_n \langle z, A x_n \rangle \ge \langle z, A x \rangle$. Với $-z$ thay cho $z$, ta được $\limsup_n \langle z, A x_n \rangle \le \langle z, A x \rangle$.
:::

Trong (1), không thể bỏ giả thiết miền hữu hiệu là toàn bộ không gian. Trên $\mathbb{R}$, ánh xạ đồng nhất hạn chế trên $[0, 1]$ đơn điệu và liên tục, và nó không cực đại: đồ thị lớn hơn của $I + N_{[0, 1]}$ là đơn điệu.

## Nhiễu Lipschitz

Từ đây trở đi, ta lại làm việc trong $H$.

::: lemma lem:mxmn-lipschitz-sum (Nhiễu Lipschitz) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại, và cho $C \colon H \to H$ đơn điệu và $L$-Lipschitz. Khi đó $A + C$ đơn điệu cực đại.
:::

::: proof
Tổng này đơn điệu. Cố định $y$, và đặt $t = 1/(1 + L^2)$. Bao hàm thức $y \in x + A x + C x$ tương đương với $(1 - t) x - t C x + t y \in x + t A x$, tức là với $x = \Phi(x)$, trong đó
$$ \Phi(x) = J_{tA} \bigl( (1 - t) x - t C x + t y \bigr) . $$
Với $d = x - x'$, tính đơn điệu của $C$ cho $\lVert (1 - t) d - t (C x - C x') \rVert^2 \le ((1 - t)^2 + t^2 L^2) \lVert d \rVert^2 = \frac{L^2}{1 + L^2} \lVert d \rVert^2$. Giải thức là không giãn theo @thm:mxmn-resolvent, nên $\Phi$ là một ánh xạ co của $H$. Định lý điểm bất động Banach (@thm:cmap-banach) cho một điểm bất động. Vậy $\operatorname{ran}(I + A + C) = H$, và @thm:mxmn-minty kết thúc chứng minh.
:::

## Định lý về tổng

::: theorem thm:mxmn-sum (Tổng của các toán tử đơn điệu cực đại) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ và $B$ đơn điệu cực đại trên $H$ với $\operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B \ne \emptyset$. Khi đó $A + B$ đơn điệu cực đại.
:::

Kế hoạch của chứng minh. Theo @thm:mxmn-minty, ta phải giải $y \in x + A x + B x$. Ta thay $B$ bằng xấp xỉ Yosida $B_\lambda$ của nó và giải bằng @lem:mxmn-lipschitz-sum. Điểm trong làm cho các số hạng $B_\lambda x_\lambda$ bị chặn. Sau đó một ước lượng Cauchy cho một giới hạn khi $\lambda \downarrow 0$, và nhờ tính đóng của đồ thị, giới hạn đó là nghiệm cần tìm.

::: proof
*Đưa về trường hợp đơn giản.* Lấy $x_0 \in \operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B$ và $a_0 \in A x_0$. Các toán tử $x \mapsto A(x + x_0) - a_0$ và $x \mapsto B(x + x_0)$ đơn điệu cực đại, và tổng của chúng cực đại khi và chỉ khi $A + B$ cực đại. Vậy ta có thể giả sử $0 \in A 0$ và $0 \in \operatorname{int} \operatorname{dom} B$. Theo @thm:mxmn-locally-bounded, có $r > 0$ và $M$ sao cho $\lVert z \rVert \le r$ kéo theo $z \in \operatorname{dom} B$ và $\lVert v \rVert \le M$ với $v \in B z$. Cho $b_0 = B^0 0$.

*Các nghiệm xấp xỉ.* Cố định $y \in H$ và $\lambda \in (0, 1]$. Theo @prop:mxmn-yosida, $B_\lambda$ đơn điệu và $(1/\lambda)$-Lipschitz, nên @lem:mxmn-lipschitz-sum và @thm:mxmn-minty cho $x_\lambda$ với $y \in x_\lambda + A x_\lambda + B_\lambda x_\lambda$. Đặt
$$ w_\lambda = B_\lambda x_\lambda , \qquad p_\lambda = J_{\lambda B} x_\lambda , \qquad a_\lambda = y - x_\lambda - w_\lambda \in A x_\lambda . $$
Khi đó $w_\lambda \in B p_\lambda$ và $x_\lambda - p_\lambda = \lambda w_\lambda$.

*Cận thứ nhất.* Tính đơn điệu của $A$ tại $0$ cho $\langle a_\lambda, x_\lambda \rangle \ge 0$. Tính đơn điệu của $B_\lambda$ cho $\langle w_\lambda - B_\lambda 0, x_\lambda \rangle \ge 0$, và $\lVert B_\lambda 0 \rVert \le \lVert b_0 \rVert$. Vậy
$$ \langle y - x_\lambda, x_\lambda \rangle = \langle a_\lambda + w_\lambda, x_\lambda \rangle \ge - \lVert b_0 \rVert \lVert x_\lambda \rVert , $$
và $\lVert x_\lambda \rVert \le K = \lVert y \rVert + \lVert b_0 \rVert$. Ngoài ra $\lVert p_\lambda - J_{\lambda B} 0 \rVert \le \lVert x_\lambda \rVert$ và $\lVert J_{\lambda B} 0 \rVert = \lambda \lVert B_\lambda 0 \rVert \le \lVert b_0 \rVert$, nên $\lVert p_\lambda \rVert \le K + \lVert b_0 \rVert$.

*Cận thứ hai: ở đây ta dùng điểm trong.* Cho $\lVert z \rVert \le r$ và $v \in B z$. Tính đơn điệu của $B$ trên $(p_\lambda, w_\lambda)$ và $(z, v)$ cho $\langle w_\lambda, z \rangle \le \langle w_\lambda, p_\lambda \rangle - \langle v, p_\lambda - z \rangle$. Tiếp theo, $\langle w_\lambda, p_\lambda \rangle = \langle w_\lambda, x_\lambda \rangle - \lambda \lVert w_\lambda \rVert^2 \le \langle w_\lambda, x_\lambda \rangle$, và
$$ \langle w_\lambda, x_\lambda \rangle = \langle y - x_\lambda, x_\lambda \rangle - \langle a_\lambda, x_\lambda \rangle \le \lVert y \rVert K . $$
Vậy $\langle w_\lambda, z \rangle \le \lVert y \rVert K + M (K + \lVert b_0 \rVert + r)$ với mọi $\lVert z \rVert \le r$. Lấy supremum theo $z$, ta được $\lVert w_\lambda \rVert \le W$, với $W = (\lVert y \rVert K + M (K + \lVert b_0 \rVert + r))/r$ không phụ thuộc $\lambda$.

*Ước lượng Cauchy.* Cho $\lambda, \mu \in (0, 1]$, và viết $\alpha = \lVert w_\lambda \rVert$ và $\beta = \lVert w_\mu \rVert$. Tính đơn điệu của $A$ trên $(x_\lambda, a_\lambda)$ và $(x_\mu, a_\mu)$ cho $\lVert x_\lambda - x_\mu \rVert^2 \le - \langle w_\lambda - w_\mu, x_\lambda - x_\mu \rangle$. Dùng $x_\lambda = p_\lambda + \lambda w_\lambda$ và tính đơn điệu của $B$:
$$ \langle w_\lambda - w_\mu, x_\lambda - x_\mu \rangle \ge \langle w_\lambda - w_\mu, \lambda w_\lambda - \mu w_\mu \rangle \ge \lambda \alpha^2 + \mu \beta^2 - (\lambda + \mu) \alpha \beta \ge - \tfrac14 (\lambda \beta^2 + \mu \alpha^2) . $$
Bước cuối cộng thêm $\lambda (\alpha - \beta/2)^2 + \mu (\beta - \alpha/2)^2 \ge 0$. Do đó
$$ \lVert x_\lambda - x_\mu \rVert^2 \le \tfrac14 (\lambda + \mu) W^2 . $$ {#eq:mxmn-sum-cauchy}

*Giới hạn.* Theo @eq:mxmn-sum-cauchy, $x_\lambda \to x$ với một $x$ nào đó khi $\lambda \downarrow 0$. Ngoài ra $\lVert p_\lambda - x_\lambda \rVert = \lambda \lVert w_\lambda \rVert \le \lambda W$, nên $p_\lambda \to x$. Lấy $\lambda_n \downarrow 0$ với $w_{\lambda_n} \rightharpoonup w$, theo @thm:wtop-reflexive-ball. @prop:mxmn-closed-graph áp dụng cho $(p_{\lambda_n}, w_{\lambda_n}) \in \operatorname{gra} B$ cho $w \in B x$. Áp dụng cho $(x_{\lambda_n}, a_{\lambda_n}) \in \operatorname{gra} A$, với $a_{\lambda_n} \rightharpoonup y - x - w$, nó cho $y - x - w \in A x$. Vậy $y \in x + A x + B x$. Do đó $\operatorname{ran}(I + A + B) = H$, và @thm:mxmn-minty chứng tỏ rằng $A + B$ cực đại.
:::

Cho $f, g \in \Gamma_0(H)$, và giả sử có một điểm của $\operatorname{dom} \partial f$ nằm trong $\operatorname{int} \operatorname{dom} \partial g$. Khi đó toán tử $\partial f + \partial g$ cực đại và nằm trong $\partial(f + g)$. Cả hai đều đơn điệu, nên chúng bằng nhau. Đây là một dạng của quy tắc tổng @thm:cvsd-sum-rule trong $H$, với một giả thiết khác.

::: example ex:mxmn-disks (Hai hình tròn)
Cho $C_1$ và $C_2$ là các hình tròn đóng bán kính $1$ với tâm $(-1, 0)$ và $(1, 0)$. Chúng chỉ gặp nhau tại $0$. Pháp tuyến ngoài của $C_1$ tại $0$ là $(1, 0)$, nên $N_{C_1}(0) = \{ (t, 0) : t \ge 0 \}$. Tương tự, $N_{C_2}(0) = \{ (-t, 0) : t \ge 0 \}$. Vậy $\operatorname{dom}(N_{C_1} + N_{C_2}) = \{ 0 \}$, và
$$ \operatorname{gra}(N_{C_1} + N_{C_2}) = \{ 0 \} \times (\mathbb{R} \times \{ 0 \}) . $$
Giao của hai hình tròn là $\{ 0 \}$, và $N_{\{ 0 \}} = \partial(\iota_{C_1} + \iota_{C_2})$ có đồ thị $\{ 0 \} \times \mathbb{R}^2$. Toán tử này đơn điệu và đồ thị của nó chứa thực sự đồ thị của tổng, nên tổng không cực đại. Điểm $(0, 1)$ nằm trong $N_{\{0\}}(0)$ và không nằm trong tổng. Ở đây $0$ không là điểm trong của $C_1$ hay của $C_2$, nên @thm:mxmn-sum không áp dụng được. @fig:mxmn-disks cho thấy hai hình tròn và các nón pháp tuyến của chúng tại $0$.
:::

::: figure fig:mxmn-disks {fig=c17-mxmn-disks width=0.7}
Các hình tròn $C_1$ và $C_2$ tiếp xúc nhau tại $0$. Các nón pháp tuyến tại $0$ là hai tia nằm ngang. Tổng của chúng là đường thẳng nằm ngang, còn $N_{\{0\}}(0)$ là cả mặt phẳng và chứa vectơ thẳng đứng $(0, 1)$.
:::

## Bất đẳng thức biến phân

Cho $C$ khác rỗng, đóng và lồi, và cho $F \colon H \to H$. Bất đẳng thức biến phân yêu cầu tìm $x \in C$ với
$$ \langle F(x), y - x \rangle \ge 0 \qquad \text{với mọi } y \in C . $$ {#eq:mxmn-vi}
Theo công thức cho $N_C$ từ Chương 3, @eq:mxmn-vi nói rằng $-F(x) \in N_C(x)$, tức là $0 \in (F + N_C)(x)$. Nếu $F$ đơn điệu và Lipschitz, thì $F + N_C$ cực đại theo @lem:mxmn-lipschitz-sum, và các không điểm của nó tạo thành một tập lồi đóng theo @prop:mxmn-closed-graph. Chẳng hạn, trên $\mathbb{R}$ với $C = [0, \infty)$ và $F(x) = x + 1$, bất đẳng thức chỉ đúng tại $x = 0$: ở đó $F(0) = 1$ và $-1 \in N_C(0) = (-\infty, 0]$. @sec:mxmn-splitting đưa ra các phương pháp tìm những không điểm như vậy.

::: check chk:mxmn-sums
1. Cho $A = N_{[0, 1]}$ và $B = \partial \lvert \cdot \rvert$ trên $\mathbb{R}$. @thm:mxmn-sum có áp dụng được không? Tính $(A + B)(0)$.
2. Trong chứng minh của @thm:mxmn-sum, cận nào không còn đúng với các hình tròn của @ex:mxmn-disks?
3. Giải @eq:mxmn-vi trên $\mathbb{R}$ với $C = [0, 1]$ và $F(x) = x - 2$.
:::
