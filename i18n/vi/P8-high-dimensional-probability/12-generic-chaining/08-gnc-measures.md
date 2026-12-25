---
title: "Độ đo, ellipsoid và dấu"
source: content/P8-high-dimensional-probability/12-generic-chaining/08-gnc-measures.md
source_hash: "95005883"
translator: agent
reviewed_by: ""
---

## Một độ đo thay cho nhiều tập

Một độ đo xác suất trên $T$ có thể chứa thông tin của cả một dãy chấp nhận được. Một điểm $t$ có một lân cận với độ đo lớn thì rẻ, còn một điểm trong một vùng trống thì đắt.

::: proposition prop:gnc-measure (Dạng có một độ đo) {lean="none: tương đương với định nghĩa đã dự định có liên kết"}
Có các hằng số tuyệt đối $c, C > 0$ với
$$ c \, \gamma_2(T, d) \le \inf_\mu \, \sup_{t \in T} \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t, \varepsilon))}} \, d\varepsilon \le C \, \gamma_2(T, d) , $$ {#eq:gnc-measure}
trong đó cận dưới đúng lấy trên mọi độ đo xác suất $\mu$ trên $T$ tập trung trên một tập đếm được.
:::

Chứng minh của mệnh đề là @exr:gnc-measure. Một độ đo mà cận trên đúng trong @eq:gnc-measure là hữu hạn gọi là một **độ đo trội**. Với các điểm $t_1, \ldots, t_n$ của Mục 12.1, ta cho mỗi $t_k$ với $k < n$ khối lượng $\frac{3}{\pi^2 k^2}$ và cho $t_n$ phần còn lại. Khi đó cận trên đúng nhỏ hơn $3.2$ với mọi $n$.

## Ellipsoid

::: proposition prop:gnc-ellipsoid ($\gamma_2$ của một ellipsoid) {lean="none: cận dưới dựa trên thm:gnc-upper"}
Cho $a_1 \ge a_2 \ge \cdots \ge a_n > 0$ và $\mathcal{E} = \{ x \in \mathbb{R}^n : \sum_i x_i^2/a_i^2 \le 1 \}$. Với các hằng số tuyệt đối $c, C > 0$
$$ c \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} \le \gamma_2(\mathcal{E}, \lvert \cdot \rvert) \le C \, \Big( \sum_{i=1}^n a_i^2 \Big)^{1/2} . $$ {#eq:gnc-ellipsoid}
:::

::: proof
Theo bất đẳng thức Cauchy-Schwarz, $\sup_{x \in \mathcal{E}} \langle g, x \rangle = \big( \sum_i a_i^2 g_i^2 \big)^{1/2}$. Kỳ vọng của độ dài này không vượt quá $(\sum_i a_i^2)^{1/2}$. Kỳ vọng này cũng không nhỏ hơn độ dài của vectơ gồm các kỳ vọng $a_i \mathbb{E} \lvert g_i \rvert$, tức là $\sqrt{2/\pi} \, (\sum_i a_i^2)^{1/2}$. Bây giờ ta dùng @thm:gnc-majorizing.
:::

Bất đẳng thức bên phải cũng có một chứng minh trực tiếp không dùng biến Gauss (@exr:gnc-ellipsoid). Cho $a_i = 1/\sqrt i$. Khi đó $\gamma_2$ có cỡ $\sqrt{\log n}$, còn theo @exr:chn-ellipsoid, tích phân entropy ít nhất có cỡ $\log n$ (@fig:gnc-ellipsoid).

::: figure fig:gnc-ellipsoid {fig=p8-gnc-ellipsoid width=0.8}
Các ellipsoid có các bán trục $1/\sqrt i$, $i \le n$, với $n$ từ $10$ đến $10^6$. Nét liền có các điểm: độ rộng $w(\mathcal{E})$ tính từ một mẫu. Nét đứt: $(\sum_i a_i^2)^{1/2}$. Nét chấm: $0.147 \log n$, cận dưới của tích phân entropy lấy từ Chương 10. Mỗi đường cong được chia cho giá trị của đường đó tại $n = 10$, nên chỉ có thể so sánh mức tăng.
:::

## Tổng có dấu ngẫu nhiên

Cho $T \subseteq \ell^2$ và cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu ngẫu nhiên độc lập. Quá trình $\sum_i \varepsilon_i t_i$, $t \in T$, gọi là một **quá trình Bernoulli**. Ta viết
$$ b(T) = \mathbb{E} \sup_{t \in T} \sum_i \varepsilon_i t_i , \qquad w(T) = \mathbb{E} \sup_{t \in T} \sum_i g_i t_i , $$
trong đó, như thường lệ, ta lấy cận trên đúng của các kỳ vọng trên các tập con hữu hạn. Có hai cận trên đơn giản. Cận thứ nhất là $b(T) \le \sup_{t \in T} \sum_i \lvert t_i \rvert$, vì mỗi dấu không vượt quá $1$. Cận thứ hai là
$$ b(T) \le \sqrt{\pi/2} \; w(T) . $$ {#eq:gnc-bernoulli-easy}
Để có cận thứ hai, ta viết $g_i = \varepsilon_i \lvert g_i \rvert$ rồi lấy kỳ vọng theo $\lvert g_i \rvert$ ở bên trong cận trên đúng. Với hình cầu đơn vị của $\ell^1$ trong $\mathbb{R}^n$, cận thứ nhất là chính xác, $b(T) = 1$, còn $w(T)$ tăng như $\sqrt{2 \log n}$. Kết hợp hai cận đơn giản này có luôn đủ không?

::: theorem thm:gnc-bernoulli (Bednorz và Latała) {lean="none: chứng minh không có trong cuốn sách này"}
Có một hằng số tuyệt đối $C$ với tính chất sau. Cho $T \subseteq \ell^2$ khác rỗng với $b(T) < \infty$. Khi đó có các tập $T_1, T_2 \subseteq \ell^2$ với $T \subseteq T_1 + T_2$ và
$$ \sup_{t \in T_1} \sum_i \lvert t_i \rvert \le C \, b(T) , \qquad w(T_2) \le C \, b(T) . $$ {#eq:gnc-bernoulli}
:::

Chứng minh có trong [@bednorzlatala2014, Định lý 1.1]. Cùng với các cận đơn giản, định lý xác định $b(T)$ sai khác một nhân tử hằng số với mỗi tập $T$. @exr:gnc-bernoulli gồm chiều đơn giản và đưa chiều kia về các tập hữu hạn.

## Tập con ngẫu nhiên

Cho $X$ là một tập hữu hạn và $0 < p < 1$. Tập ngẫu nhiên $X_p \subseteq X$ chứa mỗi điểm của $X$ với xác suất $p$, độc lập với các điểm khác. Với các bộ trọng số $\lambda = (\lambda_i)_{i \in X}$ có $\lambda_i \ge 0$, các tổng $\sum_{i \in X_p} \lambda_i$ tạo thành một **quá trình chọn**, với một biến cho mỗi $\lambda$ trong một họ $\Lambda$. Đặt
$$ M = \mathbb{E} \sup_{\lambda \in \Lambda} \sum_{i \in X_p} \lambda_i . $$
Khi nào cận trên đúng có thể lớn hơn nhiều so với $M$? Ta nói rằng một họ $\mathcal{F}$ các tập con của $X$ là $p$-*nhỏ* nếu có một họ $\mathcal{G}$ các tập con sao cho mỗi phần tử của $\mathcal{F}$ chứa một phần tử của $\mathcal{G}$, và
$$ \sum_{S \in \mathcal{G}} p^{\lvert S \rvert} \le \frac12 . $$ {#eq:gnc-small}
Khi đó cận hợp trên $\mathcal{G}$ cho $\mathbb{P}(X_p \in \mathcal{F}) \le \frac12$. Chẳng hạn, cho $\lvert X \rvert = N$, $L \ge 2e$ và $k = \lceil LpN \rceil \ge 1$. Họ các tập có ít nhất $k$ điểm là $p$-nhỏ: ta lấy $\mathcal{G}$ gồm mọi tập có $k$ điểm, và dùng $\binom Nk p^k \le (eNp/k)^k \le (e/L)^k \le \frac12$.

::: theorem thm:gnc-selector (Park và Pham) {lean="none: chứng minh không có trong cuốn sách này"}
Có một hằng số tuyệt đối $L > 0$ với tính chất sau. Cho $X$ là một tập hữu hạn, cho $0 < p < 1$, và cho $\Lambda$ là một họ các bộ trọng số $\lambda_i \ge 0$ với $0 < M < \infty$. Khi đó họ
$$ \Big\{ S \subseteq X : \; \sup_{\lambda \in \Lambda} \sum_{i \in S} \lambda_i \ge L M \Big\} $$ {#eq:gnc-selector}
là $p$-nhỏ.
:::

Chứng minh có trong [@parkpham2024b, Định lý 1.2]. Theo bất đẳng thức Markov, xác suất để $X_p$ thuộc họ này không vượt quá $1/L$. Định lý nói nhiều hơn: một cận hợp chứng tỏ được rằng xác suất này nhỏ.

::: check chk:gnc-measures
1. Hãy tính tích phân trong @eq:gnc-measure với $N$ điểm có các khoảng cách bằng nhau và bằng $a$, và với độ đo đều.
2. Hãy tìm $T_1$ và $T_2$ trong @thm:gnc-bernoulli cho hình cầu đơn vị của $\ell^1$ và cho hình cầu đơn vị của $\ell^2$ trong $\mathbb{R}^n$.
:::
