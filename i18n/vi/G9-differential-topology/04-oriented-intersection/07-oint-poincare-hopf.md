---
title: "Điểm bất động và không điểm"
source: content/G9-differential-topology/04-oriented-intersection/07-oint-poincare-hopf.md
source_hash: "37d73830"
translator: agent
reviewed_by: ""
---

Một điểm bất động của $f \colon M \to M$ là một điểm mà ở đó đồ thị của $f$ gặp đường chéo. Một không điểm của một trường vectơ là một điểm bất động của dòng của trường đó. Vậy cùng một số giao đếm cả hai, và đối đồng điều tính được số này.

## Lớp của đường chéo

Cho $M$ là một đa tạp compact liên thông có định hướng, có số chiều $m \geq 1$, không có biên. Đa tạp $M \times M$ mang định hướng tích, và đường chéo $\Delta$ mang định hướng của $M$. Ta viết $H^q(M)$ cho đối đồng điều de Rham. Cho $a_1, a_2, \dots$ là một cơ sở của $H^*(M)$, trong đó $a_i$ có bậc $q_i$. Theo đối ngẫu Poincaré (@prop:drc-poincare-duality), có một cơ sở đối ngẫu $b_1, b_2, \dots$, trong đó $b_j$ có bậc $m - q_j$ và
$$ \int_M a_i \wedge b_j = \delta_{ij} . $$ {#eq:oint-dual-basis}
Khi các bậc khác nhau, $q_i \neq q_j$, dạng $a_i \wedge b_j$ không có bậc $m$, và ta quy ước tích phân bằng $0$. Cho $\pi_1, \pi_2 \colon M \times M \to M$ là các phép chiếu. Đa tạp $M$ là một phức CW hữu hạn theo @thm:pou-triangulation. Chương 6 cho kiểu đồng luân của một phức như vậy mà không cần phép tam giác phân. Theo công thức Künneth (@thm:cup-kunneth) và định lý de Rham (@thm:drc-de-rham), các tích $\pi_1^*a_k \wedge \pi_2^*b_l$ là một cơ sở của $H^*(M \times M)$. Trong cơ sở này
$$ [\eta_\Delta] = \sum_i (-1)^{q_i m} \, \pi_1^* b_i \wedge \pi_2^* a_i . $$ {#eq:oint-diagonal-class}

Ta kiểm tra công thức này. Theo @prop:oint-dual-form, chỉ cần kiểm tra quy tắc @eq:oint-dual-rule cho các dạng $\omega = \pi_1^*a_k \wedge \pi_2^*b_l$ có bậc $m$, tức là khi $q_k = q_l = q$. Trên đường chéo, cả hai phép chiếu là ánh xạ đồng nhất của $M$. Vậy $\int_\Delta \omega = \int_M a_k \wedge b_l = \delta_{kl}$. Ở vế bên kia
$$ \pi_1^* b_i \wedge \pi_2^* a_i \wedge \pi_1^*a_k \wedge \pi_2^*b_l = (-1)^{q_i q} \, \pi_1^*(b_i \wedge a_k) \wedge \pi_2^*(a_i \wedge b_l) . $$
Tích phân trên $M \times M$ là $(-1)^{q_i q} \int_M b_i \wedge a_k \int_M a_i \wedge b_l$. Nó bằng $0$ khi $i \neq l$. Khi $i = l$ ta có $q_i = q$ và $b_i \wedge a_k = (-1)^{(m - q)q} a_k \wedge b_i$, nên nó bằng $(-1)^{q^2 + (m - q)q} \delta_{kl} = (-1)^{qm} \delta_{kl}$. Nhờ thừa số $(-1)^{q_i m}$ trong @eq:oint-diagonal-class, kết quả là $\delta_{kl}$, đúng như quy tắc đòi hỏi.

## Đếm các điểm bất động

Một điểm bất động $x$ của một ánh xạ trơn $f$ là không suy biến nếu $\det(1 - df_x) \neq 0$, tức là nếu $1$ không phải là giá trị riêng của $df_x \colon T_xM \to T_xM$. Số Lefschetz $L(f)$ là tổng đan dấu các vết của $f$ trên các nhóm đồng điều (@def:lef-number). **Công thức điểm bất động Lefschetz** nói rằng $L(f)$ đếm có dấu các điểm bất động của $f$.

::: theorem thm:oint-lefschetz-count (Công thức điểm bất động Lefschetz) {lean="none: Mathlib không có số Lefschetz và không có lý thuyết giao"}
Cho $M$ là một đa tạp compact liên thông có định hướng, có số chiều $m \geq 1$, không có biên. Cho $f \colon M \to M$ liên tục, với ánh xạ đồ thị $\gamma_f(x) = (x, f(x))$.

1. $I(\gamma_f, \Delta) = L(f)$.
2. Nếu $f$ trơn và mọi điểm bất động của nó không suy biến thì số điểm bất động là hữu hạn, và
$$ \sum_{f(x) = x} \operatorname{sign} \det(1 - df_x) = L(f) . $$ {#eq:oint-lefschetz}
:::

::: proof
1. Cả hai vế chỉ phụ thuộc vào lớp đồng luân của $f$, nên ta có thể giả sử $f$ trơn. Theo @thm:oint-intersection-form và @eq:oint-diagonal-class
$$ I(\gamma_f, \Delta) = \int_M \gamma_f^* \eta_\Delta = \sum_i (-1)^{q_i m} \int_M b_i \wedge f^* a_i . $$
Đặt $f^*a_i = \sum_j c_{ji} a_j$, trong đó chỉ có các $j$ với $q_j = q_i$. Khi đó $\int_M b_i \wedge f^*a_i = c_{ii} (-1)^{(m - q_i) q_i}$. Dấu $(-1)^{q_i m + (m - q_i) q_i}$ bằng $(-1)^{q_i}$. Vậy tổng là $\sum_q (-1)^q \operatorname{tr}(f^* | H^q(M))$. Không gian $H^q(M)$ là đối ngẫu của $H_q(M; \mathbb{R})$, và $f^*$ là chuyển vị của $f_*$ (@thm:drc-de-rham, @thm:coh-uct). Vậy các vết là vết của $f_*$, cũng là vết trên $\mathbb{Q}$, và tổng là $L(f)$.

2. Đặt $A = df_x$ trong một cơ sở dương của $T_xM$. Theo @eq:oint-sign, dấu của giao điểm của $\gamma_f$ và $\Delta$ tại $x$ là dấu của
$$ \det \begin{pmatrix} I & I \\ A & I \end{pmatrix} = \det \begin{pmatrix} I & I \\ 0 & I - A \end{pmatrix} = \det (I - A) . $$ {#eq:oint-graph-det}
Vậy $\gamma_f \pitchfork \Delta$ khi và chỉ khi mọi điểm bất động không suy biến. Vế trái của @eq:oint-lefschetz là $I(\gamma_f, \Delta)$.
:::

Theo @thm:lef-lefschetz, $f$ có một điểm bất động nếu $L(f) \neq 0$. Với một ánh xạ trơn có các điểm bất động không suy biến, giờ đây ta biết số điểm bất động, đếm có dấu.

::: example ex:oint-fixed-points (Ba ánh xạ)
*Một phép quay của $S^2$* một góc $s$ không phải là bội của $2\pi$ thì giữ cố định hai cực. Tại một cực, $df$ là phép quay một góc $\pm s$, và $\det(1 - df) = 2 - 2\cos s > 0$. Tổng là $2$, và $L = 1 + 1 = 2$.

*Ánh xạ của $T^2$ với ma trận $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.* Ở đây $\det(1 - A) = (-1) \cdot 0 - 1 = -1$. Theo @thm:lef-torus, có một điểm bất động, đó là $\mathbf{0}$, với dấu $-1$. Các vết trên $H_0$, $H_1$, $H_2$ là $1$, $3$, $1$, nên $L = 1 - 3 + 1 = -1$.

*Ánh xạ $z \mapsto z^d$ của $S^1$.* Các vết là $1$ và $d$, nên $L = 1 - d$. Với $d \neq 1$, có $|d - 1|$ điểm bất động với $df = d$. Mỗi điểm có dấu của $1 - d$.
:::

## Dòng của một trường

Cho $V$ là một trường trơn trên một đa tạp compact không có biên, và cho $\theta_t$ là dòng của nó, xác định với mọi $t$ (@thm:vff-compact-complete). Một không điểm của $V$ là một điểm bất động của mỗi $\theta_t$. Một quỹ đạo đóng có chu kỳ $t$ cũng gồm các điểm bất động của $\theta_t$, nhưng với $t \neq 0$ nhỏ thì không có quỹ đạo nào như vậy. @fig:oint-flow cho thấy ví dụ nhỏ nhất.

::: figure fig:oint-flow {fig=g9-oint-flow width=0.95}
(a) Trường $v(x) = \frac{1}{2\pi}\sin(2\pi x)$ trên đường tròn $\mathbb{R}/\mathbb{Z}$. Trường rời $0$ và đi về $\frac{1}{2}$. (b) Đồ thị $\Gamma$ của $\theta_{-t}$ với $t = 0.8$ chỉ gặp đường chéo $\Delta$ tại hai không điểm. Tại $0$, độ dốc của $\Gamma$ nhỏ hơn $1$, nên $1 - \theta_{-t}' > 0$. Tại $\frac{1}{2}$, độ dốc lớn hơn $1$. Các dấu này chính là các chỉ số.
:::

::: lemma lem:oint-short-time (Điểm bất động của dòng trong một thời gian ngắn) {lean="none: Mathlib không có chỉ số của không điểm của một trường vectơ"}
Cho $M$ là một đa tạp compact có số chiều $m \geq 1$, không có biên, và cho $V$ là một trường trơn có mọi không điểm đều không suy biến, với dòng $\theta_t$. Có một $\varepsilon > 0$ sao cho

1. với $0 < |t| < \varepsilon$, các điểm bất động của $\theta_t$ chính là các không điểm của $V$;
2. với $0 < t < \varepsilon$ và với mỗi không điểm $p$, dấu của $\det \bigl( 1 - d(\theta_{-t})_p \bigr)$ là $\operatorname{ind}_p(V)$.
:::

::: proof
Cho $x_0 \in M$, và xét một bản đồ tại $x_0$. Với $|t|$ nhỏ và $x$ gần $x_0$
$$ \theta_t(x) - x = \int_0^1 \frac{\partial}{\partial s} \theta_{st}(x) \, ds = t \, G(t, x) , \qquad G(t, x) = \int_0^1 V(\theta_{st}(x)) \, ds . $$ {#eq:oint-quotient}
Hàm $G$ trơn, và $G(0, x) = V(x)$. Với $t \neq 0$, điểm $x$ được $\theta_t$ giữ cố định khi và chỉ khi $G(t, x) = \mathbf{0}$.

*Ở gần một không điểm $p$.* Ánh xạ $(t, x) \mapsto (t, G(t, x))$ có đạo hàm khả nghịch tại $(0, p)$, vì $dV_p$ khả nghịch. Vậy nó là đơn ánh với $|t| < \varepsilon_p$ và $x$ trong một lân cận $O_p$ (@thm:tgt-inverse-function). Ta có $G(t, p) = \mathbf{0}$ với mọi $t$ như vậy, nên không có $x \in O_p$ nào khác thỏa mãn $G(t, x) = \mathbf{0}$.

*Ở xa các không điểm.* Nếu $V(x_0) \neq \mathbf{0}$ thì $G(t, x) \neq \mathbf{0}$ với mọi $(t, x)$ gần $(0, x_0)$. Tập $M \setminus \bigcup_p O_p$ compact, nên ta phủ được nó bằng hữu hạn lân cận như vậy. Số không điểm cũng hữu hạn, nên có một $\varepsilon$ chung cho phần 1.

*Dấu.* Trong @eq:oint-quotient, thay $t$ bằng $-t$ rồi lấy đạo hàm tại điểm $p$. Ta được $1 - d(\theta_{-t})_p = t \, D_xG(-t, p)$. Định thức là $t^m \det D_xG(-t, p)$. Với $t > 0$ nhỏ, nó có dấu của $\det D_xG(0, p) = \det dV_p$, và dấu này là chỉ số theo @lem:oint-index-diffeo.
:::

Thời gian $-t$ là lựa chọn đúng. Với thời gian $t > 0$, dấu của $\det(1 - d\theta_t)$ là $(-1)^m \operatorname{ind}_p(V)$.

## Định lý Poincaré-Hopf

Bây giờ ta áp dụng công thức cho dòng của một trường vectơ. Kết quả là **định lý Poincaré-Hopf cho đa tạp**.

::: theorem thm:oint-poincare-hopf (Định lý Poincaré-Hopf cho đa tạp) {lean="none: Mathlib không có chỉ số của không điểm của một trường vectơ"}
Cho $M$ là một đa tạp compact không có biên, và cho $V$ là một trường vectơ liên tục trên $M$ có hữu hạn không điểm. Khi đó
$$ \sum_{V(p) = 0} \operatorname{ind}_p(V) = \chi(M) . $$ {#eq:oint-poincare-hopf}
:::

::: proof
Với $m = 0$, cả hai vế đều là số điểm. Cho $m \geq 1$. Cả hai vế có tính cộng tính theo các thành phần, nên ta có thể giả sử $M$ liên thông. Theo @thm:pou-triangulation, $\chi(M)$ được định nghĩa, và theo @prop:lef-homotopy-invariance, nó bằng $L(\mathrm{id}_M)$.

*$M$ định hướng được.* Bước 1 trong chứng minh của @thm:oint-index-sum cho một trường trơn có các không điểm không suy biến và có cùng tổng các chỉ số. Vậy ta có thể giả sử $V$ là một trường như vậy, và chọn $t$ với $0 < t < \varepsilon$ như trong @lem:oint-short-time. Ánh xạ $\theta_{-t}$ đồng luân với ánh xạ đồng nhất qua $\theta_{-st}$, $s \in [0, 1]$. Vậy
$$ \chi(M) = L(\theta_{-t}) = \sum_{\theta_{-t}(p) = p} \operatorname{sign} \det \bigl( 1 - d(\theta_{-t})_p \bigr) = \sum_{V(p) = 0} \operatorname{ind}_p(V) . $$

*$M$ không định hướng được.* Cho $\pi \colon \widetilde{M} \to M$ là phủ kép định hướng (@prop:stk-double-cover). Đó là một đa tạp compact có định hướng, và $\pi$ là một vi phôi địa phương. Trường $\widetilde{V}(q) = d\pi_q^{-1}(V(\pi(q)))$ có hai không điểm trên mỗi không điểm $p$ của $V$, và cả hai có chỉ số $\operatorname{ind}_p(V)$ theo @lem:oint-index-diffeo. Vậy hai lần tổng của $V$ là tổng của $\widetilde{V}$, và tổng này bằng $\chi(\widetilde{M})$. Theo @prop:cell-covering-euler, $\chi(\widetilde{M}) = 2\chi(M)$.
:::

Với các mặt có định hướng, đây là một định lý của G3. G5 chứng minh một hệ quả trong trường hợp tổng quát: trên một đa tạp đóng có $\chi(M) \neq 0$, mọi trường đều có không điểm (@thm:lef-euler). Bây giờ, từ mỗi trường có hữu hạn không điểm, ta đều tính được $\chi(M)$.

## Các trường không có không điểm

Nếu $\chi(M) = 0$, một trường vẫn có thể có các không điểm, nhưng các chỉ số của chúng khử lẫn nhau. Định lý về bậc cho phép ta loại bỏ các không điểm này.

::: theorem thm:oint-hopf-field (Các trường không có không điểm) {lean="none: Mathlib không có chỉ số của không điểm của một trường vectơ"}
Cho $M$ là một đa tạp compact liên thông có số chiều $m \geq 1$, không có biên. Khi đó $M$ có một trường vectơ trơn không có không điểm khi và chỉ khi $\chi(M) = 0$.
:::

::: proof
Nếu có một trường không có không điểm thì $\chi(M) = 0$ theo @thm:oint-poincare-hopf. Bây giờ giả sử $\chi(M) = 0$. Với $m = 1$, đa tạp là một đường tròn, và nó có trường $\partial_\theta$. Cho $m \geq 2$. Như trong Bước 2 của chứng minh của @thm:oint-index-sum, chọn các trường trơn $w_i$ sinh ra $T_xM$ tại mỗi $x$. Theo @thm:trnv-parametric, có một trường $V = \sum_i s_i w_i$ hoành với lát cắt không, nên các không điểm của nó không suy biến. Theo @lem:oint-move-points, có một vi phôi $\phi$ của $M$ đưa mọi không điểm vào phần trong của một quả cầu đóng $B$ trong một bản đồ. Thay $V$ bằng trường $\phi_*V$, trường này có cùng các chỉ số. Trên $B$, nó là một ánh xạ $v \colon B \to \mathbb{R}^m$. Theo @lem:oint-direction, bậc của $v/|v|$ trên $\partial B$ là tổng các chỉ số, tức là $\chi(M) = 0$. Vậy, như trong Bước 1 của chứng minh của @thm:oint-hopf-degree, có một ánh xạ liên tục $g \colon B \to \mathbb{R}^m$ không có không điểm và có $g = v$ trên $\partial B$. Trường bằng $g$ trên $B$ và bằng $V$ ở bên ngoài $B$ thì liên tục và không có không điểm. Độ dài của nó có một giá trị nhỏ nhất dương trên $M$. Vậy một trường trơn đủ gần nó cũng không có không điểm.
:::

Khi số chiều là $0$, trường duy nhất là trường không, và $\chi(M) > 0$. Vậy trong mọi mặt đóng liên thông, chỉ có mặt xuyến và chai Klein có một trường không có không điểm. Mọi đa tạp đóng có số chiều lẻ đều có một trường như vậy, theo @prop:pdual-odd-euler. Với $S^1$ và $S^3$ ta có thể viết ra trường này; với một $3$-đa tạp tổng quát, định lý cho trường đó mà không kèm công thức.

::: check chk:oint-poincare-hopf
1. Một trường trên một mặt đóng có ba không điểm, với các chỉ số $2$, $-1$ và $-3$. Đó có thể là những mặt nào?
2. Tại sao trường trên đường tròn trong @fig:oint-flow có tổng $0$, và @eq:oint-lefschetz nói gì đối với dòng của nó?
3. Có ánh xạ $f \colon S^2 \to S^2$ nào có bậc $1$ mà không có điểm bất động không? Còn với bậc $-1$?
:::
