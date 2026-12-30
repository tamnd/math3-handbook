---
title: Quá trình Gauss và định nghĩa
source: content/P3-probability-theory/13-brownian-motion/02-brown-definition.md
source_hash: "6f478670"
translator: agent
reviewed_by: ""
---

Các giới hạn trong @prop:brown-walk-fdd là các vectơ Gauss với hiệp phương sai $\min(t_i, t_j)$. Một họ biến ngẫu nhiên mà mọi họ con hữu hạn của nó đều là vectơ Gauss có một tên gọi riêng.

::: definition def:brown-gaussian-process (Quá trình Gauss)
Cho $T$ là một tập hợp. Một họ $(X_t)_{t \in T}$ các biến ngẫu nhiên trên cùng một không gian xác suất là một **quá trình Gauss** nếu với mọi $t_1, \ldots, t_m \in T$ vectơ $(X_{t_1}, \ldots, X_{t_m})$ là một vectơ Gauss (@def:lind-gaussian-vector). Hàm kỳ vọng của nó là $\mu(t) = \mathbb{E} X_t$, và hàm hiệp phương sai của nó là $c(s, t) = \operatorname{Cov}(X_s, X_t)$.
:::

::: lean def:brown-gaussian-process
:::

Phân phối của một vectơ Gauss được xác định bởi kỳ vọng và hiệp phương sai của nó. Vậy $\mu$ và $c$ xác định mọi phân phối $\mathbb{P}\big((X_{t_1}, \ldots, X_{t_m}) \in A\big)$, tức các phân phối hữu hạn chiều của quá trình. Hàm hiệp phương sai là nửa xác định dương: với $a_1, \ldots, a_m \in \mathbb{R}$,
$$ \sum_{i, j} a_i a_j \, c(t_i, t_j) = \operatorname{Var}\Big( \sum_i a_i X_{t_i} \Big) \ge 0 . $$
Ngược lại, cho $\mu$ là một hàm và $c$ là một hàm đối xứng nửa xác định dương trên $T \times T$. Với $t_1, \ldots, t_m$ lấy phân phối $N\big((\mu(t_i)), (c(t_i, t_j))\big)$, phân phối này tồn tại theo phần 1 của @prop:lind-gaussian-linear. Các phân phối này tương thích, vì một vectơ con của một vectơ Gauss là vectơ Gauss với ma trận con làm hiệp phương sai. Với $T$ đếm được, định lý mở rộng Kolmogorov (@thm:indep-kolmogorov-extension) cho một quá trình Gauss với kỳ vọng $\mu$ và hiệp phương sai $c$. Cùng chứng minh đó đúng cho mọi tập $T$ [@durrett2019].

Với $T = [0, \infty)$ và $c(s, t) = \min(s, t)$, tính dương có một chứng minh ngắn. Vì $\min(s, t) = \int_0^\infty \mathbf{1}_{[0, s]}(u) \mathbf{1}_{[0, t]}(u) \, du$,
$$ \sum_{i, j} a_i a_j \min(t_i, t_j) = \int_0^\infty \Big( \sum_i a_i \mathbf{1}_{[0, t_i]}(u) \Big)^2 du \ge 0 . $$ {#eq:brown-min-psd}
@fig:brown-covariance vẽ hàm $\min(s, t)$ và đối chiếu nó với các bước ngẫu nhiên.

::: figure fig:brown-covariance {fig=p3-brown-covariance width=1.0 panels=2}
Hiệp phương sai $\min(s, t)$, với hạt giống numpy $2$. (a) Hình vuông $[0, 1]^2$ tô độ đậm theo $\min(s, t)$, đậm hơn ở các giá trị lớn hơn, với các đường mức tại $\frac14$, $\frac12$ và $\frac34$. Mỗi đường mức có một điểm gãy trên đường chéo. (b) Các lát cắt $t \mapsto \min(s, t)$ với $s = \frac14, \frac12, \frac34$. Các chấm là hiệp phương sai mẫu của $W_{64}(s)$ và $W_{64}(t)$ trên $20\,000$ bước ngẫu nhiên, tại $t = k/8$.
:::

## Chuyển động Brown

::: definition def:brown-brownian (Chuyển động Brown)
Một họ $(B_t)_{t \ge 0}$ các biến ngẫu nhiên là một **chuyển động Brown** nếu

1. nó là một quá trình Gauss với kỳ vọng $0$ và hiệp phương sai $\operatorname{Cov}(B_s, B_t) = \min(s, t)$, và
2. với hầu hết $\omega$, quỹ đạo $t \mapsto B_t(\omega)$ liên tục trên $[0, \infty)$.
:::

::: lean def:brown-brownian
:::

Vì $\operatorname{Var} B_0 = 0$, ta có $B_0 = 0$ hầu chắc chắn. Định nghĩa tương đương thông dụng dùng các số gia.

::: proposition prop:brown-increments (Chuyển động Brown qua các số gia)
Cho $(B_t)_{t \ge 0}$ là một họ biến ngẫu nhiên. Khi đó phần 1 của @def:brown-brownian đúng khi và chỉ khi $B_0 = 0$ hầu chắc chắn và, với mọi $0 = t_0 < t_1 < \cdots < t_m$, các số gia $B_{t_i} - B_{t_{i-1}}$ độc lập với các phân phối $N(0, t_i - t_{i-1})$.
:::

::: proof
Giả sử phần 1 đúng. Vectơ các số gia là một ảnh tuyến tính của $(B_{t_0}, \ldots, B_{t_m})$, nên nó là vectơ Gauss theo phần 2 của @prop:lind-gaussian-linear. Các phương sai của nó là $t_i - 2 t_{i-1} + t_{i-1} = t_i - t_{i-1}$. Với $i < j$, $t_{i-1} < t_i \le t_{j-1} < t_j$, nên
$$ \operatorname{Cov}(B_{t_i} - B_{t_{i-1}}, B_{t_j} - B_{t_{j-1}}) = t_i - t_i - t_{i-1} + t_{i-1} = 0 . $$
Theo @prop:lind-uncorrelated-independent các số gia độc lập.

Ngược lại, các biến chuẩn độc lập tạo thành một vectơ Gauss, vì hàm đặc trưng của vectơ là tích của các thừa số $e^{-u_i^2 (t_i - t_{i-1})/2}$. Với $0 < t_1 < \cdots < t_m$ vectơ $(B_{t_1}, \ldots, B_{t_m})$ là ảnh của các số gia qua ma trận gồm các số một ở dưới đường chéo. Vậy nó là vectơ Gauss với hiệp phương sai $\min(t_i, t_j)$, theo phép tính ở cuối chứng minh của @prop:brown-walk-fdd. Mọi tập hữu hạn các thời điểm đều sắp xếp được về dạng này, khi thêm $B_0 = 0$.
:::

::: lean prop:brown-increments
:::

Vậy $B_t - B_s \sim N(0, t - s)$ với $s < t$, và số gia trên một khoảng thời gian $h$ có độ lớn $\sqrt{h}$, lớn hơn $h$ rất nhiều khi $h$ nhỏ. Điều này đã gợi ý rằng các quỹ đạo gồ ghề. Trong Mathlib, phần 1 của định nghĩa là `ProbabilityTheory.IsPreBrownianReal`, và `IsBrownianReal` thêm điều kiện quỹ đạo liên tục.

## Tính liên tục là một đòi hỏi riêng

Các phân phối hữu hạn chiều không quyết định được các quỹ đạo có liên tục hay không. Cho $B$ là một chuyển động Brown, và cho $U$ có phân phối đều trên $[0, 1]$ và độc lập với $B$. Đặt
$$ B'_t = B_t + \mathbf{1}_{\{t = U\}} . $$
Với mỗi $t$ cố định, $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(U = t) = 0$. Vậy mọi họ hữu hạn $(B'_{t_1}, \ldots, B'_{t_m})$ bằng $(B_{t_1}, \ldots, B_{t_m})$ hầu chắc chắn, và $B'$ thỏa mãn phần 1. Nhưng hầu như không quỹ đạo nào của $B'$ liên tục, vì mỗi quỹ đạo nhảy một bước $1$ tại $U$.

Quá trình mà định lý Kolmogorov dựng nên sống trên $\mathbb{R}^{[0, \infty)}$ với σ-đại số tích. Mỗi biến cố trong σ-đại số đó được quyết định bởi các giá trị tại đếm được thời điểm, vì các biến cố như vậy tạo thành một σ-đại số chứa các tập trụ. Tập các hàm liên tục không thuộc loại này. Vậy cách dựng đó không thể cho các quỹ đạo liên tục. Ta cần một cách dựng trực tiếp, và @sec:brown-levy đưa ra một cách.

::: check chk:brown-definition
1. Cho $B$ là một chuyển động Brown. Tìm phân phối của $B_3 - B_1$ và hiệp phương sai của $B_1$ và $B_3 - B_1$.
2. Hàm $c(s, t) = \max(s, t)$ có nửa xác định dương trên $[0, \infty)$ không? Thử với các thời điểm $1$ và $2$ và $a = (1, -1)$.
3. Cho $X_t = tZ$ với $Z \sim N(0, 1)$. $X$ có phải là một quá trình Gauss không? Tìm hiệp phương sai của nó, và giải thích vì sao nó không phải là một chuyển động Brown.
:::
