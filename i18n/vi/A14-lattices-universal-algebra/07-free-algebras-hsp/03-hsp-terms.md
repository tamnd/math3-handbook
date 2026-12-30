---
title: "Hạng thức và phép toán hạng thức"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/03-hsp-terms.md
source_hash: "9e0f03b0"
translator: agent
reviewed_by: ""
---

::: definition def:hsp-term-algebra (Đại số hạng thức) {lean="none: Mathlib has FirstOrder.Language.Term at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $X$ là một tập khác rỗng, rời với tập các ký hiệu của $\mathcal{L}$. Các *hạng thức trên* $X$ là các hạng thức của @def:fol-term có biến trong $X$. Mỗi $x \in X$ và mỗi ký hiệu hằng là một hạng thức. Ngoài ra, $F(t_1, \dots, t_n)$ là một hạng thức khi $F$ là một ký hiệu phép toán $n$-ngôi và $t_1, \dots, t_n$ là các hạng thức. **Đại số hạng thức** $T(X)$ có các phần tử là các hạng thức trên $X$, với
$$ F^{T(X)}(t_1, \dots, t_n) = F(t_1, \dots, t_n) . $$
:::

Ta cần $X \ne \varnothing$: khi $\mathcal{L}$ không có ký hiệu hằng, không có hạng thức nào trên $\varnothing$, mà một đại số thì khác rỗng. Chứng minh của @thm:fol-unique-readability không dùng gì về các biến, ngoài việc chúng không phải là ký hiệu của $\mathcal{L}$. Vậy mỗi hạng thức trên $X$ là một biến, một ký hiệu hằng hoặc $F(t_1, \dots, t_n)$, và chỉ có đúng một cách để viết nó như vậy. Tập $X$ sinh ra $T(X)$, vì mỗi tập con đóng chứa $X$ thì chứa mọi hạng thức, bằng quy nạp theo hạng thức. Mỗi hạng thức chứa hữu hạn biến, cũng bằng quy nạp.

Ta cố định tập vô hạn đếm được $X_\omega = \{x_1, x_2, \dots\}$ các biến, và viết $X_n = \{x_1, \dots, x_n\}$. Các chữ $x$, $y$ và $z$ chỉ các thành viên khác nhau của $X_\omega$.

::: lemma lem:hsp-term-universal (Ánh xạ từ đại số hạng thức) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $A$ là một đại số và $f \colon X \to A$ là một ánh xạ. Chỉ có đúng một đồng cấu $h \colon T(X) \to A$ trùng với $f$ trên $X$.
:::

::: proof
Định nghĩa $h$ bằng đệ quy theo hạng thức: $h(x) = f(x)$ với $x \in X$, $h(c) = c^A$ với mỗi ký hiệu hằng $c$, và
$$ h(F(t_1, \dots, t_n)) = F^A(h(t_1), \dots, h(t_n)) . $$
Tính đọc duy nhất làm cho đây là một định nghĩa, như trong @prop:fol-term-value. Mệnh đề cuối nói rằng $h$ là một đồng cấu. Nếu hai đồng cấu trùng nhau trên $X$, thì tập các điểm mà tại đó chúng trùng nhau là một tập con đóng chứa $X$. Vậy tập đó là $T(X)$.
:::

::: definition def:hsp-term-operation (Phép toán hạng thức) {lean="none: Mathlib has FirstOrder.Language.Term.realize at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $t \in T(X_n)$ và cho $A$ là một đại số. **Phép toán hạng thức** $t^A \colon A^n \to A$ biến $(a_1, \dots, a_n)$ thành $h(t)$, trong đó $h \colon T(X_n) \to A$ là đồng cấu có $h(x_i) = a_i$ với mọi $i$.
:::

Vậy $x_i^A$ là phép chiếu $(a_1, \dots, a_n) \mapsto a_i$, và $F(t_1, \dots, t_k)^A(a) = F^A(t_1^A(a), \dots, t_k^A(a))$. Với $n \leq m$, ta cũng đọc $t$ như một thành viên của $T(X_m)$, và khi đó $t^A$ bỏ qua $m - n$ đối số cuối của nó. Trong nhóm $(\mathbb{Z}, +, -, 0)$, hạng thức $x_1 + (-x_2 + x_3)$ cho phép toán $(a, b, c) \mapsto a - b + c$. @fig:hsp-term-tree tính một phép toán hạng thức của nhóm $\mathbb{Z}/5$ trên một cây.

::: figure fig:hsp-term-tree {fig=a14-hsp-term-tree width=0.6}
Hạng thức nhóm $x \cdot (y^{-1} \cdot z)$ dưới dạng một cây. Ta tính giá trị của nó trong nhóm $\mathbb{Z}/5$, viết theo lối cộng, tại $x = 1$, $y = 2$, $z = 4$, đi từ các lá lên, như trong @lem:hsp-term-universal.
:::

::: proposition prop:hsp-term-preserved (Phép toán hạng thức và các phép dựng) {lean="none: Mathlib has FirstOrder.Language.HomClass.realize_term at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $t \in T(X_n)$, cho $A$ là một đại số và $a_1, \dots, a_n \in A$.

1. Với mỗi đồng cấu $g \colon A \to B$, $g(t^A(a_1, \dots, a_n)) = t^B(g(a_1), \dots, g(a_n))$.
2. Với mỗi $\theta \in \operatorname{Con} A$ và mọi $b_1, \dots, b_n \in A$ có $a_i \mathrel{\theta} b_i$ với mọi $i$, ta có $t^A(a_1, \dots, a_n) \mathrel{\theta} t^A(b_1, \dots, b_n)$.
3. Trong một tích $\prod_{i \in I} A_i$, $t(a^1, \dots, a^n)_i = t^{A_i}(a^1_i, \dots, a^n_i)$ với mỗi $i \in I$.
4. Nếu $B$ là một đại số con của $A$ và $a_1, \dots, a_n \in B$, thì $t^B(a_1, \dots, a_n) = t^A(a_1, \dots, a_n)$.
5. Với mỗi $Y \subseteq A$ khác rỗng, $\operatorname{Sg}^A(Y)$ là tập các giá trị $h(t)$, trong đó $t \in T(X_\omega)$ và $h \colon T(X_\omega) \to A$ là một đồng cấu có $h(X_\omega) \subseteq Y$.
:::

::: proof
(1) Cho $h \colon T(X_n) \to A$ biến $x_i$ thành $a_i$. Khi đó $g \circ h$ là một đồng cấu biến $x_i$ thành $g(a_i)$, nên $g(h(t)) = t^B(g(a_1), \dots, g(a_n))$ theo @lem:hsp-term-universal.

(2) Áp dụng (1) cho ánh xạ tự nhiên $\nu_\theta \colon A \to A/\theta$. Cả hai vế có cùng ảnh $t^{A/\theta}(a_1/\theta, \dots, a_n/\theta)$.

(3) Áp dụng (1) cho phép chiếu $\pi_i$. (4) Áp dụng (1) cho ánh xạ bao hàm từ $B$ vào $A$.

(5) Cho $U$ là tập các giá trị này. Mỗi $y \in Y$ thuộc $U$: lấy $t = x_1$ và $h$ có $h(x_i) = y$ với mọi $i$. Với một đồng cấu $h$ có $h(X_\omega) \subseteq Y$, tập $h^{-1}(\operatorname{Sg}^A(Y))$ là một tập con đóng của $T(X_\omega)$ chứa $X_\omega$. Vậy nó là toàn bộ $T(X_\omega)$, và $U \subseteq \operatorname{Sg}^A(Y)$. Còn phải chứng tỏ $U$ là một tập con đóng. Cho $F$ là $k$-ngôi và $h_j(t_j) \in U$ với $j = 1, \dots, k$. Cho $\sigma_j$ là tự đồng cấu của $T(X_\omega)$ có $\sigma_j(x_i) = x_{k(i - 1) + j}$. Cho $h$ là đồng cấu có $h(x_{k(i - 1) + j}) = h_j(x_i)$. Khi đó $h \circ \sigma_j$ và $h_j$ trùng nhau trên $X_\omega$, nên chúng bằng nhau. Do đó
$$ h(F(\sigma_1(t_1), \dots, \sigma_k(t_k))) = F^A(h_1(t_1), \dots, h_k(t_k)) , $$
và giá trị này thuộc $U$. Với $k = 0$, giá trị $c^A$ là $h(c)$ với mọi $h$ vào $Y$.
:::

Theo (5), mỗi phần tử của một đại số con sinh bởi $Y$ là giá trị của một hạng thức tại hữu hạn phần tử của $Y$.

::: check chk:hsp-terms

1. Những phép toán hai ngôi nào trên $\mathbb{Z}$ là phép toán hạng thức của nhóm $(\mathbb{Z}, +, -, 0)$? $(a, b) \mapsto a$ có phải là một trong số đó không?
2. Tìm $\operatorname{Sg}(\{2, 3\})$ trong đại số $(\mathbb{N}, +)$.
:::
