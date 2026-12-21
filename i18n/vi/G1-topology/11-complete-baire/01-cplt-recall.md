---
title: Tính đầy đủ không phải là một tính chất tôpô
source: content/G1-topology/11-complete-baire/01-cplt-recall.md
source_hash: "e492ef72"
translator: agent
reviewed_by: ""
---

Một không gian mêtric là [[complete-metric-space|đầy đủ]] khi mỗi [[cauchy-sequence-metric|dãy Cauchy]] hội tụ (@def:cmpl-complete). Theo @thm:baire-category, trong một không gian mêtric đầy đủ, một giao đếm được các tập mở trù mật là trù mật, nên mỗi không gian mêtric đầy đủ là một [[baire-space|không gian Baire]]. Cả hai phát biểu đều dùng mêtric. Ví dụ tiếp theo cho thấy mêtric có vai trò quan trọng.

::: proposition prop:cplt-not-topological (Tính đầy đủ không phải là một tính chất tôpô)
Khoảng $(0, 1)$ và đường thẳng $\mathbb{R}$, với các mêtric thông thường, là đồng phôi. Đường thẳng là đầy đủ, còn khoảng thì không.
:::

::: proof
Ánh xạ $h(x) = \tan(\pi x - \pi/2)$ liên tục và tăng ngặt từ $(0, 1)$ lên $\mathbb{R}$, và ánh xạ ngược $y \mapsto 1/2 + \arctan(y)/\pi$ của nó liên tục. Vậy $h$ là một phép đồng phôi. Dãy $1/n$ với $n \ge 2$ là một dãy Cauchy trong $(0, 1)$, và nó không có giới hạn trong $(0, 1)$.
:::

Phép đồng phôi chuyển mêtric của $\mathbb{R}$ thành mêtric $\rho(x, y) = |h(x) - h(y)|$ trên $(0, 1)$. Mêtric này đầy đủ, vì $h$ là một phép đẳng cự từ $((0, 1), \rho)$ lên $\mathbb{R}$, và nó cho tôpô thông thường của $(0, 1)$, vì $h$ là một phép đồng phôi. Theo chiều ngược lại, $d(x, y) = |\arctan x - \arctan y|$ là một mêtric tương thích trên $\mathbb{R}$ không đầy đủ: dãy $n$ là Cauchy theo $d$ và không có giới hạn. Vậy một tôpô có thể có cả mêtric tương thích đầy đủ lẫn không đầy đủ.

Có một cách thứ hai để tìm một mêtric đầy đủ trên $(0, 1)$. Cho $f(x) = 1/(x (1 - x))$, và cho $\Gamma \subseteq \mathbb{R}^2$ là đồ thị của $f$. Tập $\Gamma$ đóng trong $\mathbb{R}^2$. Các điểm của nó thỏa $y \, x (1 - x) = 1$, và một giới hạn của các điểm như vậy cũng thỏa đẳng thức này, với $0 < x < 1$. Vậy $\Gamma$ đầy đủ, và phép chiếu $(x, y) \mapsto x$ là một phép đồng phôi từ $\Gamma$ lên $(0, 1)$. Mêtric của $\Gamma$ cho mêtric đầy đủ $|x - x'| + |f(x) - f(x')|$ trên $(0, 1)$ (@fig:cplt-graph-metric). Mục 2 dùng cùng phương pháp này cho mỗi tập mở.

::: figure fig:cplt-graph-metric {fig=g1-cplt-graph-metric width=0.8}
Khoảng $(0, 1)$ nhìn như đồ thị $\Gamma$ của $f(x) = 1/(x (1 - x))$, một tập con đóng của mặt phẳng. Các điểm $x_n = 2^{-n}$ dồn lại gần nhau trên trục, nhưng các điểm tương ứng trên $\Gamma$ leo ra xa nhau. Vậy $(x_n)$ không phải là một dãy Cauchy theo mêtric của $\Gamma$.
:::

::: definition def:cplt-completely-metrizable (Không gian khả mêtric đầy đủ)
Một không gian tôpô $X$ là **khả mêtric đầy đủ** khi nó có một mêtric tương thích đầy đủ.
:::

::: lean def:cplt-completely-metrizable
:::

Một không gian đồng phôi với một không gian khả mêtric đầy đủ thì khả mêtric đầy đủ, nên đây là một tính chất tôpô. Mỗi không gian mêtric đầy đủ là khả mêtric đầy đủ, và $(0, 1)$ cũng vậy. Một không gian con đóng của một không gian khả mêtric đầy đủ là khả mêtric đầy đủ, theo @thm:cmpl-closed-subspace. Không gian $\mathbb{Q}$ khả mêtric và không khả mêtric đầy đủ (@prop:cplt-rationals).

Tính chất Baire là một tính chất tôpô. Một tập mở và trù mật trong $X$ không phụ thuộc vào việc chọn mêtric tương thích. Vậy @thm:baire-category cho kết quả sau.

::: corollary cor:cplt-baire (Không gian khả mêtric đầy đủ là không gian Baire)
Trong một không gian khả mêtric đầy đủ, mỗi giao đếm được các tập mở trù mật là trù mật.
:::

::: lean cor:cplt-baire
:::

::: check chk:cplt-recall
1. Mêtric $|x - y|$ trên $(0, \infty)$ có đầy đủ không? Không gian này có khả mêtric đầy đủ không?
2. Một không gian mêtric có một mêtric tương thích không đầy đủ. Nó vẫn có thể khả mêtric đầy đủ không?
3. Tại sao đồ thị $\Gamma$ đóng, và tại sao đồ thị của $1/x$ trên $(0, 1)$ không đủ để làm cho $(0, 1)$ đầy đủ ở cả hai đầu?
:::
