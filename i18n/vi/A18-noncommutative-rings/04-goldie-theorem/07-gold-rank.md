---
title: "Hạng Goldie và các iđêan nguyên tố tối tiểu"
source: content/A18-noncommutative-rings/04-goldie-theorem/07-gold-rank.md
source_hash: "755b74d1"
translator: agent
reviewed_by: ""
---

Vành các thương $Q(R)$ là một tích của các vành ma trận trên các vành chia. Độ dài của nó là chiều đều của $R$, và các nhân tử của nó tương ứng với các iđêan nguyên tố tối tiểu của $R$.

## Hạng Goldie

::: proposition prop:gold-rank (Hạng Goldie) {lean="none: Mathlib has no uniform dimension"}
Cho $R \neq 0$ là một vành nửa nguyên tố Goldie trái, và cho $Q = Q(R)$.

1. $\operatorname{u.dim} R = \operatorname{u.dim} Q$, và số này là độ dài của $Q$ khi xem $Q$ là $Q$-môđun trái.
2. Nếu $R$ là nguyên tố, thì $Q \cong M_n(D)$ với một vành chia $D$, và $n = \operatorname{u.dim} R$.
:::

::: proof
1. Bước 3 của chứng minh @thm:gold-goldie biến một tổng trực tiếp của $k$ iđêan trái khác không $L_i$ của $R$ thành tổng trực tiếp của các $Q L_i$ trong $Q$. Ngược lại, cho $J_1 \oplus \cdots \oplus J_k$ là một tổng trực tiếp của các iđêan trái khác không của $Q$. Các $J_i \cap R$ khác không theo sự kiện 2 của chứng minh đó, và tổng của chúng là tổng trực tiếp. Vậy $R$ và $Q$ có các tổng trực tiếp với cùng những số số hạng. Theo các phần 2 và 3 của @thm:gold-uniform-dimension, chiều đều là số lớn nhất trong các số như vậy, nên $\operatorname{u.dim} R = \operatorname{u.dim} Q$. Viết $Q = L'_1 \oplus \cdots \oplus L'_n$ với các iđêan trái đơn, theo A6, @cor:ssm-ring-finite. Một môđun đơn là đều, nên $\operatorname{u.dim} Q = n$, và $n$ là độ dài của $Q$.
2. Theo @thm:gold-goldie[2], $Q$ là vành đơn, và nó là Artin trái vì nó có độ dài hữu hạn. Theo A6, @thm:artw-wedderburn, $Q \cong M_m(D)$ với một vành chia $D$. Vành $M_m(D)$ là tổng trực tiếp của $m$ cột của nó, và các cột là những môđun trái đơn, nên độ dài của nó là $m$. Theo phần 1, $m = \operatorname{u.dim} R$.
:::

Với một vành nửa nguyên tố Goldie trái $R$, ta gọi $\operatorname{u.dim} R$ là **hạng Goldie** của $R$. Hạng của $M_2(\mathbb{Z})$ là $2$, và $Q(M_2(\mathbb{Z})) = M_2(\mathbb{Q})$. Một miền Noether trái có hạng $1$, vì vành các thương của nó là một vành chia (@prop:oreq-noetherian-domain). Hạng của $\mathbb{Z}[C_2]$ là $2$, độ dài của $\mathbb{Q} \times \mathbb{Q}$.

## Các iđêan nguyên tố tối tiểu

::: proposition prop:gold-minimal-primes (Vành các thương và các iđêan nguyên tố tối tiểu) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R \neq 0$ là một vành nửa nguyên tố Goldie trái. Viết $Q(R) = Q_1 \times \cdots \times Q_r$ với các vành đơn $Q_i$, và gọi $\pi_i$ là phép chiếu lên $Q_i$. Đặt $P_i = \{ a \in R : \pi_i(a) = 0 \}$.

1. $P_1, \ldots, P_r$ đôi một khác nhau, chúng chính là các iđêan nguyên tố tối tiểu của $R$, và $P_1 \cap \cdots \cap P_r = 0$.
2. Mỗi $R/P_i$ là nguyên tố và Goldie trái, và $\pi_i$ cho $Q(R/P_i) \cong Q_i$. Vậy $Q(R) \cong Q(R/P_1) \times \cdots \times Q(R/P_r)$.

Đặc biệt, điều này đúng với mọi vành nửa nguyên tố Noether trái, theo @prop:gold-goldie-rings[3].
:::

Phân tích của $Q(R)$ tồn tại theo A6, @thm:artw-artin-wedderburn, vì $Q(R)$ là nửa đơn theo @thm:gold-goldie[1]. Các giả thiết về $R$ chỉ được dùng ở đây. Phần còn lại của chứng minh làm việc bên trong $Q(R)$, và $R \neq 0$ cho $r \geq 1$. @fig:gold-primes vẽ trường hợp $R = \mathbb{Z}[C_2]$.

::: proof
Đặt $e_i = \pi_i(1)$, xem như một phần tử của $Q(R)$. Các $e_i$ nằm trong tâm, $e_i e_j = 0$ với $i \neq j$, và $e_1 + \cdots + e_r = 1$. Đặt $R_i = \pi_i(R) \cong R/P_i$, và gọi $C_i$ là tập các phần tử chính quy của $R_i$.

2. Trước hết, mỗi $d \in C_i$ là một phần tử khả nghịch của $Q_i$. Cho $qd = 0$ với $q \in Q_i$. Viết $q = \pi_i(c)^{-1} \pi_i(b)$ với $c$ chính quy trong $R$. Khi đó $\pi_i(b) d = 0$ trong $R_i$, nên $\pi_i(b) = 0$ và $q = 0$. Vậy $x \mapsto xd$ là một ánh xạ đơn ánh của các $Q_i$-môđun trái từ $Q_i$ vào $Q_i$. Vành $Q_i$ là nửa đơn theo A6, @thm:artw-artin-wedderburn, nên nó có độ dài hữu hạn theo A6, @cor:ssm-ring-finite. Do đó ảnh $Q_i d$ là toàn bộ $Q_i$, theo A6, @thm:flen-length-additive. Vậy $yd = 1$ với một $y$ nào đó. Khi đó $(dy - 1) d = 0$, nên $dy = 1$.

Tiếp theo, mỗi phần tử của $Q_i$ có dạng $\pi_i(c^{-1} a) = \pi_i(c)^{-1} \pi_i(a)$ với $c$ chính quy trong $R$, và $\pi_i(c)$ là một phần tử khả nghịch, nên nó nằm trong $C_i$. Phép nhúng $R_i \to Q_i$ có hạt nhân $0$. Theo @def:oreq-left-fractions và @thm:oreq-localization, $Q_i$ là vành các thương trái của $R_i$ đối với $C_i$. Vành $Q_i$ vừa đơn vừa nửa đơn, và $R_i \neq 0$ vì $e_i \neq 0$. Theo cả hai phần của @thm:gold-goldie, $R_i$ là nguyên tố và Goldie trái, và $Q(R_i) = Q_i$.

1. Theo phần 2, mỗi $P_i$ là một iđêan nguyên tố. Một phần tử của $P_1 \cap \cdots \cap P_r$ có mọi thành phần bằng $0$, nên nó bằng $0$. Cho $P$ là một iđêan nguyên tố. Tích $P_1 P_2 \cdots P_r$ nằm trong $P_1 \cap \cdots \cap P_r = 0 \subseteq P$, nên $P$ chứa một $P_i$ nào đó, theo @prop:prsr-elements[3]. Bây giờ cho $i \neq j$. Iđêan trái $Q(R) e_i$ khác $0$, nên theo sự kiện 2 trong chứng minh của @thm:gold-goldie, nó chứa một $a \in R$ với $a \neq 0$. Khi đó $\pi_j(a) = 0$ và $\pi_i(a) \neq 0$. Vậy $a \in P_j$ và $a \notin P_i$, nên $P_j \not\subseteq P_i$.

Vậy mỗi iđêan nguyên tố chứa một $P_i$ nào đó, và không $P_j$ nào nằm trong một $P_i$ khác. Nếu một iđêan nguyên tố $P$ nằm trong $P_i$, thì $P_j \subseteq P \subseteq P_i$ với một $j$ nào đó, nên $j = i$ và $P = P_i$. Do đó mỗi $P_i$ là một iđêan nguyên tố tối tiểu. Một iđêan nguyên tố tối tiểu $P$ chứa một $P_i$ nào đó, nên $P = P_i$.
:::

::: example ex:gold-primes-c2 (Các iđêan nguyên tố tối tiểu của vành nhóm cấp 2)
Với $R = \mathbb{Z}[C_2]$ và $\pi$ như trong @ex:gold-group-ring, $P_1 = \mathbb{Z}(1 - g)$ và $P_2 = \mathbb{Z}(1 + g)$. Cả hai vành thương bằng $\mathbb{Z}$, có vành các thương là $\mathbb{Q}$, và ánh xạ $R \to R/P_1 \times R/P_2$ là $a + bg \mapsto (a + b, a - b)$. Ảnh của nó có chỉ số $2$ trong $\mathbb{Z} \times \mathbb{Z}$, nên $R$ không phải là tích của các vành thương nguyên tố của nó, nhưng $Q(R) = \mathbb{Q} \times \mathbb{Q}$ là tích của các vành các thương của chúng. Chương trình của chương này kiểm tra ánh xạ đó, ảnh của nó và các thương của nó trên các phần tử ngẫu nhiên.
:::

::: figure fig:gold-primes {fig=a18-gold-primes width=0.6}
Vành $\mathbb{Z}[C_2]$ bên trong $R/P_1 \times R/P_2 = \mathbb{Z} \times \mathbb{Z}$. Ảnh của nó là tập các điểm tô đặc, tức là các cặp cùng tính chẵn lẻ. Điểm $(2, 0)$ là ảnh của ước của không $1 + g$, và $(3, -1)$ là ảnh của phần tử chính quy $1 + 2g$.
:::

::: check chk:gold-rank

1. Tìm hạng Goldie của $M_3(\mathbb{Z})$ và của $\mathbb{Z} \times \mathbb{Z}$.
2. Tìm các iđêan nguyên tố tối tiểu của $\mathbb{Z} \times \mathbb{Z}$, và kiểm tra @prop:gold-minimal-primes cho vành này.
3. Trong chứng minh của phần 2, độ dài hữu hạn của $Q_i$ được dùng ở đâu?
:::
