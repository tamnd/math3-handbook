---
title: "Bài tập"
source: content/A10-homological-algebra/05-ext-tor/exercises.md
source_hash: "1d297ef0"
translator: agent
reviewed_by: ""
---

::: exercise exr:exto-table {level=1}
Tính $\operatorname{Tor}_i^{\mathbb{Z}}$ và $\operatorname{Ext}_{\mathbb{Z}}^i$ cho các cặp $(\mathbb{Z}/12, \mathbb{Z}/18)$, $(\mathbb{Z}/12, \mathbb{Z})$ và $(\mathbb{Z}, \mathbb{Z}/12)$ và mọi $i$.
:::

::: exercise exr:exto-sums {level=1}
Cho $M = \bigoplus_a M_a$ là một tổng trực tiếp các môđun phải. Chỉ ra rằng $\operatorname{Tor}_i^R(M, N) \cong \bigoplus_a \operatorname{Tor}_i^R(M_a, N)$. $\operatorname{Tor}_i^R(M, N)$ là gì với một môđun tự do $M$?
:::

::: exercise exr:exto-koszul-two {level=1}
Viết phức Koszul trên $(x, y)$ trên $S = k[x, y]$ với mọi dấu, và kiểm tra $d^2 = 0$. Sau đó tính $H_i(x, y; S/(xy))$ với mọi $i$, với một chu trình cho mỗi lớp.
:::

::: exercise exr:exto-free-quotient {level=1}
Cho $B$ là một nhóm abel. Chỉ ra rằng mỗi mở rộng của $\mathbb{Z}$ bởi $B$ chẻ ra. Có bao nhiêu lớp mở rộng của $\mathbb{Z}/m$ bởi $B$ khi $B$ là $\mathbb{Z}$, $\mathbb{Q}$ hay $\mathbb{Z}/m$?
:::

::: exercise exr:exto-filtered {level=2}
Chỉ ra rằng $\operatorname{Tor}_i^R(M, -)$ giữ các đối giới hạn lọc. Suy ra rằng một đối giới hạn lọc của các môđun phẳng là phẳng. (Gợi ý: dùng @thm:exto-tor-balance và @prop:lexh-filtered.)
:::

::: exercise exr:exto-four {level=2}
1. Liệt kê các lớp mở rộng của $\mathbb{Z}/4$ bởi $\mathbb{Z}/2$, và các nhóm của chúng.
2. Làm điều tương tự với các mở rộng của $\mathbb{Z}/4$ bởi $\mathbb{Z}/4$. Những lớp nào có cấp $2$ trong $\operatorname{Ext}^1$, và tổng Baer của hai mở rộng với nhóm $\mathbb{Z}/16$ là gì?
:::

::: exercise exr:exto-truncated {level=2}
Cho $R = k[x]/(x^3)$. Tính $\operatorname{Ext}_R^n(k, k)$ với mọi $n$. Chỉ ra rằng đại số Ext của $k$ là $k[\xi, \eta]/(\xi^2)$ với $\xi$ ở bậc $1$ và $\eta$ ở bậc $2$. (Gợi ý: nâng cả hai lớp lên thành các cấu xạ của giải thức.)
:::

::: exercise exr:exto-order {level=2}
Cho $R = k[x, y, z]$. Chỉ ra rằng dãy $x,\ y(1 - x),\ z(1 - x)$ là chính quy trên $R$, và rằng $y(1 - x),\ z(1 - x),\ x$ thì không. Đồng điều Koszul của cả hai là gì?
:::

::: exercise exr:exto-product-ring {level=2}
Chỉ ra rằng $\operatorname{gl.dim}(R \times R') = \max(\operatorname{gl.dim} R, \operatorname{gl.dim} R')$ với các vành $R, R' \neq 0$.
:::

::: exercise exr:exto-two-quadrics {level=2}
Cho $S$, $q_1$ và $q_3$ như trong @ex:exto-cubic.

1. Tìm giải thức tự do phân bậc tối tiểu và chuỗi Hilbert của $S/(q_1, q_3)$.
2. So sánh $\dim (S/(q_1, q_3))_j$ với $\dim (S/I)_j$. Đường thẳng nào trong không gian xạ ảnh giải thích sự khác nhau?
:::

::: exercise exr:exto-yoneda-product {level=3}
Chứng minh @prop:exto-yoneda-product. (Gợi ý: với phần 2 cho $\varphi\colon P \to X$ và $\psi\colon Q \to Y$ là các cấu xạ nâng như trong @lem:exto-yoneda-class, và cho $t\colon P \to Q$ hạ bậc đi $p$ và nâng $\varphi_p$. Sau đó nối $\varphi$ và $\psi t$ thành một cấu xạ nâng cho $Y \circ X$.)
:::

::: exercise exr:exto-multiplicity {level=3}
Cho $R$ là một vành Noether giao hoán, $x \in R$, và $M$ là một $R$-môđun hữu hạn sinh sao cho $M/xM$ có độ dài hữu hạn. Chỉ ra rằng hạt nhân của $x$ trên $M$ có độ dài hữu hạn, và rằng với mọi $n$ đủ lớn
$$ \ell(M/x^{n+1}M) - \ell(M/x^nM) = \ell(H_0(x; M)) - \ell(H_1(x; M)) . $$
(Gợi ý: các hạt nhân của $x^n$ trên $M$ trở nên không đổi.)
:::

::: exercise exr:exto-flat-sequences {level=3}
1. Cho $0 \to N' \to N \to N'' \to 0$ là khớp với $N''$ phẳng. Chỉ ra rằng nó vẫn khớp sau $M \otimes_R -$ với mọi môđun phải $M$, và rằng $N'$ phẳng đúng khi $N$ phẳng.
2. Cho $C$ là một phức acyclic các môđun phẳng với $C^i = 0$ với $i$ đủ lớn. Chỉ ra rằng $M \otimes_R C$ là acyclic với mọi $M$.
3. Nêu một phức acyclic các môđun tự do trên $\mathbb{Z}/4$ mà với nó phần 2 không đúng khi không có cận.
:::

::: exercise exr:exto-p-inverted {level=3}
Cho $p$ là một số nguyên tố. Chỉ ra rằng $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}[1/p], \mathbb{Z}) \cong \mathbb{Z}_p/\mathbb{Z}$, trong đó $\mathbb{Z}_p$ là nhóm các số nguyên $p$-adic. (Gợi ý: tìm một giải thức tự do với các phần tử sinh $e_0, e_1, \dots$ ứng với $1, 1/p, 1/p^2, \dots$)
:::

::: exercise exr:exto-whitehead {level=4 source=shelah1974}
Whitehead hỏi liệu mỗi nhóm abel $A$ với $\operatorname{Ext}^1(A, \mathbb{Z}) = 0$ có tự do không. Chỉ ra rằng một nhóm như vậy không xoắn, và rằng các nhóm con hữu hạn sinh của nó là tự do. Sau đó tìm trong tài liệu điều gì đúng với $A$ đếm được, và Shelah đã chứng minh điều gì với $A$ không đếm được.
:::

::: exercise exr:exto-monomial {level=4 source=andre2018}
Cho $R$ là một vành địa phương Noether giao hoán có chiều $d$, và cho $x_1, \dots, x_d$ sinh ra một iđêan chứa một lũy thừa của iđêan tối đại. Giả thuyết đơn thức của Hochster nói rằng $(x_1 \cdots x_d)^t \notin (x_1^{t+1}, \dots, x_d^{t+1})$ với mọi $t \geq 0$. Chứng minh nó khi $x_1, \dots, x_d$ là một dãy chính quy. Bạn có thể dùng điều sau: khi đó các lũy thừa của các $x_i$ lập thành một dãy chính quy theo mọi thứ tự. Sau đó tìm hiểu một môđun Cohen-Macaulay lớn cho trường hợp tổng quát như thế nào, và André đã chứng minh điều gì.
:::

::: exercise exr:exto-cycles {level=2 compute=true}
Cho $I_n \subseteq \mathbb{F}_p[x_1, \dots, x_n]$ sinh bởi $x_1x_2, x_2x_3, \dots, x_nx_1$. Tính các số Betti phân bậc của $S/I_n$ với $3 \leq n \leq 8$ bằng @alg:exto-betti. Với những $n$ nào môđun cuối cùng của giải thức là $S(-n)$? So sánh $p = 2$ và $p = 3$.
:::

::: exercise exr:exto-lean {level=2 lean=true}
Theo @prop:exto-tor-z nhóm $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n)$ là hạt nhân của $m$ trên $\mathbb{Z}/n$. Phát biểu và chứng minh trong Lean rằng hạt nhân này có $\gcd(m, n)$ phần tử với $n \geq 1$.
:::

::: lean exr:exto-lean
:::
