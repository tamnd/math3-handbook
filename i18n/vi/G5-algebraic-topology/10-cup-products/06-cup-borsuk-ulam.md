---
title: "Định lý Borsuk-Ulam"
source: content/G5-algebraic-topology/10-cup-products/06-cup-borsuk-ulam.md
source_hash: "b4b057be"
translator: agent
reviewed_by: ""
---

Vào mỗi thời điểm, có hai điểm đối nhau trên trái đất có cùng nhiệt độ và cùng áp suất. Đây là trường hợp $n = 2$ của một định lý của Borsuk về các ánh xạ từ $S^n$ vào $\mathbb{R}^n$. Chứng minh của nó dùng sự kiện ở Mục 10.5 rằng $\alpha^n \ne 0$ trong $H^n(\mathbb{R}P^n; \mathbb{Z}/2)$.

Một ánh xạ $g \colon S^n \to S^m$ là lẻ nếu $g(-x) = -g(x)$ với mọi $x$, tức là nếu nó giao hoán với các ánh xạ xuyên tâm đối.

::: theorem thm:cup-borsuk-ulam (Định lý Borsuk-Ulam) {lean="none: Mathlib không có định lý Borsuk-Ulam"}
Cho $n \ge 1$.

1. Không có ánh xạ lẻ nào $S^n \to S^{n-1}$.
2. Với mỗi ánh xạ $f \colon S^n \to \mathbb{R}^n$ có một điểm $x$ với $f(x) = f(-x)$.
:::

Tên gọi **định lý Borsuk-Ulam** chỉ phần 2, phần này suy ra từ phần 1. Trong @fig:cup-borsuk-ulam, ánh xạ là cặp nhiệt độ và áp suất trên mặt cầu.

::: figure fig:cup-borsuk-ulam {fig=g5-cup-borsuk-ulam width=0.9}
Một ánh xạ $f \colon S^2 \to \mathbb{R}^2$ và một cặp điểm xuyên tâm đối $x$ và $-x$ với $f(x) = f(-x)$. Hai đường cong trên mặt cầu là các tập mà tại đó tọa độ thứ nhất và tọa độ thứ hai của $f(x) - f(-x)$ bằng không. Cả hai đều đối xứng qua $x \mapsto -x$, và chúng gặp nhau tại một cặp điểm như vậy.
:::

## Ánh xạ cảm sinh giữa các không gian xạ ảnh

Với $k \ge 1$, cho $\pi \colon S^k \to \mathbb{R}P^k$ là ánh xạ thương, một phép phủ bậc $2$. Cho $\alpha_k$ sinh ra $H^1(\mathbb{R}P^k; \mathbb{Z}/2) \cong \mathbb{Z}/2$. Theo @prop:coh-h1-hom, nó là một đồng cấu khác không $\pi_1(\mathbb{R}P^k) \to \mathbb{Z}/2$. Theo @prop:covr-injective và @prop:covr-sheets, các vòng có phép nâng lên $S^k$ là đóng lập thành một nhóm con chỉ số $2$. Hàm bằng $0$ trên nhóm con này và bằng $1$ ngoài nó là một đồng cấu khác không, và nó là đồng cấu duy nhất như vậy. Vậy
$$ \alpha_k (\ell) = \begin{cases} 0 & \text{if the lift of } \ell \text{ to } S^k \text{ is a closed loop,} \\ 1 & \text{if it runs from a point to its antipode.} \end{cases} $$ {#eq:cup-alpha-loop}

::: lemma lem:cup-odd-map (Ánh xạ lẻ bảo toàn lớp bậc một) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $g \colon S^n \to S^m$ là lẻ, với $n, m \ge 1$. Khi đó $g$ cảm sinh một ánh xạ $\bar{g} \colon \mathbb{R}P^n \to \mathbb{R}P^m$ với $\bar{g} \pi = \pi g$, và $\bar{g}^* \alpha_m = \alpha_n$.
:::

::: proof
Ánh xạ $\pi g$ nhận cùng một giá trị tại $x$ và $-x$, nên nó phân tích qua thương $\mathbb{R}P^n$. Cho $\omega$ là một đường trong $S^n$ từ $x$ tới $-x$. Ảnh $\pi \omega$ của nó là một vòng với $\alpha_n(\pi \omega) = 1$. Vòng $\bar{g} \pi \omega = \pi g \omega$ có phép nâng $g \omega$, chạy từ $g(x)$ tới $g(-x) = -g(x)$. Vậy $\bar{g}^* \alpha_m$ bằng $1$ trên $\pi \omega$, và theo @eq:cup-alpha-loop nó là $\alpha_n$.
:::

::: proof (Chứng minh @thm:cup-borsuk-ulam)
*Phần 1.* Với $n = 1$, một ánh xạ lẻ $S^1 \to S^0 = \{ \pm 1 \}$ nhận cả hai giá trị, nhưng $S^1$ liên thông. Cho $n \ge 2$, và cho $g \colon S^n \to S^{n-1}$ là lẻ. Theo @lem:cup-odd-map, $\bar{g}^* \alpha_{n-1} = \alpha_n$. Khi đó
$$ \alpha_n^{\, n} = \bar{g}^* (\alpha_{n-1}^{\, n}) = 0 , $$
vì $\alpha_{n-1}^{\, n}$ nằm trong $H^n(\mathbb{R}P^{n-1}; \mathbb{Z}/2) = 0$. Điều này mâu thuẫn với @thm:cup-projective.

*Phần 2.* Giả sử $f(x) \ne f(-x)$ với mọi $x$. Khi đó
$$ g(x) = \frac{f(x) - f(-x)}{| f(x) - f(-x) |} $$
là một ánh xạ $S^n \to S^{n-1}$, và $g(-x) = -g(x)$. Điều này mâu thuẫn với phần 1.
:::

Với $n = 1$, phần 2 suy ra từ định lý giá trị trung gian áp dụng cho $f(x) - f(-x)$, và với $n = 2$ nó là @thm:fgrp-borsuk-ulam-two. Theo phần 2, không có tập con nào của $\mathbb{R}^n$ đồng phôi với $S^n$.

## Định lý bánh mì kẹp thịt

Cho $A \subseteq \mathbb{R}^n$ là một tập bị chặn đo được Lebesgue. Một siêu phẳng afin $L$ chia đôi $A$ nếu hai nửa không gian đóng có biên $L$ cắt $A$ theo hai tập có cùng thể tích.

::: corollary cor:cup-ham-sandwich (Định lý bánh mì kẹp thịt) {lean="none: chứng minh cần định lý Borsuk-Ulam, mà Mathlib không có"}
Cho $A_1, \ldots, A_n$ là các tập bị chặn đo được trong $\mathbb{R}^n$. Khi đó có một siêu phẳng afin chia đôi mọi $A_i$.
:::

::: proof
Với $u = (u_0, u') \in S^n \subseteq \mathbb{R} \times \mathbb{R}^n$, cho $S_u = \{ x \in \mathbb{R}^n : u' \cdot x \le u_0 \}$, và cho
$$ f(u) = \big( \operatorname{vol}(A_1 \cap S_u), \ldots, \operatorname{vol}(A_n \cap S_u) \big) \in \mathbb{R}^n . $$
Ánh xạ $f$ liên tục (@exr:cup-ham-sandwich). Theo @thm:cup-borsuk-ulam có một $u$ với $f(u) = f(-u)$. Nếu $u' \ne 0$, thì $S_u$ và $S_{-u} = \{ u' \cdot x \ge u_0 \}$ là hai nửa không gian đóng của siêu phẳng $u' \cdot x = u_0$. Một siêu phẳng có thể tích $0$, nên mỗi $A_i$ cắt mỗi nửa không gian theo một nửa thể tích của nó. Nếu $u' = 0$, thì $u = (\pm 1, 0)$, và một trong hai tập $S_u$, $S_{-u}$ là $\mathbb{R}^n$ còn tập kia rỗng. Khi đó $f(u) = f(-u)$ buộc mỗi $\operatorname{vol}(A_i) = 0$, và mọi siêu phẳng đều chia đôi tất cả các $A_i$.
:::

Với $n = 3$, các tập là hai lát bánh mì và một lát thịt nguội, và một nhát dao chia đôi cả ba (@fig:cup-ham-sandwich). Với $n = 2$, hai miền của mặt phẳng được một đường thẳng chia đôi.

::: figure fig:cup-ham-sandwich {fig=g5-cup-ham-sandwich width=0.85}
Ba khối trong không gian và một mặt phẳng cắt mỗi khối thành hai phần có cùng thể tích. Mặt phẳng đến từ một điểm $u \in S^3$ với $f(u) = f(-u)$.
:::

::: check chk:cup-borsuk-ulam
1. Hãy tìm mọi điểm $x \in S^1$ với $f(x) = f(-x)$ cho $f(x, y) = x^2 + y$.
2. Hãy cho một ánh xạ lẻ $S^{n-1} \to S^n$. Vì sao nó không mâu thuẫn với @thm:cup-borsuk-ulam?
3. Có ánh xạ $f \colon S^2 \to \mathbb{R}^3$ nào với $f(x) \ne f(-x)$ với mọi $x$ không?
:::
