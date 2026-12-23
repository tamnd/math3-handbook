---
title: "Số chiều"
source: content/N13-harmonic-analysis/12-kakeya/06-hkk-dimension.md
source_hash: "11a0dbf9"
translator: agent
reviewed_by: ""
---

Một tập Besicovitch trong mặt phẳng có diện tích $0$. Nó có nhỏ như một đường cong không? Số chiều đo điều này, và hàm cực đại cho câu trả lời.

Nếu $E_\delta$ là lân cận của một tập chứa một đoạn thẳng đơn vị theo mọi phương, thì $|E_\delta| \ge c / \log \frac1\delta$ trong mặt phẳng. Điều này cho thấy ngay rằng số chiều đếm hộp là $2$. Số chiều Hausdorff khó hơn, vì một phủ có thể dùng các tập có nhiều cỡ. Khi đó một đoạn thẳng chỉ gặp các tập của mỗi cỡ trong một phần độ dài của nó. Vậy ta cần một cận cho các tập chứa một phần $\lambda$ của một ống.

::: lemma lem:hkk-dimension (Từ hàm cực đại đến số chiều) {lean="none: new; Mathlib has Hausdorff dimension but no maximal function over tubes"}
Cho $0 < s_0 \le n$ và $M > 0$. Giả sử với mỗi $\varepsilon > 0$ có $c_\varepsilon > 0$ và $\delta_\varepsilon > 0$ với
$$ |E| \ge c_\varepsilon \, \delta^{n - s_0 + \varepsilon} \, \lambda^M \, \sigma(S)^M , \qquad S = \{ e \in S^{n-1} : K_\delta 1_E(e) \ge \lambda \} , $$ {#eq:hkk-dimension}
với mọi tập Borel $E \subseteq \mathbb{R}^n$, $0 < \delta < \delta_\varepsilon$ và $0 < \lambda \le 1$. Khi đó mỗi tập trong $\mathbb{R}^n$ chứa một đoạn thẳng đơn vị theo mọi phương có số chiều Hausdorff ít nhất là $s_0$.
:::

Trong @exr:hkk-dimension có chứng minh đầy đủ. Ta phủ tập $B$ bằng các hình cầu và gom vào $E_k$ các hình cầu có bán kính từ $2^{-k}$ đến $2^{-k+1}$. Với mỗi hướng, đoạn thẳng trong $B$ gặp một $E_k$ nào đó trên một phần có độ dài ít nhất là $\frac{1}{2k^2}$, vì $\sum \frac{1}{2k^2} < 1$. Khi đó có một $k$ dùng được cho một tập $S_k$ các hướng với $\sigma(S_k) \ge \frac{c}{k^2}$. Với $k$ này giả thiết cho một cận dưới của $|E_k|$, và do đó cho một cận dưới của số hình cầu của nó. Các thừa số $k^{-2}$ không gây hại, vì $2^{\varepsilon k}$ lớn hơn mỗi lũy thừa của $k$.

::: theorem thm:hkk-davies (Davies) {lean="none: new; Mathlib has no Besicovitch sets"}
Mỗi tập trong $\mathbb{R}^2$ chứa một đoạn thẳng đơn vị theo mọi phương có số chiều Hausdorff $2$. Nói riêng, điều này đúng với mỗi tập Besicovitch trong mặt phẳng.
:::

::: proof
Cho $E$ là một tập Borel với $|E| < \infty$, $0 < \delta \le \frac12$, và cho $S$ như trong @eq:hkk-dimension. Bất đẳng thức Markov và @thm:hkk-cordoba với $f = 1_E$ cho
$$ \lambda^2 \sigma(S) \le \int_{S^1} (K_\delta 1_E)^2 \, d\sigma \le C \log \frac1\delta \, |E| . $$ {#eq:hkk-restricted}
Vì $\sigma(S) \ge \frac{1}{2\pi} \sigma(S)^2$ và $\log \frac1\delta \le C_\varepsilon \delta^{-\varepsilon}$, đây là @eq:hkk-dimension với $n = 2$, $s_0 = 2$ và $M = 2$. Vậy số chiều ít nhất là $2$ theo @lem:hkk-dimension, và nó không quá $2$ với mỗi tập trong mặt phẳng (@prop:haus-countable-stability, @thm:haus-box-compare).
:::

Nửa sau của dòng cuối dùng việc mặt phẳng là một hợp đếm được của các tập bị chặn. Vậy một tập Besicovitch trong mặt phẳng nhỏ về diện tích, nhưng không nhỏ về số chiều. Lôgarit trong @eq:hkk-cordoba cho phép diện tích bằng $0$, và chỉ một lũy thừa của $\frac1\delta$ mới làm giảm số chiều.

::: example ex:hkk-scales (Diện tích nhỏ và số chiều đầy đủ)
Cho $T$ có diện tích $\frac12$ và đáy $1$, và lại lấy cây với các tỉ số của @exr:hkk-best-ratio. Thang đo tự nhiên của nó là đáy $\delta = 2^{-k}$ của một tam giác mỏng. Viết diện tích của cây là $\delta^\kappa$. Một tập mà các lân cận $E_\delta$ có diện tích $\delta^\kappa$ ở mọi thang đo nhỏ có số chiều đếm hộp $2 - \kappa$. Vậy $\kappa$ đo số chiều mà cây tiết kiệm được ở thang đo $\delta$.

Diện tích không quá $\frac{1}{k+2}$, nên $\kappa \ge \frac{\log_2(k+2)}{k}$. Số này là $0.358$ với $k = 10$, $0.067$ với $k = 100$ và $0.010$ với $k = 1000$. Theo @exr:hkk-tubes diện tích ít nhất là $\frac{c}{k}$, nên ta cũng có $\kappa \le \frac{\log_2 (k/c)}{k}$. Cả hai cận dần tới $0$. Diện tích giảm về $0$, nhưng chậm hơn mỗi lũy thừa của $\delta$, và trong giới hạn không tiết kiệm được chút số chiều nào.
:::

::: check chk:hkk-dimension
1. Vì sao với @lem:hkk-dimension, chỉ biết @eq:hkk-dimension với $\lambda = 1$ là chưa đủ?
2. Từ cận $\lVert K_\delta f \rVert_2 \le C \delta^{-1/4} \lVert f \rVert_2$ với $n = 2$, bổ đề cho số chiều nào?
3. Cho $B$ là một tập Besicovitch trong mặt phẳng. Số chiều Hausdorff của $B \times [0, 1]$ là bao nhiêu? Hãy dùng @thm:hkk-davies và sự kiện là $\dim_H (B \times [0, 1]) \ge \dim_H B + 1$.
:::
