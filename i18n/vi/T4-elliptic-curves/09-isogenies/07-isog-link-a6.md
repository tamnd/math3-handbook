---
title: "Liên kết: các tự đồng cấu tác động lên môđun Tate"
source: content/T4-elliptic-curves/09-isogenies/07-isog-link-a6.md
source_hash: "89ff3315"
translator: agent
reviewed_by: ""
---

Mục này cho $\operatorname{End}(E)$ tác động lên môđun Tate, như một vành các tự đồng cấu môđun theo nghĩa của A6.

## End(E) tác động lên môđun Tate {#sec:isog-endomorphism-modules link=A6}

A6, Chương 1, định nghĩa vành tự đồng cấu $\operatorname{End}_R(M)$ của một môđun (@def:lmod-endomorphism-ring) và chứng minh $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$ (@thm:lmod-end-free), bằng $M_n(R)$ khi $R$ giao hoán. Cho $\ell \neq p$ là một số nguyên tố. Một tự đồng cấu $\alpha$ giao hoán với $\ell$, nên $\alpha_\ell(P_k) = (\alpha P_k)$ là một ánh xạ $\mathbb{Z}_\ell$-tuyến tính của $T_\ell(E)$. Vì $T_\ell(E) \cong \mathbb{Z}_\ell^2$, ta được một đồng cấu vành
$$ \operatorname{End}(E) \to \operatorname{End}_{\mathbb{Z}_\ell}(T_\ell(E)) \cong M_2(\mathbb{Z}_\ell) , \qquad \alpha \mapsto \alpha_\ell . $$ {#eq:isog-tate-rep}
Nó là đơn ánh. Nếu $\alpha_\ell = 0$ thì $\alpha$ triệt tiêu mọi điểm có cấp là lũy thừa của $\ell$, vì mỗi điểm như vậy xuất hiện như một $P_k$ nào đó. Một đẳng giống khác không có hạt nhân hữu hạn, nên $\alpha = 0$.

Lấy các cơ sở tương thích và $\zeta_k = e_{\ell^k}(P_k, Q_k)$. Phần 5 của @thm:isog-weil-properties cho $\zeta_k^{\deg \alpha} = e_{\ell^k}(\alpha P_k, \alpha Q_k)$, và phép tính trong chứng minh của @prop:isog-galois-gl2 cho $\zeta_k^{\det \alpha_\ell}$. Vậy $\det \alpha_\ell \equiv \deg \alpha$ modulo $\ell^k$ với mọi $k$, và
$$ \det \alpha_\ell = \deg \alpha , \qquad \operatorname{tr} \alpha_\ell = \alpha + \hat{\alpha} . $$
Với vết, hãy áp dụng công thức thứ nhất cho $1 - \alpha$. Ở đây $\det(I - A) = 1 - \operatorname{tr} A + \det A$ với một ma trận $A$ cỡ 2 nhân 2, và $\deg(1 - \alpha) = 1 - (\alpha + \hat{\alpha}) + \deg \alpha$ theo chứng minh của @thm:isog-endomorphism-classification. Vậy đa thức đặc trưng của $\alpha_\ell$ là đa thức $T^2 - tT + \deg \alpha$ của định lý đó. Với tự đồng cấu Frobenius của một đường cong trên $\mathbb{F}_q$,
$$ \#E(\mathbb{F}_q) = \deg(1 - \varphi) = \det(I - \varphi_\ell) . $$

Với $[i]$ trên $y^2 = x^3 - x$, ma trận $A = [i]_2$ có $A^2 = -I$, vết 0 và định thức 1. Modulo 2, nó là tác động trên $E[2]$, tác động này hoán đổi $(1, 0)$ và $(-1, 0)$. Trong cơ sở $P_1 = (1, 0)$, $Q_1 = (-1, 0)$, ta được $A \equiv \bigl(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\bigr)$. Bình phương của nó là $I$, tức là $-I$ modulo 2, đúng như phải thế.

Tính đơn ánh của @eq:isog-tate-rep mở rộng được cho ánh xạ $\operatorname{End}(E) \otimes \mathbb{Z}_\ell \to M_2(\mathbb{Z}_\ell)$ [@silverman2009, Theorem III.7.4]. Vì $M_2(\mathbb{Z}_\ell)$ có hạng 4, điều này chặn hạng của $\operatorname{End}(E)$ bởi 4, bước đầu tiên hướng tới phần 2 của @thm:isog-endomorphism-classification.

::: check chk:isog-link-a6
1. Hãy tìm $\det$ và $\operatorname{tr}$ của $\varphi_\ell$ với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$.
2. Vì sao không tự đồng cấu nào có thể tác động lên $T_\ell(E)$ bằng ma trận $2I$, trừ khi nó là $[2]$?
:::
