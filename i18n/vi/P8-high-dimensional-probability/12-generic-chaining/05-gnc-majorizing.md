---
title: "Định lý Talagrand"
source: content/P8-high-dimensional-probability/12-generic-chaining/05-gnc-majorizing.md
source_hash: "25c8bfa8"
translator: agent
reviewed_by: ""
---

::: theorem thm:gnc-majorizing (Định lý độ đo trội) {lean="none: còn xa so với Mathlib; cần bất đẳng thức Slepian"}
Có một hằng số tuyệt đối $c > 0$ sao cho với mỗi quá trình Gauss quy tâm $(X_t)_{t \in T}$ có mêtric chính tắc $d$
$$ c \, \gamma_2(T, d) \le \mathbb{E} \sup_{t \in T} X_t \le 5 \, \gamma_2(T, d) . $$ {#eq:gnc-majorizing}
Nói riêng, hai số này cùng hữu hạn hoặc cùng vô hạn.
:::

Kỳ vọng của cận trên đúng theo quy tắc @eq:gcp-sup-finite. Tên gọi **định lý độ đo trội** xuất phát từ dạng cũ hơn có một độ đo, trình bày trong Mục 12.8.

::: proof
*Cận trên.* Một quá trình Gauss quy tâm thỏa mãn @eq:chn-exponential với mêtric chính tắc của quá trình đó. Theo @thm:gnc-upper, kỳ vọng không vượt quá $3.5 \sqrt2 \, \gamma_2(T, d) \le 5 \gamma_2(T, d)$.

*Cận dưới.* Cho $F$ là phiếm hàm @eq:gnc-functional. Ta có thể giả sử $F(T) < \infty$. Với $s, t \in T$, ta có $\mathbb{E} \max(X_s, X_t) = \mathbb{E} \max(X_s - X_t, 0) = d(s, t)/\sqrt{2\pi}$, nên $\Delta(T) \le \sqrt{2\pi} \, F(T) < \infty$. Theo @prop:gnc-growth, $F$ thỏa mãn điều kiện tăng trưởng với các hằng số tuyệt đối $c_0$ và $r$. Vậy @thm:gnc-partition cho một dãy phân hoạch chấp nhận được, và với bất đẳng thức bên trái của @prop:gnc-partitions, ta có
$$ \gamma_2(T, d) \le \sup_{t \in T} \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le \Big( \frac{120 \, r}{c_0} + 6 \sqrt{2\pi} \Big) F(T) . $$
:::

Với giá trị số $c_2 = 0.479$ của Mục 12.3, số trong ngoặc khoảng $8000$. Trong @ex:gnc-equal, tỉ số của $\gamma_2(T, d)$ với kỳ vọng của cận trên đúng chỉ là $3.2$.

## Định lý nói gì

Với một tập $T \subseteq \mathbb{R}^n$ và $X_t = \langle g, t \rangle$, mêtric là $\lvert s - t \rvert$, và kỳ vọng là độ rộng Gauss của Mục 8.8. Vậy $w(T)$ và $\gamma_2(T, \lvert \cdot \rvert)$ là cùng một số, sai khác một nhân tử tuyệt đối, với mọi số chiều.

Để chặn trên $\mathbb{E} \sup X_t$, chỉ cần đưa ra một dãy chấp nhận được. Theo định lý, luôn có một dãy cho đúng cỡ, nên không có phương pháp nào khác tốt hơn quá một nhân tử hằng số.

::: example ex:gnc-convex (Bao lồi)
Cho $T \subseteq \mathbb{R}^n$ bị chặn, có bao lồi $\operatorname{conv} T$. Một hàm tuyến tính có cùng cận trên đúng trên hai tập này, nên $w(\operatorname{conv} T) = w(T)$. Theo @eq:gnc-majorizing, $\gamma_2(\operatorname{conv} T, \lvert \cdot \rvert) \le C \, \gamma_2(T, \lvert \cdot \rvert)$. Lấy $T = \{\pm e_1, \ldots, \pm e_n\}$. Dễ viết ra một dãy chấp nhận được của $T$ có tổng cỡ $\sqrt{\log n}$. Bao lồi là hình cầu đơn vị của $\ell^1$. Theo định lý, hình cầu này cũng có một dãy như vậy, nhưng không dễ viết ra dãy đó.
:::

Trong $\mathbb{R}^n$, các cận Dudley và Sudakov kết hợp lại vẫn để lại một nhân tử cỡ $\log n$ (@prop:chn-two-sided). Phiếm hàm $\gamma_2$ lấp khoảng cách này.

::: check chk:gnc-majorizing
1. Cho $\mathbb{E} \sup_t X_t < \infty$. Từ @thm:gnc-majorizing, ta biết gì về các số phủ $N(T, d, \varepsilon)$?
2. Cho $(X_t)$ và $(Y_t)$ là các quá trình Gauss quy tâm trên $T$ với các mêtric $d_X \le 2 d_Y$. Hãy so sánh các cận trên đúng bằng @thm:gnc-majorizing và bằng @thm:gcp-sudakov-fernique.
:::
