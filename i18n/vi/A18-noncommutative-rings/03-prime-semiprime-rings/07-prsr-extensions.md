---
title: "Ma trận và đa thức"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/07-prsr-extensions.md
source_hash: "2a1a3a94"
translator: agent
reviewed_by: ""
---

Căn nguyên tố chuyển sang các vành ma trận và các vành đa thức theo từng phần tử. Tính chất là vành nguyên tố cũng vậy.

::: proposition prop:prsr-matrices (Vành ma trận) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành và $n \geq 1$. Các iđêan nguyên tố của $M_n(R)$ là các iđêan $M_n(P)$ với $P$ là các iđêan nguyên tố của $R$, và
$$ \operatorname{Nil}_*(M_n(R)) = M_n(\operatorname{Nil}_*(R)) . $$
Nói riêng, $M_n(R)$ là nửa nguyên tố khi và chỉ khi $R$ là nửa nguyên tố.
:::

::: proof
Theo A6, @prop:artw-matrix-ideals, mỗi iđêan của $M_n(R)$ là $M_n(I)$ với đúng một iđêan $I$ của $R$. Phép rút gọn từng phần tử modulo $I$ là một đồng cấu vành từ $M_n(R)$ lên $M_n(R/I)$ với hạt nhân $M_n(I)$, nên
$$ M_n(R) / M_n(I) \cong M_n(R/I) . $$
Theo @prop:prsr-elements, $M_n(I)$ là nguyên tố khi và chỉ khi $M_n(R/I)$ là một vành nguyên tố. Theo @prop:prsr-first-examples, phần 3, điều này xảy ra khi và chỉ khi $R/I$ là một vành nguyên tố, tức là khi và chỉ khi $I$ là nguyên tố.

Một ma trận thuộc mọi $M_n(P)$ khi và chỉ khi mỗi phần tử của nó thuộc mọi $P$. Vậy giao của các iđêan nguyên tố của $M_n(R)$ là $M_n(\operatorname{Nil}_*(R))$. Điều này cũng đúng với $R = 0$, khi cả hai vành đều không có iđêan nguyên tố nào. Khẳng định cuối suy ra từ @prop:prsr-semiprime, vì $M_n(I) = 0$ khi và chỉ khi $I = 0$.
:::

@fig:prsr-matrices vẽ trường hợp $R = \mathbb{Z}/12$ và $n = 2$.

::: figure fig:prsr-matrices {fig=a18-prsr-matrices width=0.9}
Các iđêan của $\mathbb{Z}/12$ và của $M_2(\mathbb{Z}/12)$, trong đó $(d)$ ký hiệu $d\mathbb{Z}/12$. Ánh xạ $I \mapsto M_2(I)$ giữ các quan hệ bao hàm, và nó biến hai iđêan nguyên tố $2\mathbb{Z}/12$ và $3\mathbb{Z}/12$ thành hai iđêan nguyên tố của $M_2(\mathbb{Z}/12)$. Các giao $6\mathbb{Z}/12$ và $M_2(6\mathbb{Z}/12)$ của chúng là hai căn nguyên tố, và một vòng tròn đánh dấu chúng.
:::

Chẳng hạn, $\operatorname{Nil}_*(\mathbb{Z}/4) = 2\mathbb{Z}/4$, nên $\operatorname{Nil}_*(M_2(\mathbb{Z}/4)) = M_2(2\mathbb{Z}/4)$. Iđêan này có bình phương bằng $0$, vì $(2a)(2b) = 4ab = 0$ trong $\mathbb{Z}/4$. Phần tử lũy linh $E_{12}$ không thuộc iđêan này.

Cho $R[t]$ là vành các đa thức $\sum_i a_i t^i$ với hệ số $a_i$ trong $R$, trong đó $t$ giao hoán với mọi phần tử của $R$. Với một iđêan $I$ của $R$, cho $I[t]$ là tập các đa thức có mọi hệ số thuộc $I$.

::: proposition prop:prsr-polynomials (Vành đa thức) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành.

1. Nếu $R$ là nguyên tố, thì $R[t]$ là nguyên tố.
2. $\operatorname{Nil}_*(R[t]) = \operatorname{Nil}_*(R)[t]$. Nói riêng, $R[t]$ là nửa nguyên tố khi và chỉ khi $R$ là nửa nguyên tố.
:::

::: proof
1. Vì $R \neq 0$, ta có $R[t] \neq 0$. Cho $f, g \in R[t]$ khác không, với các số hạng cao nhất $a t^d$ và $b t^e$. Chọn $r \in R$ với $a r b \neq 0$. Vì $t$ giao hoán với $r$, đa thức $f r g$ có hệ số $a r b$ tại $t^{d+e}$. Vậy $f \, R[t] \, g \neq 0$, và $R[t]$ là nguyên tố theo @prop:prsr-elements.

2. Đặt $N = \operatorname{Nil}_*(R)$. Trước hết, cho $P$ là một iđêan nguyên tố của $R$. Phép rút gọn từng hệ số modulo $P$ là một đồng cấu vành từ $R[t]$ lên $(R/P)[t]$ với hạt nhân $P[t]$. Vành $(R/P)[t]$ là nguyên tố theo phần 1, nên $P[t]$ là một iđêan nguyên tố của $R[t]$. Giao của các $P[t]$ là $N[t]$. Vậy $\operatorname{Nil}_*(R[t]) \subseteq N[t]$.

Bây giờ cho $Q$ là một iđêan nguyên tố của $R[t]$, và đặt $P = Q \cap R$. Khi đó $P$ là một iđêan của $R$, và $P \neq R$, vì $1 \notin Q$. Cho $a, b \in R$ với $a R b \subseteq P$. Với mọi $f = \sum f_i t^i$ trong $R[t]$, đa thức $a f b = \sum (a f_i b) t^i$ thuộc $Q$. Vậy $a R[t] b \subseteq Q$, và $a \in Q$ hoặc $b \in Q$, tức là $a \in P$ hoặc $b \in P$. Vậy $P$ là nguyên tố, và $N \subseteq P \subseteq Q$. Vì $Q$ là một iđêan của $R[t]$ chứa $N$, nó chứa mỗi $c \, t^i$ với $c \in N$, và do đó nó chứa $N[t]$. Vậy $N[t] \subseteq \operatorname{Nil}_*(R[t])$.

Khẳng định cuối suy ra từ @prop:prsr-semiprime, vì $N[t] = 0$ khi và chỉ khi $N = 0$.
:::

Với vành tam giác $T$ trên $\mathbb{Z}$, ta được $\operatorname{Nil}_*(T[t]) = N[t]$. Nhờ phần 1 và @prop:prsr-matrices, các vành $M_n(R[t])$ và $M_n(R)[t]$ là nguyên tố mỗi khi $R$ là nguyên tố.

::: check chk:prsr-extensions

1. Tìm $\operatorname{Nil}_*(M_2(\mathbb{Z}/8))$.
2. $M_2(\mathbb{Z}[t])$ có là một vành nguyên tố không?
3. Nêu một phần tử khác không bậc $1$ trong $\operatorname{Nil}_*((\mathbb{Z}/4)[t])$.
:::
