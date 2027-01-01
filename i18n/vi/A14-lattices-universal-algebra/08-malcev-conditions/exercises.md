---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/exercises.md
source_hash: "2e833def"
translator: agent
reviewed_by: ""
---

::: exercise exr:mlc-ideals {level=1}
Cho $I$ và $J$ là các iđêan của một vành $R$, với các tương đẳng $\theta_I$ và $\theta_J$ của @prop:alc-rings-ideals. Hãy chứng minh rằng $\theta_I \circ \theta_J = \theta_{I + J} = \theta_J \circ \theta_I$. Từ đó hãy suy ra rằng $\theta_I \vee \theta_J = \theta_{I+J}$.
:::

::: exercise exr:mlc-unary {level=1}
Cho $n \geq 2$ và $A = (\mathbb{Z}/n, \lambda)$ với $\lambda(a) = a + 1$. Hãy chứng minh rằng các tương đẳng của $A$ là các tương đẳng của nhóm $\mathbb{Z}/n$, nên $A$ có tương đẳng giao hoán. Hãy chứng minh rằng mỗi phép toán hạng thức ba ngôi của $A$ là $\lambda^k(x)$, $\lambda^k(y)$ hoặc $\lambda^k(z)$ với ít nhất một $k \geq 0$. Từ đó hãy suy ra rằng $\mathsf{V}(A)$ không có tương đẳng giao hoán.
:::

::: exercise exr:mlc-n5 {level=1}
Hãy chứng minh rằng hai tương đẳng so sánh được của một đại số thì giao hoán với nhau. Hãy dùng @ex:alc-n5-congruences để chứng minh rằng mọi tương đẳng của $N_5$ đều giao hoán với nhau. Hãy tìm một dàn con của $N_5$ mà không phải mọi tương đẳng của nó đều giao hoán với nhau, và từ đó hãy suy ra rằng $\mathsf{V}(N_5)$ không có tương đẳng giao hoán.
:::

::: exercise exr:mlc-partitions {level=1}
Theo @chk:mdi-dedekind (2), các quan hệ tương đương trên $\{1, 2, 3\}$ lập thành một dàn đẳng cấu với $M_3$, và dàn này là môđula. Hãy chứng minh rằng $\{1, 2\}\{3\}$ và $\{1, 3\}\{2\}$ không giao hoán với nhau. Từ đó hãy suy ra rằng đa tạp các tập, tức là các đại số không có phép toán nào, không có tương đẳng giao hoán.
:::

::: exercise exr:mlc-semilattice {level=2 source=kearneskiss2013}
Cho $C = (\{0, 1, 2\}, \min)$. Hãy tìm hai tương đẳng của $C$ không giao hoán với nhau. Sau đó hãy chứng minh rằng đa tạp các nửa dàn (@exr:hsp-semilattice) không là $n$-giao hoán với bất kỳ $n \geq 2$ nào. Hãy dùng @thm:mlc-hagemann-mitschke, và hãy chứng minh rằng $p_i(1, 1, 0) = 1$ trong $(\{0, 1\}, \min)$ với mỗi $i$.
:::

::: exercise exr:mlc-finite-quasigroup {level=2 source=freesemckenzie1987}
Cho $(Q, \cdot, \backslash, /)$ là một tựa nhóm với $|Q| = N$. Hãy chứng minh rằng $a \backslash b = a \cdot (a \cdot ( \cdots (a \cdot b)))$, với $N! - 1$ bản sao của $a$, và hãy tìm một hạng thức tương tự cho $b / a$. Từ đó hãy suy ra rằng đại số $(Q, \cdot)$ có một phép toán hạng thức Mal'cev.
:::

::: exercise exr:mlc-compatible {level=2}
Cho $A$ là một đại số có một phép toán hạng thức Mal'cev, và cho $R$ là một tập con đóng của $A^2$ chứa $(a, a)$ với mỗi $a \in A$. Hãy chứng minh rằng $R$ là một tương đẳng của $A$.
:::

::: exercise exr:mlc-boolean-four {level=2}
Hãy chứng minh rằng chỉ có đúng bốn phép toán Mal'cev trên $\{0, 1\}$, và rằng chúng chỉ khác nhau tại $(0, 1, 0)$ và $(1, 0, 1)$. Hãy viết mỗi phép toán đó dưới dạng một hạng thức Boole. Phép toán nào trong số đó là hạng thức của @ex:mlc-boolean?
:::

::: exercise exr:mlc-latin-squares {level=2 compute=true}
Hãy viết một chương trình liệt kê $3^9$ bảng phép toán hai ngôi trên $\{0, 1, 2\}$ và giữ lại các hình vuông Latinh. Hãy kiểm tra rằng có $12$ hình vuông như thế. Với mỗi hình vuông, hãy liệt kê các phép toán hạng thức ba ngôi và tìm một phép toán Mal'cev trong số đó.
:::

::: exercise exr:mlc-n-plus-one {level=2}
Cho $A$ là một đại số $n$-giao hoán và $\theta, \varphi \in \operatorname{Con} A$. Hãy chứng minh rằng $\theta \circ_{n+1} \varphi = \theta \circ_n \varphi$. Từ đó hãy suy ra rằng $A$ là $(n+1)$-giao hoán và rằng $\theta \vee \varphi = \theta \circ_n \varphi$. Hãy tìm các hạng thức cho @eq:mlc-hm với $n + 1$ từ các hạng thức cho $n$.
:::

::: exercise exr:mlc-implication {level=2}
Hãy kiểm tra các đồng nhất thức của @ex:mlc-implication trên $\{0, 1\}$ bằng một bảng. Cho $a_1 = (1, 0)$, $a_2 = (0, 1)$ và $a_3 = (1, 1)$ trong $(\mathbf{2}_\to)^2$. Hãy chứng minh rằng $\{a_1, a_2, a_3\}$ là một tập con đóng, và hãy tìm hai tương đẳng của đại số con đó không giao hoán với nhau.
:::

::: exercise exr:mlc-reflexive {level=3}
Cho $\mathcal{V}$ là một đa tạp các đại số. Hãy chứng minh rằng $\mathcal{V}$ có tương đẳng giao hoán khi và chỉ khi, với mỗi $A \in \mathcal{V}$, mỗi tập con đóng của $A^2$ chứa mọi $(a, a)$ đều có tính đối xứng. Với một chiều, hãy làm việc trong $F^2$ với $F = F_{\mathcal{V}}(\{x, y\})$.
:::

::: exercise exr:mlc-goursat {level=3}
Cho $\mathcal{V}$ là một đa tạp các đại số có tương đẳng giao hoán, $A, B \in \mathcal{V}$, và $R$ là một tập con đóng của $A \times B$ sao cho các phép chiếu của nó lên $A$ và lên $B$ là toàn ánh. Hãy chứng minh:

1. Nếu $(a, b), (a, c), (a', c) \in R$, thì $(a', b) \in R$.
2. Đặt $a \mathrel{\alpha} a'$ khi $(a, b), (a', b) \in R$ với ít nhất một $b$, và định nghĩa $\beta$ trên $B$ theo cùng cách. Khi đó $\alpha \in \operatorname{Con} A$ và $\beta \in \operatorname{Con} B$.
3. Có một đẳng cấu $h \colon A/\alpha \to B/\beta$ với $R = \{ (a, b) : h(a/\alpha) = b/\beta \}$.

Đây là bổ đề Goursat cho các đa tạp có tương đẳng giao hoán.
:::

::: exercise exr:mlc-one-step {level=3}
Cho $A$ có một phép toán hạng thức Mal'cev, và cho $a, b \in A$. Hãy chứng minh rằng $\operatorname{Cg}(a, b)$ là tập các cặp $(f(a), f(b))$ với $f$ là một đa thức một ngôi của $A$ (@def:alc-polynomial). Vậy khi có một hạng thức Mal'cev, các dãy của @prop:alc-principal và @exr:alc-malcev-x chỉ cần một bước. Hãy chứng minh rằng điều này sai với $(\{0, 1, 2\}, \min)$, $a = 1$ và $b = 2$. Ở đây $f$ ký hiệu đa thức, vì $p$ ký hiệu hạng thức Mal'cev.
:::

::: exercise exr:mlc-lean {level=2 lean=true}
Trong Lean, hạng thức $xy^{-1}z$ của các nhóm là hàm `malcev` dưới đây. Hãy chứng minh hai đồng nhất thức của @eq:mlc-malcev-identities.

```lean
import Mathlib.Tactic.Group

/-- The Mal'cev term of groups. -/
def malcev {α : Type*} [Group α] (x y z : α) : α := x * y⁻¹ * z

example {α : Type*} [Group α] (x y : α) : malcev x x y = y := by
  sorry

example {α : Type*} [Group α] (x y : α) : malcev x y y = x := by
  sorry
```
:::

## Cùng trao đổi

- Lập luận về nhóm của @sec:mlc-opening chỉ dùng hạng thức $ab^{-1}c$. Những đại số nào khác của các cuốn trước có một hạng thức như vậy?
- @exr:mlc-unary cho một đại số có các tương đẳng giao hoán với nhau, nhưng đa tạp của nó không có tính chất đó. Vì sao @thm:mlc-malcev nói về các đa tạp mà không nói về từng đại số?
- *Dạy lại cho người khác.* Hãy vẽ hai đường đi của @fig:mlc-malcev-proof, và hãy giải thích cách mỗi bước trở thành một đồng nhất thức của một hạng thức Mal'cev.
- Dự án: Mở rộng gói này để tìm các hạng thức của @eq:mlc-hm với $n = 3$ trên một đại số hữu hạn. Hãy chạy nó trên $\mathbf{2}_\to$ và trên dàn $\mathbf{2}$.
