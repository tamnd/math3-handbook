---
title: "Đa diện xác định đa tạp"
source: content/G16-symplectic-geometry/07-convexity-toric/07-delz-uniqueness.md
source_hash: "983d536b"
translator: agent
reviewed_by: ""
---

Hai đa tạp toric có cùng một đa diện thì đẳng cấu. Chứng minh trước hết so sánh các mảnh nhỏ, rồi sửa các ánh xạ địa phương cho đến khi chúng khớp với nhau.

Cho $U$ là một tập con mở tương đối của một đa diện Delzant $\Delta$, và cho $U^\circ$ là phần trong của nó trong $\mathbb{R}^n$. Trong mục này, ta gọi một hàm liên tục $g$ trên $U$ là *trơn* nếu nó trơn trên $U^\circ$ và mỗi đạo hàm riêng của nó, với cấp bất kỳ, mở rộng được thành một hàm liên tục trên $U$. Ta cũng viết $\partial^\alpha g$ cho mở rộng đó. Với một đa tạp toric $M$ có ảnh $\Delta$, cho $M_U = \mu^{-1}(U)$.

## Các hàm của các bình phương

Theo @prop:delz-image, ánh xạ mômen có dạng $\mu = \mu(x) + \sum_i a_ib_i + \sum_j s_jw_j$ với $s_j = \pi\lvert z_j\rvert^2$ trong các tọa độ $(q, a, z)$ ở gần một quỹ đạo. Ở đây các $b_i$ và $w_j$ cùng nhau là một cơ sở của $\mathbb{Z}^n$. Vậy ta phải so sánh các hàm của $(a, s)$ với các hàm của $(a, z)$. Cho $D$ là một hình cầu trong $\mathbb{R}^r$ và $\varepsilon > 0$.

::: lemma lem:delz-even (Các hàm của bình phương) {lean="none: planned for a later Lean file of this chapter"}
1. Cho $G$ trơn trên $D \times [0, \varepsilon)^m$ theo nghĩa trên. Khi đó $h(a, z) = G(a, \pi\lvert z_1\rvert^2, \dots, \pi\lvert z_m\rvert^2)$ là một hàm trơn trên tập mà ở đó $a \in D$ và mọi $\pi\lvert z_j\rvert^2 < \varepsilon$.
2. Cho $g(a, x)$ trơn trên $D \times (-\rho, \rho)^m$ và chẵn theo mỗi biến $x_1, \dots, x_m$. Khi đó $G(a, s) = g(a, \sqrt{s_1}, \dots, \sqrt{s_m})$ trơn trên $D \times [0, \rho^2)^m$ theo nghĩa trên.
:::

::: proof
1. Ở nơi mọi $z_j \ne 0$, hàm $h$ trơn. Theo quy tắc dây chuyền, mỗi đạo hàm riêng là một tổng của các đa thức theo các tọa độ thực của $z$ nhân với các hàm $(\partial^\alpha G)(a, \pi\lvert z_1\rvert^2, \dots)$. Vậy nó mở rộng được thành một hàm liên tục trên cả miền. Cho $h_e$ là mở rộng của đạo hàm theo một phương tọa độ $e$. Với một điểm $y$ và một số nhỏ $\tau$, ta khẳng định rằng
$$ h(y + \tau e) - h(y) = \int_0^\tau h_e(y + \theta e)\,d\theta . $$
Điều này đúng nếu cả hai tọa độ thực của mỗi $z_j$ tại $y$ khác $0$, trừ các tọa độ theo phương $e$, vì khi đó đoạn thẳng không gặp các tập $z_j = 0$. Các $y$ như vậy là trù mật, và cả hai vế liên tục theo $y$. Vậy khẳng định đúng với mọi $y$. Do đó $\partial_eh = h_e$ ở mọi nơi. Cùng lập luận đó cho $h_e$ và mọi đạo hàm cấp cao hơn cho thấy $h$ trơn.
2. Hàm $G$ liên tục, và nó trơn ở nơi mọi $s_j > 0$. Ở đó, với $x_j = \sqrt{s_j}$,
$$ \partial_{s_1}G(a, s) = \frac{\partial_{x_1}g(a, x)}{2x_1} = \frac12\int_0^1 \partial_{x_1}^2g(a, \theta x_1, x_2, \dots, x_m)\,d\theta , $$
vì $\partial_{x_1}g = 0$ tại $x_1 = 0$. Vế phải là một hàm trơn của $(a, x)$, và nó chẵn theo mỗi $x_j$. Điều tương tự đúng với các $s_j$ khác, và cũng đúng với các đạo hàm theo $a$. Vậy mỗi đạo hàm cấp một của $G$ lại là một hàm thuộc loại trong khẳng định, và nó mở rộng liên tục được. Bằng quy nạp, điều này đúng với mọi đạo hàm.
:::

## Các tự đẳng cấu

Một *đẳng cấu phía trên $U$* giữa hai đa tạp toric $M$ và $M'$ có cùng ảnh $\Delta$ là một vi phôi $\Phi \colon M_U \to M'_U$ đẳng biến và symplectic, thỏa mãn $\mu' \circ \Phi = \mu$. Với $M = M'$, ta gọi nó là một *tự đẳng cấu phía trên $U$*. Một hàm trơn $f$ trên $U$ xác định một ánh xạ
$$ A_f \colon M_U \to M_U , \qquad A_f(x) = \nabla f(\mu(x)) \cdot x . $$ {#eq:delz-automorphism}
Ở đây $\nabla f(a) \in \mathbb{R}^n = \mathfrak{t}$ tác động qua lớp của nó trong $T^n$. Vậy $A_f$ quay mỗi thớ một lượng phụ thuộc vào thớ.

::: lemma lem:delz-local-automorphisms (Các tự đẳng cấu phía trên một tập lồi) {lean="none: Mathlib has no symplectic manifolds"}
Cho $U \subseteq \Delta$ là mở tương đối.

1. Với mỗi $f$ trơn trên $U$, ánh xạ $A_f$ là một tự đẳng cấu phía trên $U$, và $A_f \circ A_g = A_{f + g}$.
2. Nếu $U$ lồi và khác rỗng, thì mỗi tự đẳng cấu phía trên $U$ bằng $A_f$ với một hàm trơn $f$ trên $U$.
:::

::: proof
*Phần 1.* Theo @lem:delz-even, ánh xạ $\nabla f \circ \mu$ trơn, nên $A_f$ trơn. Nó đẳng biến vì $T^n$ giao hoán, và nó giữ nguyên $\mu$. Do đó $A_f(A_g(x)) = \nabla f(\mu(x)) \cdot \nabla g(\mu(x)) \cdot x$, và $A_{-f}$ là nghịch đảo của $A_f$. Còn lại việc chứng tỏ $A_f^*\omega = \omega$. Tập $M_{U^\circ}$ trù mật trong $M_U$, vì trong các tọa độ $(q, a, z)$ nó là tập mà ở đó mọi $z_j \ne 0$. Phía trên $U^\circ$, mọi nhóm con ổn định là tầm thường. Vậy @cor:delz-orbit-form cho các tọa độ $(q, a)$ với $\omega = \sum_i dq_i \wedge da_i$ và $\mu = \mu(x) + a$. Trong các tọa độ đó, $A_f$ cộng $\partial_if$ vào $q_i$, và
$$ A_f^*\omega - \omega = \sum_{i, j} \partial_j\partial_if\,da_j \wedge da_i = 0 . $$

*Phần 2.* Cho $\varphi$ là một tự đẳng cấu phía trên $U$. Mỗi thớ của $\mu$ là một quỹ đạo, nên $\varphi$ biến mỗi quỹ đạo thành chính nó.

*Bước 1. Một ánh xạ đến xuyến.* Ta chứng tỏ rằng $\varphi(x) = \theta(\mu(x)) \cdot x$ với một ánh xạ liên tục $\theta \colon U \to T^n$ mà các ánh xạ nâng địa phương lên $\mathbb{R}^n$ của nó là trơn. Phía trên $U^\circ$, xuyến tác động tự do, nên có nhiều nhất một $\theta$ như vậy trên $U^\circ$, và theo tính liên tục, trên $U$. Do đó chỉ cần tìm $\theta$ ở gần $\mu(x)$ với mỗi $x \in M_U$.

Lấy các tọa độ $F \colon K \times D \times B \to M$ của @prop:delz-image ở gần $x$, với các trọng $w_1, \dots, w_m$ là một cơ sở. Ta chọn $D$ và $B$ nhỏ đến mức ảnh nằm trong $M_U$. Ảnh là một hợp của các quỹ đạo, nên $\varphi$ biến nó thành chính nó. Ta viết
$$ \varphi(F(0, a, z)) = F(\kappa(a, z), a, \zeta(a, z)) $$
với các ánh xạ trơn $\kappa$ và $\zeta$. Nhóm con ổn định $H$ tác động lên $\mathbb{C}^m$ như nhóm mọi ma trận unita chéo. Vì $\varphi$ đẳng biến, $\kappa(a, h \cdot z) = \kappa(a, z)$ và $\zeta(a, h \cdot z) = h \cdot \zeta(a, z)$ với $h \in H$. Ngoài ra $\lvert\zeta_j\rvert = \lvert z_j\rvert$, vì $\varphi$ giữ nguyên $\mu$.

Bây giờ cho $z = x' \in \mathbb{R}^m$ là thực. Một phần tử $h$ có thể đổi dấu của một tọa độ $x'_i$. Vậy $\kappa(a, x')$ chẵn theo mỗi $x'_i$, và $\zeta_j(a, x')$ lẻ theo $x'_j$ và chẵn theo các biến khác. Vì $\zeta_j = 0$ khi $x'_j = 0$, ta được
$$ \zeta_j(a, x') = x'_jg_j(a, x') , \qquad g_j(a, x') = \int_0^1 (\partial_{x'_j}\zeta_j)(a, x'_1, \dots, \theta x'_j, \dots, x'_m)\,d\theta . $$
Hàm $g_j$ trơn và chẵn theo mỗi biến, và $\lvert g_j\rvert = 1$. Với $D$ và $B$ nhỏ, ta có thể nâng $\kappa$ lên $\mathfrak{k}$ và viết $g_j = e^{-2\pi i\theta_j}$ với các hàm nâng trơn. Các hàm nâng cũng chẵn. Thật vậy, nếu $x'_i$ đổi dấu, thì một hàm nâng thay đổi một hằng số, và hằng số này là $0$ tại $x'_i = 0$. Theo @lem:delz-even, các hàm nâng là các hàm trơn của $a$ và $s_j = \pi(x'_j)^2$, và do đó là các hàm trơn của điểm $\mu \in U$. Cho $\theta \in \mathfrak{t} = \mathfrak{k} \oplus \mathfrak{h}$ có phần trong $\mathfrak{k}$ là $\kappa$ và có phần trong $\mathfrak{h}$ là phần tử mà trên đó $w_j$ có giá trị $\theta_j$. Khi đó $\varphi(y) = \theta(\mu(y)) \cdot y$ với $y = F(0, a, x')$. Mỗi quỹ đạo trong ảnh chứa một điểm như vậy, và cả hai vế đẳng biến. Vậy công thức đúng với mọi $y$ trong ảnh của $F$.

*Bước 2. Một gradient.* Tập lồi $U$ là đơn liên, nên $\theta$ có một ánh xạ nâng liên tục $\hat\theta \colon U \to \mathbb{R}^n$ (@cor:covr-simply-connected-lift). Nó trơn, vì nó chỉ khác các ánh xạ nâng địa phương bởi các hằng số. Phía trên $U^\circ$, phép tính của Phần 1 cho
$$ 0 = \varphi^*\omega - \omega = \sum_i d\hat\theta_i \wedge da_i , $$
nên $\partial_j\hat\theta_i = \partial_i\hat\theta_j$ trên $U^\circ$. Cố định $a_0 \in U^\circ$ và cho
$$ f(a) = \int_0^1 \langle a - a_0, \hat\theta(a_0 + r(a - a_0))\rangle\,dr , \qquad a \in U . $$
Trên tập mở lồi $U^\circ$, đây là công thức quen thuộc cho một nguyên hàm, và $\nabla f = \hat\theta$. Hàm $f$ liên tục trên $U$, và $\hat\theta$ trơn trên đó, nên $f$ trơn trên $U$. Vậy $\varphi = A_f$.
:::

::: example ex:delz-sphere-twist (Các tự đẳng cấu của mặt cầu)
Cho $M = S^2$ với diện tích $c$ và $\Delta = [0, c]$. Một tự đẳng cấu quay mỗi đường tròn vĩ tuyến một góc phụ thuộc vào độ cao $a$. Góc này tính theo vòng là $f'(a)$. Tại các cực không có điều kiện nào ngoài tính trơn. Mỗi hàm trơn $\hat\theta$ trên $[0, c]$ là một $f'$, nên mỗi phép xoắn như vậy là symplectic. Với $n = 2$ có một điều kiện: hai góc là các đạo hàm riêng của cùng một hàm.
:::

## Định lý duy nhất

::: theorem thm:delz-uniqueness (Delzant) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega, \mu)$ và $(M', \omega', \mu')$ là các đa tạp symplectic toric có cùng ảnh $\Delta$. Khi đó có một vi phôi symplectic đẳng biến $\Phi \colon M \to M'$ với $\mu' \circ \Phi = \mu$.
:::

::: proof
*Bước 1. Các đẳng cấu địa phương.* Cho $a \in \Delta$, và chọn các điểm $x \in M$ và $x' \in M'$ phía trên $a$. Theo @thm:delz-convexity, các nón $C_x$ và $C_{x'}$ đều là nón $C$ của $\Delta$ tại $a$. Không gian con lớn nhất trong $C_x$ là $\mathfrak{h}^\circ$, vì các trọng độc lập modulo $\mathfrak{h}^\circ$. Vậy $x$ và $x'$ có các nhóm con ổn định với cùng một đại số Lie. Các nhóm con ổn định là liên thông, do đó bằng nhau. Trong $\mathfrak{t}^*/\mathfrak{h}^\circ = \mathfrak{h}^*$, ảnh của $C$ được sinh bởi các trọng. Chúng là một cơ sở của dàn, nên chúng là các vectơ nguyên thủy trên các cạnh của nón này. Vậy $x$ và $x'$ có cùng các trọng, sai khác thứ tự. Ta chọn cùng một xuyến $K$, cùng một cơ sở của dàn của nó, và các hình cầu nhỏ $D$ và $B$ cho cả hai điểm. Khi đó các ánh xạ $F$ và $F'$ của @cor:delz-orbit-form có cùng các công thức cho dạng, tác động và ánh xạ mômen. Ảnh của $F$ là $M_U$ với một lân cận $U$ của $a$ trong $\Delta$, vì nó mở và là một hợp của các thớ. Ảnh của $F'$ là $M'_U$ với cùng $U$ đó. Vậy $F' \circ F^{-1}$ là một đẳng cấu phía trên $U$.

*Bước 2. Các hình hộp.* Một hình hộp là một tích $I = I_1 \times \dots \times I_n$ của các khoảng mở bị chặn. Theo @thm:cpt-lebesgue-number, có một $\delta > 0$ sao cho có một đẳng cấu phía trên $\Delta \cap I$ với mỗi hình hộp $I$ có các cạnh ngắn hơn $\delta$. Với $0 \le j \le n$, cho $S_j$ là phát biểu sau:

*Có một đẳng cấu phía trên $\Delta \cap I$ với mỗi hình hộp $I$ mà trong đó $I_{j + 1}, \dots, I_n$ ngắn hơn $\delta$.*

Không có điều kiện nào trên $I_1, \dots, I_j$. Ta biết $S_0$, và $S_n$ cho một hình hộp lớn là định lý. Còn lại việc chứng minh $S_j$ từ $S_{j - 1}$ với $1 \le j \le n$ (@fig:delz-corrections).

*Bước 3. Một phương.* Cho $I$ là một hình hộp như trong $S_j$, và cho $I_j = (t_0, t_L)$. Chọn $t_0 < t_1 < \dots < t_L$ với $L \ge 2$ và các bước ngắn hơn $\delta/2$. Với $1 \le l < L$ cho
$$ U_l = \{ a \in \Delta \cap I : t_{l - 1} < a_j < t_{l + 1} \} , \qquad V_l = \{ a \in \Delta \cap I : a_j < t_{l + 1} \} . $$
Theo $S_{j - 1}$, có một đẳng cấu $\Phi_l$ phía trên mỗi $U_l$. Ta dựng lần lượt các đẳng cấu $\Psi_l$ phía trên $V_l$. Đẳng cấu cuối cùng là một đẳng cấu phía trên $V_{L - 1} = \Delta \cap I$. Cho $\Psi_1 = \Phi_1$. Giả sử ta đã có $\Psi_l$. Khi đó $V_{l + 1} = V_l \cup U_{l + 1}$, và
$$ V_l \cap U_{l + 1} = \{ a \in \Delta \cap I : t_l < a_j < t_{l + 1} \} . $$
Nếu tập này rỗng, thì $\Psi_l$ và $\Phi_{l + 1}$ xác định $\Psi_{l + 1}$. Nếu không, nó lồi, và $\Phi_{l + 1}^{-1} \circ \Psi_l$ là một tự đẳng cấu của $M$ phía trên nó. Theo @lem:delz-local-automorphisms, nó là $A_f$ với một hàm trơn $f$ trên phần chung. Lấy một $\eta > 0$ nhỏ và một hàm trơn $\chi$ của một biến với $\chi = 1$ trên $(-\infty, t_l + \eta]$ và $\chi = 0$ trên $[t_{l + 1} - \eta, \infty)$. Cho $\chi f$ là hàm $a \mapsto \chi(a_j)f(a)$ trên phần chung, và định nghĩa
$$ \Psi_{l + 1} = \begin{cases} \Psi_l & \text{phía trên } a_j < t_l + \eta , \\ \Phi_{l + 1} \circ A_{\chi f} & \text{phía trên } t_l < a_j < t_{l + 1} , \\ \Phi_{l + 1} & \text{phía trên } a_j > t_{l + 1} - \eta . \end{cases} $$ {#eq:delz-correction}
Ở nơi hai tập đầu gặp nhau, $\chi f = f$ và $\Phi_{l + 1} \circ A_f = \Psi_l$. Ở nơi hai tập cuối gặp nhau, $\chi f = 0$. Vậy $\Psi_{l + 1}$ được xác định tốt trên $M_{V_{l + 1}}$. Nó là một song ánh lên $M'_{V_{l + 1}}$, vì nó là song ánh phía trên mỗi tập trong ba tập và giữ nguyên ánh xạ mômen. Nó đẳng biến, symplectic và là một vi phôi địa phương, vì đây là các tính chất địa phương.
:::

::: figure fig:delz-corrections {fig=g16-delz-corrections width=0.95}
Bước của chứng minh theo phương $a_1$. (a) Các tập $V_l$ và $U_{l + 1}$ trong đa giác, với phần chung được tô đậm hơn. (b) Hàm $\chi$ của $a_1$ bằng $1$ ở gần $t_l$ và bằng $0$ ở gần $t_{l + 1}$, nên ánh xạ đã sửa nối $\Psi_l$ với $\Phi_{l + 1}$.
:::

Chứng minh thành công vì $f$ là một hàm. Một hàm cắt nhân với $f$ lại là một hàm, và nó cho một tự đẳng cấu. Với $n \ge 2$, nếu ta nhân các góc $\nabla f$ với một hàm cắt, thì nói chung kết quả không phải là một gradient, và khi đó ánh xạ không symplectic.

::: corollary cor:delz-classification (Phân loại) {lean="none: Mathlib has no symplectic manifolds"}
Ánh xạ $(M, \omega, \mu) \mapsto \mu(M)$ là một song ánh từ các đa tạp symplectic toric có số chiều $2n$, sai khác các đẳng cấu phía trên cả đa diện, đến các đa diện Delzant trong $\mathbb{R}^n$.
:::

::: proof
Ảnh là một đa diện Delzant theo @prop:delz-image. Mỗi đa diện Delzant xuất hiện theo @thm:delz-construction, và chỉ xuất hiện một lần theo @thm:delz-uniqueness.
:::

Delzant đã chứng minh điều này năm 1988 [@delzant1988]. Nếu ta không cố định hằng số trong ánh xạ mômen, thì đa diện được xác định sai khác một phép tịnh tiến. Nếu ta cũng cho phép một tự đẳng cấu của xuyến $T^n$, thì nó được xác định sai khác một ma trận trong $GL_n(\mathbb{Z})$. Định lý không nói khi nào hai đa tạp toric vi phôi symplectic với nhau mà không xét đến tác động. Mục sau có các ví dụ.

::: check chk:delz-uniqueness
1. Cho $f(a) = \frac12a_1$ trên một đa giác Delzant. $A_f$ là gì? Với những $f$ tuyến tính nào thì $A_f$ là ánh xạ đồng nhất?
2. Bước 3 dùng tính lồi của phần chung ở đâu?
3. Ảnh hình vành khăn của @fig:delz-components thuộc về $T^2 \times R$. Tìm một tự đẳng cấu phía trên hình vành khăn không có dạng $A_f$.
:::
