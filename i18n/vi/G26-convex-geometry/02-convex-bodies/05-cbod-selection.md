---
title: "Định lý chọn Blaschke"
source: content/G26-convex-geometry/02-convex-bodies/05-cbod-selection.md
source_hash: "390c920b"
translator: agent
reviewed_by: ""
---

## Dãy bị chặn các vật thể

Một dãy bị chặn các điểm trong $\mathbb{R}^n$ có một dãy con hội tụ. Điều tương tự đúng với các vật thể lồi.

::: theorem thm:cbod-blaschke (Định lý chọn) {lean="none: Mathlib không có định lý chọn"}
Cho $K_1, K_2, \dots$ là các vật thể lồi nằm trong một hình cầu $RB$. Khi đó có một dãy con hội tụ theo $d_H$ tới một vật thể lồi $K \subseteq RB$.
:::

Đây là **định lý chọn Blaschke**.

::: proof
Đặt $h_j = h_{K_j}$. Theo @eq:cbod-support-lipschitz, mỗi $h_j$ là Lipschitz với hằng số $R$, và $|h_j(u)| \le R$ với $u$ đơn vị. Theo @prop:asc-lipschitz-family, các thu hẹp của các $h_j$ trên mặt cầu compact lập thành một họ bị chặn và đồng liên tục đều. Theo @thm:asc-arzela-ascoli và @thm:cpt-sequential-equivalence, một dãy con, vẫn ký hiệu là $h_j$, hội tụ đều trên $S^{n-1}$ tới một hàm liên tục $g$.

Đặt $h(x) = |x| \, g(x/|x|)$ với $x \ne 0$ và $h(0) = 0$. Khi đó $h_j(x) = |x| \, h_j(x/|x|) \to h(x)$ với mỗi $x$. Hai điều kiện của @def:cbod-sublinear là các đẳng thức và bất đẳng thức giữa hữu hạn giá trị, nên chúng còn đúng khi qua giới hạn từng điểm, và $h$ là hàm dưới tuyến tính. Theo @thm:cbod-support, $h = h_K$ với một vật thể lồi $K$. Bây giờ @prop:cbod-metric cho $d_H(K_j, K) = \max_{S^{n-1}} |h_j - g| \to 0$. Cuối cùng $h_K \le R|x|$, nên $K \subseteq RB$ theo @prop:cbod-support-rules.
:::

Vậy một tập đóng và bị chặn các vật thể lồi là tập compact, như trong định lý Heine-Borel. Một hàm liên tục trên một tập như vậy đạt giá trị lớn nhất và giá trị nhỏ nhất. Thể tích là một hàm như vậy.

## Thể tích là hàm liên tục

::: proposition prop:cbod-volume (Thể tích là hàm liên tục) {lean="none: Mathlib không có phát biểu này"}
Nếu $K_j \to K$ trong $\mathcal{K}^n$, thì $\operatorname{vol}(K_j) \to \operatorname{vol}(K)$.
:::

::: proof
Mỗi vật thể là tập compact, nên nó là một tập Borel. Cho $\varepsilon > 0$. Với $j$ lớn ta có $K_j \subseteq K + \varepsilon B$. Các tập $K + B/k$ giảm tới $K$ khi $k \to \infty$, vì $K$ đóng. Các hàm chỉ thị của chúng không vượt quá hàm chỉ thị của $K + B$. Vậy theo @thm:mct-dominated, $\operatorname{vol}(K + B/k) \to \operatorname{vol}(K)$. Do đó $\limsup_j \operatorname{vol}(K_j) \le \operatorname{vol}(K)$.

Nếu $\operatorname{vol}(K) = 0$, thì ta đã xong. Giả sử $\operatorname{vol}(K) > 0$. Khi đó $K$ không nằm trong một siêu phẳng, nên phần trong tương đối của nó theo @prop:cvxh-relative-interior là một phần trong. Sau một phép tịnh tiến, $\rho B \subseteq K$ với $\rho > 0$, nên $h_K(u) \ge \rho$ với $u$ đơn vị. Cho $0 < \delta < \rho$, và lấy $j$ đủ lớn để $d_H(K_j, K) \le \delta$. Với $u$ đơn vị,
$$ \Big( 1 - \frac{\delta}{\rho} \Big) h_K(u) = h_K(u) - \frac{\delta}{\rho} h_K(u) \le h_K(u) - \delta \le h_{K_j}(u) . $$
Theo tính thuần nhất và @prop:cbod-support-rules, $(1 - \delta/\rho) K \subseteq K_j$. Theo @thm:cvar-linear, $\operatorname{vol}(K_j) \ge (1 - \delta/\rho)^n \operatorname{vol}(K)$. Điều này đúng với mỗi $\delta$, nên $\liminf_j \operatorname{vol}(K_j) \ge \operatorname{vol}(K)$.
:::

::: pitfall pit:cbod-volume-interior
Một giới hạn của các vật thể có điểm trong có thể là một vật thể dẹt. Các hình chữ nhật $[0, 1] \times [0, 1/j]$ dần tới đoạn thẳng $[0, 1] \times \{0\}$. Vậy các vật thể có điểm trong không lập thành một tập con đóng của $\mathcal{K}^n$, và một chứng minh sự tồn tại phải giữ cho thể tích cách xa $0$.
:::

## Vật thể có một tính chất cực trị

::: example ex:cbod-largest-triangle (Một tam giác lớn nhất trong một vật thể)
Cho $K$ là một vật thể lồi trong mặt phẳng có điểm trong. Diện tích của tam giác $\operatorname{conv}\{a, b, c\}$ là $\frac12 |\det(b - a, c - a)|$, một hàm liên tục trên tập compact $K \times K \times K$. Theo @thm:extreme-value-rn, hàm này đạt giá trị lớn nhất, nên $K$ chứa một tam giác có diện tích lớn nhất.
:::

::: example ex:cbod-least-triangle (Một tam giác nhỏ nhất bao quanh một vật thể)
Cho $K$ là một vật thể phẳng với $B(z, \rho) \subseteq K$ với một $\rho > 0$ nào đó, và gọi $A_0$ là cận dưới đúng của diện tích các tam giác chứa $K$. Mỗi tam giác như vậy có diện tích không nhỏ hơn $\operatorname{vol}(K) > 0$. Lấy các tam giác $T_j \supseteq K$ có diện tích $a_j \to A_0$ và $a_j \le A_0 + 1$.

Các đỉnh luôn bị chặn. Nếu $x \in T_j$, thì $T_j$ chứa tam giác có đỉnh $x$ và có đáy là đường kính của $B(z, \rho)$ vuông góc với $x - z$. Tam giác này có diện tích $\rho |x - z|$, nên $|x - z| \le (A_0 + 1)/\rho$. Theo @thm:bolzano-weierstrass-rn, các đỉnh của một dãy con hội tụ tới ba điểm, và bao lồi của ba điểm này là tam giác $T$. Khi đó $T_j \to T$ theo $d_H$, và $K \subseteq T_j \subseteq T + \varepsilon_j B$ với $\varepsilon_j \to 0$ cho $K \subseteq T$. Diện tích liên tục theo các đỉnh, nên $T$ có diện tích $A_0$.
:::

Trong ví dụ tiếp theo, mọi bề rộng đều bằng $1$. @sec:cbod-width nghiên cứu các vật thể như vậy.

::: example ex:cbod-least-constant-width (Một vật thể nhỏ nhất có bề rộng không đổi)
Gọi $\mathcal{W}$ là tập các vật thể phẳng $K$ với $0 \in K$ và $w_K(u) = 1$ với mọi $u$ đơn vị. Với $x, y \in K$ và $u = (x - y)/|x - y|$, ta có $|x - y| = \langle x - y, u \rangle \le w_K(u) = 1$, nên $K \subseteq B$. Theo @eq:cbod-metric, bề rộng $w_K(u)$ liên tục theo $K$, và một giới hạn của các tập chứa $0$ thì chứa $0$. Vậy $\mathcal{W}$ đóng. Theo @thm:cbod-blaschke nó là tập compact, và theo @prop:cbod-volume diện tích đạt giá trị nhỏ nhất trên $\mathcal{W}$. Định lý Blaschke-Lebesgue nói rằng tam giác Reuleaux có bề rộng $1$ cho giá trị nhỏ nhất này. Ta không chứng minh định lý này ở đây, và @exr:cbod-blaschke-lebesgue phác thảo một chứng minh.
:::

::: check chk:cbod-selection

1. Dãy các khoảng $[0, j]$ trong $\mathbb{R}$ có một dãy con hội tụ không?
2. Trong chứng minh của @thm:cbod-blaschke, vì sao giới hạn $h$ là một hàm tựa chứ không chỉ là một hàm liên tục?
3. Trong @ex:cbod-least-triangle, vì sao diện tích của tam giác giới hạn phải dương?
:::
