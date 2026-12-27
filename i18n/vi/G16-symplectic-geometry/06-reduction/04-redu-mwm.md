---
title: "Định lý Marsden, Weinstein và Meyer"
source: content/G16-symplectic-geometry/06-reduction/04-redu-mwm.md
source_hash: "5daccedd"
translator: agent
reviewed_by: ""
---

Bây giờ một nhóm cung cấp hai bước của @sec:redu-opening. Bước thứ nhất cố định các giá trị của một ánh xạ mômen, và bước thứ hai chia cho nhóm.

## Định lý

Cho một nhóm Lie compact $G$ tác động lên một đa tạp symplectic $(M, \omega)$ với một [[moment-map|ánh xạ mômen]] đẳng biến $\mu \colon M \to \mathfrak{g}^*$. Ta viết $Z = \mu^{-1}(0)$ cho mức không, $\iota \colon Z \to M$ cho phép bao hàm và $\pi \colon Z \to Z/G$ cho phép chiếu. Cả $M$ và $Z$ đều không nhất thiết phải compact.

::: theorem thm:redu-mwm (Marsden, Weinstein, Meyer) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
Cho $G$ tác động tự do lên $Z = \mu^{-1}(0)$, và cho $Z$ khác rỗng. Khi đó $Z$ là một đa tạp con nhúng của $M$, thương $Z/G$ là một đa tạp có số chiều $\dim M - 2\dim G$, và có đúng một $2$-dạng $\omega_{\mathrm{red}}$ trên nó với
$$ \pi^*\omega_{\mathrm{red}} = \iota^*\omega . $$ {#eq:redu-reduced-form}
Dạng này là symplectic.
:::

Đa tạp symplectic $(Z/G, \omega_{\mathrm{red}})$ là **không gian rút gọn**. Ta viết nó là $M//G$, và bước đi từ $M$ đến $M//G$ là **phép rút gọn symplectic** theo $G$. @fig:redu-hopf cho thấy ví dụ đầu tiên.

::: proof
*Mức.* Nếu $\mu(x) = 0$, thì $\mu(gx) = g \cdot 0 = 0$, vì $\mu$ đẳng biến. Vậy $G$ biến $Z$ thành chính nó. Mỗi điểm $x \in Z$ có nhóm con ổn định tầm thường, nên $\mu$ là một phép ngập tại $x$ (@prop:momt-differential). Vậy $0$ là một giá trị chính quy, và $Z$ là một đa tạp con nhúng với $\dim Z = \dim M - \dim G$ và
$$ W := T_xZ = \ker d\mu_x = \bigl( T_x(Gx) \bigr)^\omega . $$ {#eq:redu-level-tangent}

*Thương.* Nhóm compact $G$ tác động trơn và tự do lên $Z$. Theo @thm:redu-quotient, $Z/G$ là một đa tạp có số chiều $\dim M - 2\dim G$, và $\pi$ là một phép ngập có hạt nhân $T_x(Gx)$ tại $x$.

*Dạng.* Dạng $\iota^*\omega$ bất biến dưới $G$. Quỹ đạo $Gx$ nằm trong $Z$, nên
$$ W^\omega = T_x(Gx) \subseteq T_xZ = W . $$ {#eq:redu-orbit-in-level}
Vậy $W$ là đối đẳng hướng, và $\omega(\xi_M, v) = 0$ với $v \in W$. Do đó $\iota^*\omega$ là dạng cơ sở. @lem:redu-basic-forms cho đúng một dạng $\omega_{\mathrm{red}}$ với @eq:redu-reduced-form, và nó đóng vì $\iota^*\omega$ đóng.

*Không suy biến.* Ánh xạ $d\pi_x$ đồng nhất không gian tiếp xúc của $Z/G$ tại $\pi(x)$ với $W/W^\omega$. Ở đó $\omega_{\mathrm{red}}$ là dạng cảm sinh bởi $\omega$, và nó là symplectic theo @prop:slin-reduction.
:::

::: figure fig:redu-hopf {fig=g16-redu-hopf width=0.95}
Phép rút gọn của $\mathbb{C}^2$ theo đường tròn. (a) Mức $\mu = c$ trong $\mathbb{C}^2$ là một mặt cầu $S^3$, được vẽ như không gian $\mathbb{R}^3$ với một điểm ở vô cực. Các đường cong là các quỹ đạo của đường tròn. Các quỹ đạo có cùng một màu nằm trên một mặt xuyến. (b) Thương là một mặt cầu có diện tích $c$. Mỗi quỹ đạo là một điểm, và mỗi mặt xuyến là một vĩ tuyến.
:::

*Chứng minh cần những gì.* Tính compact của $G$ chỉ tham gia qua @thm:redu-quotient và @lem:redu-basic-forms. Định lý đúng cho mọi nhóm Lie $G$ nếu nó tác động tự do lên $Z$, nếu $Z/G$ là một đa tạp, và nếu $\pi$ là một phép ngập với các quỹ đạo là các thớ. Điều này bao gồm các phép tịnh tiến của hai vật. Ánh xạ thương của chúng là $(Q, r, p) \mapsto (r, p)$, và nó là một phép ngập.

## Các giá trị trung tâm khác

Cho $c \in \mathfrak{g}^*$ được tác động đối phụ hợp giữ cố định, tức là $g \cdot c = c$ với mọi $g \in G$. Ta gọi một giá trị như vậy là *trung tâm*. Khi đó $\mu - c$ cũng là một ánh xạ mômen đẳng biến. Nếu $G$ tác động tự do lên mức khác rỗng $\mu^{-1}(c)$, thì định lý cho không gian rút gọn tại mức $c$,
$$ M//_c G = \mu^{-1}(c)/G . $$ {#eq:redu-central-level}
Nếu $G$ là một xuyến, hay một nhóm giao hoán bất kỳ, thì mỗi $c$ đều là trung tâm. Với $G = SO(3)$ chỉ có $c = 0$ là trung tâm, và @sec:redu-stages xét các giá trị khác.

::: example ex:redu-cpn (Không gian xạ ảnh như một không gian rút gọn)
Cho $t \in \mathbb{R}/\mathbb{Z}$ tác động lên $\mathbb{C}^{n+1}$ bởi $t \cdot z = e^{-2\pi it}z$, với ánh xạ mômen $\mu = \pi\lvert z\rvert^2$. Với $c > 0$ mức là một mặt cầu, và tác động lên nó là tự do. Tại mức $c = \pi$ mặt cầu này là mặt cầu đơn vị, và @eq:redu-reduced-form là phương trình định nghĩa $\omega_{\mathrm{FS}}$. Vậy $\mathbb{C}^{n+1}//_\pi S^1 = (\mathbb{C}P^n, \omega_{\mathrm{FS}})$. Với mọi $c > 0$ không gian rút gọn là $\mathbb{C}P^n$ với dạng $\frac{c}{\pi}\omega_{\mathrm{FS}}$, và một đường thẳng có diện tích $c$ (@exr:redu-scaled-fs). Tại $c = 0$ mức là một điểm và tác động không tự do. Với $c < 0$ mức là rỗng.
:::

## Chuyển động rút gọn

Một hàm Hamilton đối xứng đi xuống thương, và dòng của nó cũng vậy.

::: proposition prop:redu-dynamics (Động lực học rút gọn) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
Trong @thm:redu-mwm cho $H$ là một hàm trơn trên $M$ với $H(gx) = H(x)$ với mọi $g$ và $x$.

1. Có đúng một hàm trơn $h$ trên $M//G$ với $h \circ \pi = H|_Z$.
2. Trường $X_H$ tiếp xúc với $Z$, và $d\pi(X_H) = X_h$ tại các điểm của $Z$.
3. Với $x \in Z$ quỹ đạo $\varphi_H^t(x)$ ở lại trong $Z$, và $\pi(\varphi_H^t(x)) = \varphi_h^t(\pi(x))$. Một vế được xác định tại đúng những thời điểm mà vế kia được xác định.
:::

::: proof
*Phần 1* là @cor:sie-characteristic.

*Phần 2.* Hàm $H$ không đổi trên các quỹ đạo của $G$, nên $\omega(X_H, \xi_M) = dH(\xi_M) = 0$ với mỗi $\xi$. Theo @eq:redu-level-tangent, $X_H(x)$ nằm trong $T_xZ$. Với $v \in T_xZ$
$$ \omega_{\mathrm{red}}(d\pi X_H, d\pi v) = \omega(X_H, v) = dH(v) = dh(d\pi v) . $$
Vì $d\pi_x$ là toàn ánh, $d\pi X_H$ thỏa mãn phương trình định nghĩa $X_h$.

*Phần 3.* Ánh xạ $\mu$ không đổi dọc theo các quỹ đạo của $X_H$ (@thm:momt-noether), nên chúng ở lại trong $Z$. Theo phần 2, ảnh của một quỹ đạo của $X_H$ là một quỹ đạo của $X_h$. Vậy $\varphi_h^t(\pi(x))$ được xác định mỗi khi $\varphi_H^t(x)$ được xác định. Giả sử $\varphi_H^t(x)$ được xác định với $0 \le t < b$ và không được xác định với $t = b$, trong khi $\varphi_h^t(\pi(x))$ được xác định với $0 \le t \le b$. Tập $K = \{ \varphi_h^t(\pi(x)) : 0 \le t \le b \}$ là compact. Theo @eq:redu-local-product, $\pi^{-1}(K)$ là một hợp hữu hạn của các ảnh của các tập $G \times K_i$ với $K_i$ compact, nên nó compact. Quỹ đạo của $x$ ở lại trong nó cho đến thời điểm $b$. Điều này mâu thuẫn với bổ đề thoát (@prop:vff-escape). Các thời điểm âm cũng như vậy với $-H$.
:::

Cùng phép tính như trong phần 2 cho $\{h_1, h_2\} \circ \pi = \{H_1, H_2\}$ trên $Z$ với hai hàm bất biến.

Chuyển động rút gọn nói ít hơn chuyển động ở trên. Nếu $\pi(x)$ là một điểm đứng yên của $h$, thì quỹ đạo của $x$ ở lại trong một quỹ đạo $Gx$ của nhóm. Trong ví dụ về hai vật, một cực tiểu của $V$ là một điểm đứng yên của $r$ và $p$, trong khi hai vật chuyển động cạnh nhau với tốc độ không đổi. Nếu quỹ đạo của $\pi(x)$ là tuần hoàn với chu kỳ $T$, thì $\varphi_H^T(x) = gx$ với một $g \in G$, và $g$ không nhất thiết là $e$.

::: check chk:redu-mwm
1. Đường tròn tác động lên $\mathbb{C}^3$ bởi $t \cdot z = e^{-2\pi it}z$. Các số chiều của $Z$ và của không gian rút gọn tại mức $c > 0$ là bao nhiêu?
2. Vì sao nhóm $G$ trong @thm:redu-mwm không thể có số chiều lớn hơn $\frac12\dim M$?
3. Cho $H$ là một hàm của $\mu = \pi\lvert z\rvert^2$ trên $\mathbb{C}^{n+1}$. Chuyển động rút gọn trên $\mathbb{C}P^n$ là gì?
:::
