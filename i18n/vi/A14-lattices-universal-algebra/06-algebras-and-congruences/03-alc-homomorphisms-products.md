---
title: "Đồng cấu và tích"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/03-alc-homomorphisms-products.md
source_hash: "e4b8be45"
translator: agent
reviewed_by: ""
---

Trong mục này, $A$, $B$ và $C$ là các đại số của cùng một ngôn ngữ $\mathcal{L}$.

::: definition def:alc-homomorphism (Đồng cấu) {lean="none: Mathlib has FirstOrder.Language.Hom at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Một **đồng cấu đại số** $h \colon A \to B$ là một ánh xạ thỏa mãn
$$ h(F^A(a_1, \dots, a_n)) = F^B(h(a_1), \dots, h(a_n)) $$ {#eq:alc-hom}
với mỗi ký hiệu phép toán $n$-ngôi $F$ và mọi $a_1, \dots, a_n \in A$. Với một hằng, điều này nói rằng $h(c^A) = c^B$. Một đồng cấu đơn ánh là một *phép nhúng*, và một đồng cấu song ánh là một *đẳng cấu*.
:::

Ánh xạ ngược của một đồng cấu song ánh là một đồng cấu: áp dụng $h^{-1}$ vào @eq:alc-hom với $a_i = h^{-1}(b_i)$. Vậy một đẳng cấu đại số là một đẳng cấu cấu trúc (@def:fol-isomorphism). Hợp thành của các đồng cấu là một đồng cấu. Ảnh $h(A)$ là một tập con đóng khác rỗng của $B$, nên nó là một đại số con: $F(h(a_1), \dots, h(a_n)) = h(F(a_1, \dots, a_n))$.

::: definition def:alc-kernel (Hạt nhân) {lean="none: Mathlib has Con.ker for homomorphisms of monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
*Hạt nhân* của một đồng cấu $h \colon A \to B$ là quan hệ
$$ \ker h = \{ (a, a') \in A^2 : h(a) = h(a') \} . $$
:::

Với một đồng cấu nhóm, A3 gọi lớp của $1$ là hạt nhân. Trong chương này, $\ker h$ luôn là quan hệ.

::: definition def:alc-product (Tích trực tiếp) {lean="none: Mathlib puts the structures of groups, rings and modules on Pi types at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $(A_i)_{i \in I}$ là một họ các đại số của $\mathcal{L}$. **Tích trực tiếp của các đại số** trong họ này là tập $\prod_{i \in I} A_i$ gồm các họ $a = (a_i)_{i \in I}$ thỏa mãn $a_i \in A_i$ với mỗi $i$. Các phép toán tác động theo từng tọa độ:
$$ F(a^1, \dots, a^n)_i = F^{A_i}(a^1_i, \dots, a^n_i) . $$
*Phép chiếu* $\pi_i \colon \prod_{j \in I} A_j \to A_i$ biến $a$ thành $a_i$.
:::

Với một số hữu hạn đại số, ta viết $A_1 \times \cdots \times A_k$ và dùng các bộ. Với $I = \varnothing$, tích có một phần tử, là họ rỗng. Một đại số phải khác rỗng. Với $I$ vô hạn, tích khác rỗng theo [[axiom-of-choice|tiên đề chọn]], tiên đề này chọn một phần tử của mỗi $A_i$. Khi tích đã khác rỗng, mỗi $\pi_i$ là toàn ánh: lấy một $a$ bất kỳ trong tích và thay đổi tọa độ $i$ của nó.

::: proposition prop:alc-product-universal (Ánh xạ vào một tích) {lean="none: Mathlib has MonoidHom.pi for monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $f_i \colon C \to A_i$ là các đồng cấu với $i \in I$. Khi đó có đúng một đồng cấu $f \colon C \to \prod_{i \in I} A_i$ thỏa mãn $\pi_i \circ f = f_i$ với mọi $i$. Hạt nhân của nó là $\bigcap_{i \in I} \ker f_i$.
:::

::: proof
Điều kiện $\pi_i \circ f = f_i$ nói rằng $f(c)_i = f_i(c)$, nên $f$ là duy nhất. Ánh xạ $f$ này là một đồng cấu, vì ở tọa độ $i$, phương trình @eq:alc-hom cho $f$ chính là phương trình cho $f_i$. Cuối cùng, $f(c) = f(c')$ khi và chỉ khi $f_i(c) = f_i(c')$ với mọi $i$.
:::

Ở đây $C$ khác rỗng, nên tích chứa $f(C)$ và không cần tiên đề chọn. Với $I = \varnothing$, giao của họ rỗng các quan hệ là $C^2$.

::: check chk:alc-homomorphisms-products

1. Ánh xạ $x \mapsto 2x$ có phải là một đồng cấu từ vành $\mathbb{Z}$ vào chính nó không? Nó có phải là một đồng cấu của nhóm $(\mathbb{Z}, +, -, 0)$ không?
2. Cho $\mathbf{2}$ là dàn $0 < 1$. Hãy tìm hạt nhân của ánh xạ $\mathbf{2} \times \mathbf{2} \to \mathbf{2}$, $(x, y) \mapsto x \wedge y$. Ánh xạ này có phải là một đồng cấu dàn không?
:::
