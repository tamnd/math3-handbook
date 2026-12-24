---
title: "Khi tích phân quá lớn"
source: content/P8-high-dimensional-probability/10-chaining/08-chn-gap.md
source_hash: "a7bb9a92"
translator: agent
reviewed_by: ""
---

Với một quá trình Gauss, tích phân entropy có phải cũng là một cận dưới không? @thm:gcp-sudakov chặn dưới cận trên đúng bằng cách chỉ dùng một tỉ lệ, còn tích phân cộng theo mọi tỉ lệ. Với tập tiếp theo, khoảng cách giữa hai cận là vô hạn.

::: proposition prop:chn-gap (Một quá trình bị chặn có tích phân vô hạn) {lean="none: không có trong Mathlib"}
Cho $g_1, g_2, \ldots$ là các biến Gauss chuẩn tắc độc lập, và đặt
$$ X_k = \frac{g_k}{\sqrt{1 + \log k}} \qquad (k = 1, 2, 3, \ldots) . $$
Khi đó $\mathbb{E} \sup_k \lvert X_k \rvert \le 2.1$, nhưng $\int_0^\infty \sqrt{\log N(\mathbb{N}, d, \varepsilon)} \, d\varepsilon = \infty$ với mêtric chính tắc $d$.
:::

Ở đây $X_k = \langle g, t_k \rangle$ với các điểm $t_k = e_k/\sqrt{1 + \log k}$ của một không gian Hilbert (@fig:chn-gap).

::: proof
*Cận trên đúng.* Một biến Gauss chuẩn tắc có $\mathbb{P}(\lvert g_1 \rvert \ge x) \le e^{-x^2/2}$. Với $u \ge 2$, cận hợp cho
$$ \mathbb{P}\big( \sup_k \lvert X_k \rvert \ge u \big) \le \sum_{k=1}^\infty e^{-u^2(1 + \log k)/2} = e^{-u^2/2} \sum_{k=1}^\infty k^{-u^2/2} \le \frac{\pi^2}{6} e^{-u^2/2} . $$
Tích phân của xác suất này trên $u > 0$ không vượt quá $2 + \frac{\pi^2}{6} \int_2^\infty e^{-u^2/2} \, du < 2.1$.

*Tích phân.* Đặt $a_k = 1/\sqrt{1 + \log k}$. Với $j \ne k$, ta có $d(j, k) = \sqrt{a_j^2 + a_k^2} > a_k$. Vậy với $\varepsilon \le a_k$, điểm $k$ không thuộc hình cầu bán kính $\varepsilon$ nào quanh một điểm khác, và chính điểm $k$ phải là một tâm. Do đó $N(\mathbb{N}, d, \varepsilon)$ ít nhất là số các $k$ có $a_k \ge \varepsilon$, tức là số các $k$ có $k \le e^{\varepsilon^{-2} - 1}$. Với $\varepsilon \le \frac12$, suy ra $\log N(\mathbb{N}, d, \varepsilon) \ge \varepsilon^{-2} - 1 - \log 2 \ge \frac12 \varepsilon^{-2}$, và tích phân của $\frac{1}{\sqrt 2 \, \varepsilon}$ trên $(0, \frac12)$ là vô hạn.
:::

Ở đây, một cận hợp cho mọi điểm cùng một lúc là tốt, vì ta có thể dành cho một biến có phương sai nhỏ một độ lệch lớn so với độ lệch chuẩn của biến đó. Một chuỗi xử lý mọi điểm có $a_k \approx \varepsilon$ theo cùng một cách, và phải trả giá lại ở mỗi tỉ lệ.

::: figure fig:chn-gap {fig=p8-chn-gap width=1.0 panels=2}
(a) Các điểm $t_1$, $t_2$ và $t_3$ trên các trục của $\mathbb{R}^3$. (b) Với $n$ điểm đầu tiên: tích phân entropy (các chấm ở trên) và kỳ vọng của cận trên đúng (các chấm ở dưới). Trục của $n$ có thang lôgarit.
:::

::: example ex:chn-gap-numbers (Hữu hạn điểm)
Với $n$ điểm đầu tiên, cả hai số hữu hạn, và ta có thể tính được hai số này (@exr:chn-compute).

| $n$ | $\mathbb{E} \max_{k \le n} X_k$ | Tích phân entropy |
|---|---|---|
| $10$ | $1.043$ | $1.547$ |
| $10^3$ | $1.376$ | $2.037$ |
| $10^6$ | $1.460$ | $2.360$ |

Các kỳ vọng bị chặn, còn tích phân tăng không giới hạn: cận $\frac{1}{\sqrt2 \, \varepsilon}$ đúng với $a_n \le \varepsilon \le \frac12$, nên tích phân có cỡ ít nhất là $\log \log n$.
:::

## Các tập trong $\mathbb{R}^n$

Với một ellipsoid, khoảng cách giữa hai số là một lũy thừa của lôgarit. Cho $\mathcal{E} = \{ x \in \mathbb{R}^n : \sum_k k \, x_k^2 \le 1 \}$, có các bán trục $1/\sqrt k$. Theo bất đẳng thức Cauchy-Schwarz, $\sup_{x \in \mathcal{E}} \langle g, x \rangle = \big( \sum_k g_k^2/k \big)^{1/2}$, nên
$$ w(\mathcal{E}) \le \Big( \sum_{k=1}^n \frac1k \Big)^{1/2} \le \sqrt{1 + \log n} . $$ {#eq:chn-ellipsoid}
Nhưng tích phân entropy của $\mathcal{E}$ ít nhất là $c \log n$ (@exr:chn-ellipsoid). Tích phân này lớn hơn cần thiết ít nhất $c \sqrt{\log n}$ lần. Theo hướng của một trục ngắn, ellipsoid mỏng, và một lưới có cùng bán kính ở mọi phần không dùng được điều này (@fig:chn-ellipsoid).

::: figure fig:chn-ellipsoid {fig=p8-chn-ellipsoid width=1.0 panels=2}
Elip có các bán trục $1$ và $1/\sqrt2$, với các lưới có bán kính $\frac12$ (a) và $\frac14$ (b). Các đường tròn có bán kính của lưới.
:::

Phần mất đi không bao giờ lớn hơn nhiều so với mức này.

::: proposition prop:chn-two-sided (Kết hợp Dudley và Sudakov) {lean="none: dựa trên thm:chn-dudley và thm:gcp-sudakov"}
Cho $n \ge 2$, cho $T \subset \mathbb{R}^n$ khác rỗng và bị chặn, và đặt $S = \sup_{\varepsilon > 0} \varepsilon \sqrt{\log N(T, \varepsilon)}$. Có các hằng số tuyệt đối $c, C > 0$ với
$$ c \, S \le w(T) \le C \, S \log n . $$ {#eq:chn-two-sided}
:::

Bất đẳng thức bên trái là @thm:gcp-sudakov. Bất đẳng thức bên phải là @exr:chn-two-sided.

Để lấp khoảng cách này, các lưới phải mịn hơn ở nơi tập lớn và thô hơn ở nơi tập mỏng. Chương 12 làm điều này và tìm được $w(T)$, sai khác một nhân tử hằng số.

::: check chk:chn-gap
1. Hãy tìm tích phân entropy của tập gồm hai điểm $t_1$ và $t_2$.
2. Trong @prop:chn-gap, có phải $X_k \to 0$ hầu chắc chắn không?
3. Với những tập nào của @prop:gcp-width-table, bạn dự đoán rằng $S$ và $w(T)$ có cùng cỡ?
:::
