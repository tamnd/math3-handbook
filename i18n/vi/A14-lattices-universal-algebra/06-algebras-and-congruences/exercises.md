---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/exercises.md
source_hash: "01aabde1"
translator: agent
reviewed_by: ""
---

::: exercise exr:alc-kernel {level=1}
Cho $h \colon A \to B$ là một đồng cấu và $\psi \in \operatorname{Con} B$. Hãy chứng minh rằng $\{ (a, a') : (h(a), h(a')) \in \psi \}$ là một tương đẳng của $A$, và suy ra lại rằng $\ker h$ là một tương đẳng. Sau đó cho $A = \{1, 2, 3, 4\}$ và $B = \{x, y, z\}$ là các đại số của ngôn ngữ rỗng, và $h(1) = x$, $h(2) = h(3) = y$, $h(4) = z$. Cho $\theta$ có các lớp $\{1, 2\}$ và $\{3, 4\}$. Hãy chứng minh rằng $\{ (h(a), h(a')) : (a, a') \in \theta \}$ không có tính bắc cầu.
:::

::: exercise exr:alc-group-class {level=1}
Cho $G$ là một nhóm, xem như đại số $(G, \cdot, {}^{-1}, 1)$. Hãy chứng minh rằng $1/\theta$ là một nhóm con chuẩn tắc với mỗi $\theta \in \operatorname{Con} G$. Hãy chứng minh rằng với mỗi nhóm con chuẩn tắc $N$, quan hệ $a^{-1} b \in N$ là một tương đẳng có lớp tại $1$ là $N$. Suy ra rằng $\theta \mapsto 1/\theta$ là một đẳng cấu dàn từ $\operatorname{Con} G$ lên dàn các nhóm con chuẩn tắc.
:::

::: exercise exr:alc-two-simple {level=1}
Cho $n \ge 2$, và cho $s(x) = x + 1$ trên $\mathbb{Z}/n$. Hãy chứng minh rằng các tương đẳng của đại số một ngôi $(\mathbb{Z}/n, s)$ là các quan hệ $a - b \in H$ với các nhóm con $H$ của $\mathbb{Z}/n$. Suy ra rằng $(\mathbb{Z}/n, s)$ là đơn khi và chỉ khi $n$ là số nguyên tố. Hãy chứng minh rằng nhóm $\mathbb{Z}/p$ là đơn với mỗi số nguyên tố $p$.
:::

::: exercise exr:alc-z6 {level=1}
Trong nhóm $\mathbb{Z}/6$, cho $\theta$ và $\varphi$ có các lớp lần lượt là các lớp kề của $\{0, 2, 4\}$ và của $\{0, 3\}$. Hãy chứng minh rằng $\theta, \varphi$ là một cặp tương đẳng nhân tử, và suy ra $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ từ @prop:alc-factor.
:::

::: exercise exr:alc-m3 {level=2}
Hãy chứng minh rằng $\operatorname{Con} M_3 = \{\Delta, \nabla\}$. Sau đó liệt kê các ảnh đồng cấu của $M_3$ và của $N_5$, sai khác một đẳng cấu.
:::

::: exercise exr:alc-2x2 {level=2}
Hãy chứng minh rằng dàn $\mathbf{2} \times \mathbf{2}$ có đúng bốn tương đẳng và $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) \cong \mathbf{2} \times \mathbf{2}$. Hãy chứng minh rằng hai nguyên tử của nó lập thành một cặp tương đẳng nhân tử.
:::

::: exercise exr:alc-second-n5 {level=2}
Trong $N_5$, cho $B = \{0, c, 1\}$, và cho $\beta$ là tương đẳng có các lớp $\{0, a, b\}$ và $\{c, 1\}$. Hãy tìm $B^\beta$, $\beta \cap B^2$ và $\beta \cap (B^\beta)^2$. Hãy kiểm tra @eq:alc-second với chúng, và cho đẳng cấu đó.
:::

::: exercise exr:alc-finite-si-abelian {level=2}
Cho $G$ là một nhóm abel hữu hạn, xem như đại số $(G, +, -, 0)$. Hãy chứng minh rằng $G$ là bất khả quy trực tiếp con khi và chỉ khi $G \cong \mathbb{Z}/p^n$ với một số nguyên tố $p$ và một $n \ge 1$ nào đó. Hãy dùng @thm:fab-structure.
:::

::: exercise exr:alc-prufer {level=2}
Cho $p$ là một số nguyên tố, và cho $C_n$ là nhóm các số phức $z$ thỏa mãn $z^{p^n} = 1$. Hãy chứng minh rằng các nhóm con của $\mathbb{Z}(p^\infty) = \bigcup_n C_n$ khác $\mathbb{Z}(p^\infty)$ là các $C_n$. Suy ra rằng $\mathbb{Z}(p^\infty)$ là bất khả quy trực tiếp con và không đơn, và tìm tương đẳng tối tiểu của nó.
:::

::: exercise exr:alc-finite-sd {level=2}
Cho $A$ là một đại số hữu hạn. Hãy chứng minh rằng $A$ đẳng cấu với một tích trực tiếp con của hữu hạn đại số thương bất khả quy trực tiếp con của $A$. Không dùng bổ đề Zorn hay tiên đề chọn.
:::

::: exercise exr:alc-compute {level=2 compute=true}
Hãy dùng gói `examples/A14/algebra` để tính số tương đẳng của mỗi dàn có nhiều nhất $6$ phần tử. Những dàn nào trong số đó là đơn?
:::

::: exercise exr:alc-compact {level=2}
Cho $A$ là một tập, xem như một đại số của ngôn ngữ rỗng, sao cho $\operatorname{Con} A = \operatorname{Eq}(A)$. Hãy chứng minh rằng $\theta$ là compact trong $\operatorname{Eq}(A)$ khi và chỉ khi chỉ có hữu hạn phần tử của $A$ nằm trong các lớp của $\theta$ có nhiều hơn một phần tử. Suy ra rằng $\nabla_{\mathbb{N}}$ không compact, và viết nó thành hợp của một xích các phần tử compact.
:::

::: exercise exr:alc-con-distributive {level=3}
Cho $L$ là một dàn phân phối hữu hạn, và cho $J$ là tập các phần tử bất khả quy đối với hội của nó. Với $Q \subseteq J$, đặt $x \mathrel{\theta_Q} y$ khi $\{ j \in Q : j \le x \} = \{ j \in Q : j \le y \}$. Hãy chứng minh rằng mỗi $\theta_Q$ là một tương đẳng, và $Q \mapsto \theta_Q$ là một đẳng cấu từ $\mathcal{P}(J)$, sắp thứ tự theo $\supseteq$, lên $\operatorname{Con} L$. Suy ra rằng $\operatorname{Con} L$ là một dàn Boole có $2^{|J|}$ phần tử.
:::

::: exercise exr:alc-malcev-x {level=3}
Cho $A$ là một đại số và $X \subseteq A^2$. Hãy chứng minh rằng $(c, d) \in \operatorname{Cg}^A(X)$ khi và chỉ khi có các phần tử $c = z_0, \dots, z_m = d$, các cặp $(a_i, b_i) \in X$ và các đa thức một ngôi $p_i$ thỏa mãn $\{z_{i-1}, z_i\} = \{p_i(a_i), p_i(b_i)\}$ với $1 \le i \le m$.
:::

::: exercise exr:alc-si-distributive {level=3}
Cho $L$ là một dàn phân phối và $a \in L$.

1. Hãy chứng minh rằng các hạt nhân của $x \mapsto x \wedge a$ và $x \mapsto x \vee a$ là các tương đẳng có giao là $\Delta_L$.
2. Suy ra rằng mỗi dàn phân phối bất khả quy trực tiếp con đều đẳng cấu với $\mathbf{2}$.
3. Từ @thm:alc-birkhoff-subdirect, suy ra rằng mỗi dàn phân phối đẳng cấu với một dàn con của một tập lũy thừa.
:::

::: exercise exr:alc-malcev-term {level=3}
Cho $A$ là một đại số có một hạng thức $p(x, y, z)$ thỏa mãn $p(x, x, y) = y$ và $p(x, y, y) = x$ với mọi $x, y \in A$.

1. Hãy chứng minh rằng $\theta \circ \varphi = \varphi \circ \theta = \theta \vee \varphi$ với mọi $\theta, \varphi \in \operatorname{Con} A$.
2. Hãy kiểm tra rằng $x y^{-1} z$ là một hạng thức như thế với các nhóm, và $x - y + z$ là một hạng thức như thế với các vành.
3. Các tương đẳng của dàn $\mathbf{2}$ giao hoán, vì dàn này là đơn. Hãy chứng minh rằng không có hạng thức dàn $p$ nào thỏa mãn cả hai luật trong $\mathbf{2}$.
:::

::: exercise exr:alc-lean {level=2 lean=true}
Trong Lean, hãy chứng minh rằng `Con M` là một dàn đầy đủ với một vị nhóm `M`, nhờ instance của Mathlib. Sau đó hãy chứng minh rằng hạt nhân của một đồng cấu vị nhóm là một tương đẳng. Hãy dùng `Con.ker`, rồi xây dựng tương đẳng đó bằng tay.

```lean
import Mathlib.GroupTheory.Congruence.Hom

example (M : Type*) [Monoid M] : CompleteLattice (Con M) := by
  sorry

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y := by
  sorry
```
:::

## Cùng trao đổi

- Với các nhóm và các vành, một lớp xác định một tương đẳng, còn với các dàn thì không. Luật nào của nhóm tạo ra sự khác biệt đó?
- Chứng minh của @thm:alc-birkhoff-subdirect dùng bổ đề Zorn. Bạn có thể tìm một đại số vô hạn mà ở đó bạn gọi tên được các tương đẳng $\theta_{a, b}$ mà không cần bổ đề đó không?
- *Dạy lại cho người khác.* Hãy tính $\operatorname{Con} N_5$ trên bảng, bằng các xích Mal'cev. Sau đó giải thích vì sao $N_5$ là bất khả quy trực tiếp con.
- Dự án: Mở rộng gói này để liệt kê các đại số thương bất khả quy trực tiếp con của một đại số hữu hạn. Hãy chạy nó trên các dàn có nhiều nhất $6$ phần tử.
