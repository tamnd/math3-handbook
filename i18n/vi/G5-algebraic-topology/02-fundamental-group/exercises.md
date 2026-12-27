---
title: Bài tập
source: content/G5-algebraic-topology/02-fundamental-group/exercises.md
source_hash: "1c15aa49"
translator: agent
reviewed_by: ""
---

::: exercise exr:fgrp-star-shaped {level=1}
Một tập $A \subseteq \mathbb{R}^n$ gọi là hình sao đối với $a \in A$ khi đoạn thẳng từ $a$ đến mỗi điểm của $A$ nằm trong $A$. Hãy chứng minh rằng $A$ đơn liên. Hãy viết đồng luân đường từ một vòng tại $a$ đến vòng hằng. Sau đó hãy xử lý một vòng tại một điểm khác $x_0$ bằng @thm:fgrp-basepoint.
:::

::: exercise exr:fgrp-power-degree {level=1}
Cho $n \ge 1$. Hãy chứng minh rằng $\omega_n \simeq_p \omega_1 \cdot \omega_1 \cdots \omega_1$, với $n$ thừa số, để $[\omega_1]^n = [\omega_n]$. Cho $g \colon S^1 \to S^1$ là $g(z) = z^n$ theo ký hiệu phức, với $n \in \mathbb{Z}$. Hãy chứng minh rằng $g \circ \omega_1 = \omega_n$, và $g_*$ là phép nhân với $n$ trên $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$. Với những $n$ nào thì $g_*$ là một đẳng cấu?
:::

::: exercise exr:fgrp-torus-meridian {level=1}
Cho $a$ là đường kinh tuyến của @ex:fgrp-torus-loops. Với những số nguyên $m$ và $n$ nào thì vòng $(\omega_m, \omega_n)$ đồng luân đường với $a$? Hãy chứng minh rằng vòng $s \mapsto (\omega_1(s), \omega_1(2s(1 - s)))$ đồng luân đường với $a$, và vòng chạy $a \cdot b$ rồi đến $\bar{b}$ cũng vậy.
:::

::: exercise exr:fgrp-punctured-plane {level=1}
Hãy tính bậc quanh $0$ của elip $\gamma(s) = (3 \cos 2\pi s, \sin 2\pi s)$, và bậc quanh $0$ của vòng $\gamma - (5, 0)$. Hãy chứng minh rằng hai vòng trong $\mathbb{R}^2 \setminus \{ 0 \}$ tại điểm $(1, 0)$ đồng luân đường khi và chỉ khi chúng có cùng bậc quanh $0$.
:::

::: exercise exr:fgrp-lean-circle {level=1 lean=true}
Hãy chứng minh trong Lean rằng nhóm cơ bản của đường tròn là $\mathbb{Z}$. Trong Mathlib, đường tròn là `AddCircle (1 : ℝ)`, đường thẳng modulo $1$, và nhóm cơ bản tại `x` là `FundamentalGroup (AddCircle (1 : ℝ)) x`. Đây là một nhóm nhân, nên $\mathbb{Z}$ xuất hiện dưới dạng `Multiplicative ℤ`.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

example (x : AddCircle (1 : ℝ)) :
    Nonempty (FundamentalGroup (AddCircle (1 : ℝ)) x ≃* Multiplicative ℤ) := by
  sorry
```
:::

::: lean exr:fgrp-lean-circle
:::

::: exercise exr:fgrp-basepoint-iso {level=2}
Cho $h$ là một đường từ $x_0$ đến $x_1$ và $k$ là một đường từ $x_1$ đến $x_2$. Hãy chứng minh rằng $\beta_{h \cdot k} = \beta_k \circ \beta_h$, và $\beta_h$ là ánh xạ đồng nhất khi $h$ là một vòng với $[h] = 1$. Hãy suy ra một lần nữa rằng $\beta_h$ là một đẳng cấu, với nghịch đảo $\beta_{\bar{h}}$. Hãy viết ra các đồng luân đường mà bạn dùng ở mỗi bước.
:::

::: exercise exr:fgrp-product-group {level=2}
Hãy viết ra chứng minh của @prop:fgrp-product với đầy đủ các đồng luân đường. Sau đó hãy tính $\pi_1$ của xuyến $(S^1)^n$ số chiều $n$, của $S^1 \times S^2$, của $S^1 \times D^2$ và của hình trụ $S^1 \times I$. Những không gian nào trong số này là đơn liên?
:::

::: exercise exr:fgrp-abelian-basepoint {level=2}
Cho $X$ liên thông đường. Hãy chứng minh rằng $\pi_1(X, x_0)$ là abel khi và chỉ khi $\beta_h = \beta_{h'}$ với mọi hai đường $h$ và $h'$ từ $x_0$ đến $x_1$, với mỗi điểm $x_1$.
:::

::: exercise exr:fgrp-topological-group {level=2}
Cho $G$ là một nhóm tôpô (@def:spq-topological-group) với phần tử đơn vị $e$. Với các vòng $f$ và $g$ tại $e$, đặt $(f \ast g)(s) = f(s) g(s)$, tích trong $G$. Hãy chứng minh rằng $f \cdot g \simeq_p f \ast g \simeq_p g \cdot f$. Hãy viết $f \cdot g$ dưới dạng $(f \cdot c_e) \ast (c_e \cdot g)$. Hãy kết luận rằng $\pi_1(G, e)$ là abel, và kiểm tra điều đó cho $S^1 \subseteq \mathbb{C}$ và cho xuyến.
:::

::: exercise exr:fgrp-simply-connected-paths {level=2}
Hãy chứng minh rằng một không gian liên thông đường $X$ là đơn liên khi và chỉ khi mọi hai đường trong $X$ có cùng các đầu mút thì đồng luân đường với nhau.
:::

::: exercise exr:fgrp-mobius-boundary {level=2}
Cho $M$ là dải Möbius của @ex:htpy-mobius, với đường tròn lõi $C$ và biên $E$ của nó, tức ảnh của hai cạnh $y = \pm 1$. Hãy chứng minh rằng $E$ là một đường tròn, và một vòng chạy một lần dọc $E$ thì đồng luân trong $M$ với một vòng chạy hai lần dọc $C$. Hãy suy ra rằng phép nhúng $E \to M$ cảm sinh phép nhân với $2$ trên $\mathbb{Z}$, và không có phép co rút nào của $M$ lên $E$.
:::

::: exercise exr:fgrp-compute-polygons {level=2 compute=true}
Hãy dùng các hàm `Steps`, `Crossings` và `Signs` của gói Go `winding` cho các vòng đa giác sau. Vòng thứ nhất là hình vuông với các đỉnh $(-0.8, -1.1)$, $(-0.8, 0.9)$, $(1.2, 0.9)$ và $(1.2, -1.1)$, theo thứ tự này. Tiếp theo hãy lấy ngôi sao năm cánh của @ex:fgrp-pentagram, và cũng ngôi sao năm cánh ấy được xoay sao cho một đỉnh nằm tại $(1, 0)$. Tiếp theo hãy lấy đa giác của $\omega_3$ với $12$ đỉnh và đa giác của $\omega_{-2}$ với $9$ đỉnh. Vòng cuối cùng là hình vuông với các đỉnh $(2, -1)$, $(2, 1)$, $(3, 1)$ và $(3, -1)$. Hãy cho biết các bậc, các tổng góc và số lần cắt đi lên và đi xuống. Sau đó hãy giải thích vì sao đa giác của $\omega_n$ với $m$ đỉnh có bậc $n$ chỉ khi $m > 2|n|$.
:::

::: exercise exr:fgrp-homotopy-lifting {level=3}
Hãy đưa ra một chứng minh thứ hai cho phần tồn tại của @prop:fgrp-homotopy-lifting, bằng một công thức không cần lưới. Hãy chọn $\delta > 0$ sao cho $|F(z) - F(z')| < 2$ khi $|z - z'| < \delta$, và một số nguyên $N > \sqrt{2} / \delta$. Với $z \in I \times I$, đặt $z_k = (k/N) z$. Đặt
$$ \tilde{F}(z) = \tilde{x}_0 + \frac{1}{2\pi} \sum_{k=0}^{N-1} \sigma(F(z_k), F(z_{k+1})) , $$
với góc có dấu $\sigma$ của @eq:fgrp-step. Hãy chứng minh rằng $\tilde{F}$ liên tục và $p \circ \tilde{F} = F$.
:::

::: exercise exr:fgrp-borsuk-ulam {level=3}
1. Một ánh xạ $h \colon S^1 \to S^1$ gọi là chẵn khi $h(-z) = h(z)$ với mọi $z$. Hãy chứng minh, như trong chứng minh của @lem:fgrp-odd-degree, rằng một ánh xạ chẵn có bậc chẵn. Hãy đưa ra một ánh xạ chẵn có bậc $2$.
2. Hãy kiểm tra một bước của chứng minh của @thm:fgrp-borsuk-ulam-two. Hãy chứng minh rằng phép chiếu $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ biến bán cầu trên đóng một cách đồng phôi lên $D^2$, và suy ra rằng thu hẹp $h$ trong chứng minh có bậc $0$.
3. Hãy suy ra rằng nếu $S^2$ là hợp của ba tập đóng $F_1$, $F_2$, $F_3$ thì một trong số chúng chứa hai điểm xuyên tâm đối. Hãy dùng ánh xạ $x \mapsto (d(x, F_1), d(x, F_2))$.
:::

::: exercise exr:fgrp-sphere {level=3}
Hãy chứng minh @prop:fgrp-sphere. Trước hết hãy chứng minh rằng $S^n$ liên thông đường với $n \ge 1$. Sau đó hãy thực hiện kế hoạch nêu sau phát biểu. Hãy chứng minh rằng phép chiếu xuyên tâm $x \mapsto x / (x \cdot v)$ biến bán cầu mở $\{ x : x \cdot v > 0 \}$ một cách đồng phôi lên mặt phẳng $\{ y : y \cdot v = 1 \}$ và biến các cung của đường tròn lớn thành các đoạn thẳng. Hãy chứng minh rằng một hợp hữu hạn các đường tròn lớn không phủ $S^n$ khi $n \ge 2$.
:::

::: exercise exr:fgrp-no-fixed-point {level=3}
Cho $g \colon S^1 \to S^1$ là một ánh xạ không có điểm bất động. Hãy chứng minh rằng $g$ đồng luân với ánh xạ xuyên tâm đối $z \mapsto -z$, bằng một đồng luân di chuyển $g(z)$ dọc cung từ $g(z)$ đến $-z$ tránh $z$. Hãy suy ra rằng $\deg g = 1$. Hãy chứng minh thêm rằng một ánh xạ $S^1 \to S^1$ có bậc khác $1$ thì có một điểm bất động.
:::

::: exercise exr:fgrp-poincare {level=4 source=poincare1895}
Trong Mục 12 của *Analysis situs*, Poincaré theo dõi giá trị của một số hàm đa trị theo các điểm của một đa tạp. Khi điểm chạy quanh một chu tuyến đóng rồi trở về, các giá trị bị hoán vị hoặc thay đổi, và các thay đổi này tạo thành một nhóm. Hãy viết điều này bằng ngôn ngữ của chương này cho $X = \mathbb{C} \setminus \{ 0 \}$. Hãy thác triển $\log z$ dọc một vòng $\gamma$ tại $1$, bắt đầu từ giá trị $0$, và chứng minh rằng nó trở về với giá trị $2\pi i \deg \gamma$. Hãy thác triển $\sqrt{z}$ theo cùng cách, và chứng minh rằng nó trở về sau khi bị nhân với $(-1)^{\deg \gamma}$. Hãy suy ra hai đồng cấu từ $\pi_1(X, 1)$, lên $\mathbb{Z}$ và lên $\{ \pm 1 \}$, và giải thích vì sao một nhóm các thay đổi như thế luôn là một thương của $\pi_1$.
:::

::: exercise exr:fgrp-borsuk-antipodes {level=4 source=borsuk1933}
Năm 1933, Borsuk chứng minh rằng nếu $S^n$ là hợp của $n + 1$ tập đóng thì một trong số chúng chứa hai điểm xuyên tâm đối. Phần 3 của @exr:fgrp-borsuk-ulam chứng minh trường hợp $n = 2$. Hãy chứng minh rằng số $n + 1$ là tốt nhất có thể với $n = 2$: hãy chiếu bốn mặt của một tứ diện đều có tâm tại $0$ lên $S^2$ từ tâm. Hãy chứng minh rằng không tập nào trong bốn tập đóng ấy chứa hai điểm xuyên tâm đối. Sau đó hãy chứng minh rằng mỗi ánh xạ $S^2 \to \mathbb{R}^2$ với $f(-x) = -f(x)$ đều có một không điểm.
:::
