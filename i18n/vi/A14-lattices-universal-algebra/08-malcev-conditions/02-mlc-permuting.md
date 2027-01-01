---
title: "Các tương đẳng giao hoán với nhau"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/02-mlc-permuting.md
source_hash: "3bad3b05"
translator: agent
reviewed_by: ""
---

Ta giữ thứ tự của Chương 6 cho tích quan hệ. Với các quan hệ $\theta$ và $\varphi$ trên một tập $A$, một cặp $(a, c)$ nằm trong $\theta \circ \varphi$ khi $a \mathrel{\theta} b \mathrel{\varphi} c$ với ít nhất một $b \in A$: trước hết là $\theta$, sau đó là $\varphi$. `Relation.Comp` của Mathlib dùng cùng thứ tự này. Hợp $g \circ f$ của hai ánh xạ, như trong A3, đi theo chiều ngược lại: ở đó $f$ tác động trước. Tích quan hệ có tính kết hợp. Với các quan hệ tương đương, quan hệ ngược của $\theta \circ \varphi$ là $\varphi \circ \theta$, như Chương 6 đã ghi nhận trong @sec:alc-factor-congruences. @fig:mlc-product cho thấy một cặp trong $\theta \circ \varphi$.

::: figure fig:mlc-product {fig=a14-mlc-product width=0.6}
Một cặp $(a, c)$ trong $\theta \circ \varphi$: một bước $\theta$ từ $a$ đến $b$, rồi một bước $\varphi$ từ $b$ đến $c$. Khi $\theta$ và $\varphi$ giao hoán với nhau, một đường đi thứ hai nối $a$ với $c$ qua một điểm $d$ nào đó, với bước $\varphi$ đi trước.
:::

::: definition def:mlc-permutable (Có tương đẳng giao hoán) {lean="none: Mathlib has Relation.Comp at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Hai quan hệ $\theta$ và $\varphi$ trên một tập *giao hoán với nhau* khi $\theta \circ \varphi = \varphi \circ \theta$, như trong @sec:alc-factor-congruences. Một đại số $A$ *có tương đẳng giao hoán* khi hai thành viên bất kỳ của $\operatorname{Con} A$ giao hoán với nhau. Một đa tạp các đại số là một **đa tạp có tương đẳng giao hoán** khi mỗi thành viên của nó có tương đẳng giao hoán.
:::

Một đại số đơn có tương đẳng giao hoán, vì $\Delta_A \circ \theta = \theta = \theta \circ \Delta_A$ và $\nabla_A \circ \nabla_A = \nabla_A$. Vậy dàn $\mathbf{2}$ có tương đẳng giao hoán. Xích $\mathbf{3}$ thì không, theo @ex:mlc-chain-three. Vậy đa tạp các dàn không phải là một đa tạp có tương đẳng giao hoán: định nghĩa đòi hỏi mọi thành viên của đa tạp, không chỉ các đại số sinh ra nó.

::: proposition prop:mlc-join (Giao hoán và hội) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\theta$ và $\varphi$ là các quan hệ tương đương trên một tập $A$. Khi đó $\theta \circ \varphi = \varphi \circ \theta$ khi và chỉ khi $\theta \circ \varphi = \theta \vee \varphi$ trong $\operatorname{Eq}(A)$.
:::

::: proof
Giả sử $\theta$ và $\varphi$ giao hoán với nhau, và đặt $\tau = \theta \circ \varphi$. Cả hai quan hệ đều có tính phản xạ, nên $\tau$ chứa $\theta$ và $\varphi$, và $\tau$ có tính phản xạ. Quan hệ ngược của nó là $\varphi \circ \theta = \tau$, nên $\tau$ có tính đối xứng. Một quan hệ tương đương $\rho$ thỏa mãn $\rho \circ \rho = \rho$. Vậy
$$ \tau \circ \tau = \theta \circ (\varphi \circ \theta) \circ \varphi = \theta \circ \theta \circ \varphi \circ \varphi = \theta \circ \varphi = \tau , $$
và $\tau$ có tính bắc cầu. Vậy $\tau$ là một quan hệ tương đương chứa $\theta$ và $\varphi$, và $\theta \vee \varphi \subseteq \tau$. Một bước $\theta$ và một bước $\varphi$ nối hai phần tử của mỗi cặp trong $\tau$, nên $\tau \subseteq \theta \vee \varphi$.

Ngược lại, giả sử $\theta \circ \varphi = \theta \vee \varphi$. Khi đó $\theta \circ \varphi$ có tính đối xứng, nên nó bằng quan hệ ngược $\varphi \circ \theta$ của nó.
:::

Theo @thm:alc-con-algebraic (1), $\operatorname{Con} A$ là một dàn con của $\operatorname{Eq}(A)$, nên hội của các tương đẳng là hội trong $\operatorname{Eq}(A)$. Do đó $A$ có tương đẳng giao hoán khi và chỉ khi $\theta \vee \varphi = \theta \circ \varphi$ với mọi $\theta, \varphi \in \operatorname{Con} A$. Nói chung, một hội cần các đường đi trong @eq:alc-join với độ dài bất kỳ. Trong một đại số có tương đẳng giao hoán, hai bước là đủ.

::: theorem thm:mlc-permutable-modular (Các quan hệ giao hoán với nhau lập thành một dàn môđula) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $L$ là một dàn con của $\operatorname{Eq}(A)$ trong đó hai thành viên bất kỳ giao hoán với nhau. Khi đó $L$ là môđula.
:::

::: proof
Cho $\alpha, \beta, \gamma \in L$ với $\alpha \subseteq \gamma$. Theo @eq:mdi-modular-inequality và @def:mdi-modular, ta phải chứng minh $(\alpha \vee \beta) \cap \gamma \subseteq \alpha \vee (\beta \cap \gamma)$. Các phép giao và hội trong $L$ là các phép giao và hội của $\operatorname{Eq}(A)$, và phép giao ở đó là giao của các tập.

Cho $(a, c) \in (\alpha \vee \beta) \cap \gamma$. Theo @prop:mlc-join, $\alpha \vee \beta = \alpha \circ \beta$, nên $a \mathrel{\alpha} b \mathrel{\beta} c$ với ít nhất một $b$. Bây giờ $b \mathrel{\alpha} a$ cho $b \mathrel{\gamma} a$, vì $\alpha \subseteq \gamma$. Cùng với $a \mathrel{\gamma} c$, điều này cho $b \mathrel{\gamma} c$. Vậy $b \mathrel{(\beta \cap \gamma)} c$, và
$$ (a, c) \in \alpha \circ (\beta \cap \gamma) \subseteq \alpha \vee (\beta \cap \gamma) . $$
:::

::: corollary cor:mlc-cp-modular (Đại số có tương đẳng giao hoán thì môđula) {lean="none: Mathlib has IsModularLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Nếu $A$ có tương đẳng giao hoán, thì $\operatorname{Con} A$ là một dàn môđula.
:::

::: proof
$\operatorname{Con} A$ là một dàn con của $\operatorname{Eq}(A)$ theo @thm:alc-con-algebraic (1), và hai thành viên bất kỳ của nó giao hoán với nhau. Áp dụng @thm:mlc-permutable-modular.
:::

Chiều ngược lại sai. Xích $\mathbf{3}$ là một dàn phân phối, vì mỗi xích đều là một dàn phân phối (@exr:mdi-chain). Nó có hai phần tử bất khả quy đối với hội, là $1$ và $2$. Vậy theo @exr:alc-con-distributive, $\operatorname{Con} \mathbf{3}$ là một dàn Boole có bốn thành viên $\Delta$, $\theta$, $\varphi$ và $\nabla$ của @ex:mlc-chain-three. Dàn này là môđula, nhưng $\theta$ và $\varphi$ không giao hoán với nhau. @exr:mlc-partitions cho một ví dụ thứ hai hoàn toàn không có phép toán nào.

::: check chk:mlc-permuting

1. Cho $\theta \subseteq \varphi$ là các quan hệ tương đương. Hãy tính $\theta \circ \varphi$ và $\varphi \circ \theta$.
2. Trong @ex:mlc-chain-three, hãy tìm $\theta \vee \varphi$. Nó có bằng $\theta \circ \varphi$ không?
:::
