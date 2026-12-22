---
title: "Định lý Preissmann"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/07-chad-preissmann.md
source_hash: "a71cadc5"
translator: agent
reviewed_by: ""
---

Mặt xuyến có nhóm cơ bản $\mathbb{Z}^2$, và nó có một mêtric phẳng. Một đa tạp compact có nhóm cơ bản $\mathbb{Z}^2$, hoặc một nhóm lớn hơn chứa nó, có thể có một mêtric với $K < 0$ không?

::: theorem thm:chad-preissmann (Preissmann)
Cho $M$ là một đa tạp liên thông compact với $K < 0$. Khi đó mỗi nhóm con abel của $\pi_1(M)$ có nhiều hơn một phần tử đều là nhóm cyclic vô hạn.
:::

Đây là **định lý Preissmann**. *Ý tưởng:* một phần tử $\beta$ giao hoán với $\alpha$ thì biến trục của $\alpha$ thành chính nó. Chỉ có một trục như vậy, nên cả nhóm tác động lên một đường.

::: proof
Cho $H$ là phủ phổ dụng, và cho $\Gamma \cong \pi_1(M)$ là nhóm các phép biến đổi phủ. Cho $A \subseteq \Gamma$ là một nhóm con abel, và cho $\alpha \in A$ với $\alpha \ne \mathrm{id}$. Theo phần 3 của @prop:chad-axis, $\alpha$ có một trục $c$, với $\alpha(c(t)) = c(t + \ell)$ và $\ell > 0$. Theo @cor:chad-one-axis, đây là trục duy nhất.

*Nhóm biến trục thành chính nó.* Cho $\beta \in A$. Khi đó $\alpha(\beta(c(t))) = \beta(\alpha(c(t))) = \beta(c(t + \ell))$. Vậy $\beta \circ c$ cũng là một trục của $\alpha$, và $\beta(c(\mathbb{R})) = c(\mathbb{R})$. Do đó $\beta(c(t)) = c(\pm t + b)$ với một số $b$. Với dấu $-$, điểm $c(\frac{b}{2})$ được cố định, và khi đó $\beta = \mathrm{id}$, nhưng ánh xạ này có dấu $+$. Vậy $\beta(c(t)) = c(t + b(\beta))$.

*Nhóm là cyclic.* Ánh xạ $b \colon A \to \mathbb{R}$ là một đồng cấu. Nó đơn ánh, vì $b(\beta) = 0$ cho các điểm bất động. Điểm $c(0)$ có một hình cầu có bán kính $\varepsilon > 0$ nào đó rời với các ảnh của nó dưới mọi $\beta \ne \mathrm{id}$. Vậy $|b(\beta)| \ge \varepsilon$ với các $\beta$ này. Một nhóm con của $\mathbb{R}$ có tính chất này và khác $0$ thì được sinh bởi phần tử dương nhỏ nhất của nó. Vậy $A \cong \mathbb{Z}$.
:::

Trong @fig:chad-preissmann có hai phần tử không giao hoán với nhau.

::: figure fig:chad-preissmann {fig=g8-chad-preissmann width=0.62}
Hai phép biến đổi phủ $a$ và $b$ của $\mathbb{H}^2$ cho mặt có giống $2$. Trục của $a$ là $c$, và trục của $bab^{-1}$ là $b(c)$. Ánh xạ $b$ biến điểm $y$ của $c$ thành điểm $by$ của $b(c)$. Nếu $a$ và $b$ giao hoán với nhau, thì cả hai đường đều là trục của $a$. Các đường $c$ và $b(c)$ khác nhau, nên $ab \ne ba$.
:::

::: corollary cor:chad-products (Các xuyến và các tích)
Các đa tạp sau đây không có mêtric nào với $K < 0$:

1. xuyến $T^n$ với $n \ge 2$;
2. mỗi tích $A \times B$ của hai đa tạp liên thông compact có số chiều ít nhất là $1$.
:::

::: proof
Với phần 1, $\pi_1(T^n) \cong \mathbb{Z}^n$ (@cor:fgrp-torus, @prop:fgrp-product) là một nhóm abel và không cyclic.

Với phần 2, giả sử $A \times B$ có một mêtric với $K < 0$. Phủ phổ dụng $\tilde{A} \times \tilde{B}$ của nó vi phôi với $\mathbb{R}^m$, nên nó co rút được. Ta chứng minh rằng $\pi_1(A)$ không tầm thường. Nếu không, $\tilde{A} = A$ là một đa tạp compact có số chiều $k \ge 1$. Với $q \in \tilde{B}$, ánh xạ hợp $A \to A \times \tilde{B} \to A$ của $x \mapsto (x, q)$ và phép chiếu là ánh xạ đồng nhất. Vậy ánh xạ đồng nhất của $H_k(A; \mathbb{Z}/2)$ phân tích được qua $H_k(\mathbb{R}^m; \mathbb{Z}/2) = 0$. Nhưng $H_k(A; \mathbb{Z}/2) \cong \mathbb{Z}/2$ theo @thm:pdual-top-homology, và đây là một mâu thuẫn. Theo cùng cách đó, $\pi_1(B)$ không tầm thường.

Bây giờ cho $\alpha \in \pi_1(A)$ và $\beta \in \pi_1(B)$ khác $1$. Trong $\pi_1(A \times B) = \pi_1(A) \times \pi_1(B)$ (@prop:fgrp-product), chúng giao hoán với nhau. Chúng có cấp vô hạn theo @cor:chad-torsion-free, nên chúng sinh ra một nhóm $\mathbb{Z}^2$. Nhóm này là abel và không cyclic, trái với @thm:chad-preissmann.
:::

::: example ex:chad-genus-two-product (Không dương không có nghĩa là âm)
Cho $\Sigma$ là một mặt đóng định hướng có giống $2$ với một mêtric có $K = -1$. Mêtric tích trên $\Sigma \times \Sigma$ có $K \le 0$ (@exr:chad-product). Nhóm cơ bản chứa $\mathbb{Z}^2$, nên không mêtric nào trên đa tạp này có $K < 0$. Điều này cũng đúng với chai Klein, vốn có một mêtric phẳng: trong @ex:chad-flat-manifolds, các phần tử $\alpha^2$ và $\beta$ sinh ra $\mathbb{Z}^2$.
:::

::: pitfall pit:chad-compact (Đa tạp phải là compact)
Mêtric $dr^2 + e^{2r}(dx^2 + dy^2)$ trên $\mathbb{R} \times T^2$ là đầy đủ và có $K = -1$. Nhóm cơ bản của nó là $\mathbb{Z}^2$. Phủ phổ dụng là $\mathbb{H}^3$, và các phép biến đổi phủ là các phép tịnh tiến $(x, y) \mapsto (x + k, y + l)$ của nửa không gian. Chúng không có trục, cũng như $z \mapsto z + 1$ trong @ex:chad-plane-isometries.
:::

::: check chk:chad-preissmann
1. Vì sao $\pi_1$ của một $M$ compact có số chiều $n \ge 2$ với $K < 0$ không phải là nhóm abel? Dùng @exr:chad-centre-trivial.
2. Những bước nào của chứng minh không còn đúng với xuyến phẳng?
3. Đa tạp $S^1 \times S^2$ có một mêtric với $K < 0$ không? Cho hai lý do.
:::
