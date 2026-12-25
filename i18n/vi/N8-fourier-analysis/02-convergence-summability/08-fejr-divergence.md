---
title: "Sự phân kỳ"
source: content/N8-fourier-analysis/02-convergence-summability/08-fejr-divergence.md
source_hash: "dccfe26e"
translator: agent
reviewed_by: ""
---

Mục này xây dựng bằng tay một hàm liên tục có chuỗi Fourier phân kỳ tại $0$. Cách xây dựng đi theo Fejér [@fejer1910]; ví dụ đầu tiên là của du Bois-Reymond [@duboisreymond1876].

Ta cộng các khối nhỏ theo chuẩn sup nhưng có tổng riêng lớn tại $0$. Mỗi khối được xây dựng từ
$$ Q_n(\theta) = \sum_{k=1}^{n} \frac{\sin k\theta}{k} , $$
tổng riêng của sóng răng cưa trong A2 Mục 8.7.

::: lemma lem:fejr-sine-sums (Các tổng sin bị chặn) {lean="none: a bound on a trigonometric sum by a careful estimate; Mathlib has no such bound"}
Với mọi $n \ge 1$ và mọi số thực $\theta$, $|Q_n(\theta)| \le 1 + \pi$.
:::

::: proof
$Q_n$ là hàm lẻ, có chu kỳ $2\pi$, và triệt tiêu tại $0$ và $\pi$, nên ta xét $0 < \theta < \pi$. Gọi $m$ là số nguyên nhỏ nhất với $m \ge \frac{1}{\theta}$; khi đó $m \ge 1$, và mọi $k < m$ đều có $k < \frac1\theta$.

Phần đầu. Với $k < m$, $|\sin k\theta| \le k\theta$, nên mỗi số hạng có giá trị tuyệt đối không quá $\theta$. Có $m - 1 < \frac{1}{\theta}$ số hạng như vậy, nên tổng của chúng không quá $1$.

Phần đuôi. Với $k \ge m$, đặt $T_k = \sum_{j=m}^{k} \sin j\theta$. Công thức tích cho $2 \sin \frac{\theta}{2} \sin j\theta = \cos (j - \frac12)\theta - \cos (j + \frac12)\theta$, nên tổng rút gọn liên tiếp, và với $\sin \frac{\theta}{2} \ge \frac{\theta}{\pi}$,
$$ |T_k| = \Big| \frac{\cos (m - \frac12)\theta - \cos (k + \frac12)\theta}{2 \sin \frac{\theta}{2}} \Big| \le \frac{1}{\sin \frac{\theta}{2}} \le \frac{\pi}{\theta} . $$
Phép lấy tổng từng phần, với $\sin k\theta = T_k - T_{k-1}$ và $T_{m-1} = 0$, cho với $n \ge m$
$$ \sum_{k=m}^{n} \frac{\sin k\theta}{k} = \sum_{k=m}^{n-1} T_k \Big( \frac1k - \frac{1}{k + 1} \Big) + \frac{T_n}{n} . $$
Các trọng $\frac1k - \frac{1}{k+1}$ đều dương và cộng với $\frac1n$ cho tổng $\frac1m$. Vậy phần đuôi không quá $\frac{\pi}{\theta m} \le \pi$.
:::

## Các khối

Với các số nguyên $m > n \ge 1$, đặt
$$ B_{m,n}(\theta) = 2 \sin (m\theta) \, Q_n(\theta) = \sum_{k=1}^{n} \frac{\cos (m - k)\theta - \cos (m + k)\theta}{k} , $$ {#eq:fejr-block}
trong đó dạng thứ hai đến từ $2 \sin m\theta \sin k\theta = \cos (m - k)\theta - \cos (m + k)\theta$. Ba điều sau được suy ra.

1. $|B_{m,n}| \le 2(1 + \pi)$ ở mọi nơi, theo @lem:fejr-sine-sums, và $B_{m,n}(0) = 0$.
2. Các tần số của $B_{m,n}$ nằm trong $m - n \le |j| \le m + n$. Vậy $S_N B_{m,n} = 0$ khi $N < m - n$, và $S_N B_{m,n} = B_{m,n}$ khi $N \ge m + n$.
3. $S_m B_{m,n}$ giữ lại các số hạng $\cos (m - k)\theta$, có tần số nhỏ hơn $m$, và bỏ đi các số hạng $\cos (m + k)\theta$. Vậy
$$ S_m B_{m,n}(0) = \sum_{k=1}^{n} \frac1k \ge \log (n + 1) , $$
khi so sánh tổng với $\int_1^{n+1} \frac{dx}{x}$.

::: theorem thm:fejr-divergent (Hàm liên tục của Fejér có chuỗi phân kỳ) {lean="none: Fejér's construction of a continuous function with a divergent Fourier series is not in Mathlib"}
Đặt $n_q = 2^{q^3}$ và $m_q = 2 n_q$ với $q \ge 1$, và
$$ f(\theta) = \sum_{q=1}^{\infty} \frac{1}{q^2} B_{m_q, n_q}(\theta) . $$
Khi đó $f$ liên tục trên đường tròn, $f(0) = 0$, và $S_{m_q} f(0) \ge q \log 2$ với mọi $q$. Vậy chuỗi Fourier của $f$ phân kỳ tại $0$.
:::

::: proof
Theo điều 1, số hạng thứ $q$ có giá trị tuyệt đối không quá $\frac{2(1 + \pi)}{q^2}$, và $\sum \frac{1}{q^2} < \infty$. Theo tiêu chuẩn Weierstrass, chuỗi hội tụ đều, nên $f$ liên tục, và $f(0) = 0$ vì mọi khối đều triệt tiêu tại $0$.

Sự hội tụ đều cho phép lấy các hệ số theo từng số hạng: $\hat f(j) = \sum_q \frac{1}{q^2} \hat B_q(j)$, trong đó $B_q = B_{m_q, n_q}$. Theo điều 2, các tần số của $B_q$ nằm trong $n_q \le |j| \le 3 n_q$. Các dải này rời nhau, vì $3 n_q < n_{q+1}$ nghĩa là $3 < 2^{3q^2 + 3q + 1}$, điều đúng với $q \ge 1$. Vậy có nhiều nhất một khối đóng góp vào mỗi $\hat f(j)$, và $S_N f = \sum_q \frac{1}{q^2} S_N B_q$, một tổng chỉ có hữu hạn số hạng khác không.

Cố định $q$ và lấy $N = m_q = 2 n_q$. Với $p < q$, dải của $B_p$ kết thúc tại $3 n_p < n_q \le N$, nên $S_N B_p = B_p$, triệt tiêu tại $0$. Với $p > q$, dải của $B_p$ bắt đầu tại $n_p > 3 n_q > N$, nên $S_N B_p = 0$. Chỉ còn $p = q$, và theo điều 3
$$ S_{m_q} f(0) = \frac{1}{q^2} \sum_{k=1}^{n_q} \frac1k \ge \frac{\log (n_q + 1)}{q^2} \ge \frac{q^3 \log 2}{q^2} = q \log 2 . $$
:::

@fig:fejr-divergence cho thấy các tổng riêng của $f$ tại $0$. Giữa $N = n_q$ và $N = 3 n_q$, khối $q$ nâng chúng từ $0$ lên đỉnh $\frac{1}{q^2} \sum_{k \le n_q} \frac1k$ rồi hạ xuống lại. Các đỉnh tăng chậm; đỉnh thứ tư cần $N = 2^{65}$. Thế nhưng $\sigma_N f(0) \to 0$, theo định lý Fejér.

::: figure fig:fejr-divergence {fig=n8-fejr-divergence width=0.95}
(a) Các tổng riêng $S_N f(0)$ của hàm Fejér theo $\log_2 N$, với $N$ tới $2^{66}$. Mỗi khối cho một gai trên $[q^3, q^3 + \log_2 3]$. (b) Các đỉnh $S_{m_q} f(0)$ với $q = 1, \dots, 8$, bằng $1.5$, $1.53$, $2.14$ và $2.81$ khi $q \le 4$, so với cận dưới $q \log 2$.
:::

## Các tổng riêng như những toán tử

Trên $L^1(\mathbb{T})$, cũng như trên $C(\mathbb{T})$, $S_N$ có chuẩn $L_N$: $\lVert D_N * f \rVert_1 \le L_N \lVert f \rVert_1$ theo định lý Tonelli, và $S_N F_M = \sigma_M D_N \to D_N$ đều khi $M \to \infty$, với $\lVert F_M \rVert_1 = 1$. Vì $L_N \to \infty$, định lý Banach-Steinhaus (@thm:omap-banach-steinhaus) cho một $f \in L^1(\mathbb{T})$ có các tổng riêng không hội tụ trong $L^1$. Trong $L^2$, chúng luôn hội tụ: $S_N f$ là hình chiếu trực giao của $f$ lên bao tuyến tính của các $e^{in\theta}$ với $|n| \le N$, và hệ này đầy đủ (@thm:hilb-trig-complete). Với $1 < p < \infty$, chúng cũng hội tụ trong $L^p$, một hệ quả của định lý M. Riesz mà Chương 6 phát biểu.

## Hầu khắp nơi

::: remark rem:fejr-kolmogorov (Ví dụ của Kolmogorov, chỉ phát biểu)
Có một $f \in L^1(\mathbb{T})$ có chuỗi Fourier phân kỳ tại hầu khắp mọi điểm. Andrey Kolmogorov tìm ra nó năm 1923, khi còn là sinh viên [@kolmogorov1923], và năm 1926 ông cải tiến nó thành một chuỗi phân kỳ tại mọi điểm. Sách của Katznelson có một chứng minh [@katznelson2004, Chapter II].
:::

::: remark rem:fejr-carleson (Định lý Carleson, chỉ phát biểu)
Nếu $f \in L^2(\mathbb{T})$ thì $S_N f \to f$ hầu khắp nơi. Đây là bài toán của Lusin, và Lennart Carleson đã giải nó năm 1966 [@carleson1966]. Nói riêng, chuỗi Fourier của mọi hàm liên tục hội tụ hầu khắp nơi.
:::

::: check chk:fejr-divergence
1. Viết $B_{3,1}$ và $B_{4,2}$ thành tổng của các cosin, và tính $S_3 B_{3,1}(0)$ và $S_4 B_{4,2}(0)$.
2. Vì sao trong chứng minh của @thm:fejr-divergent, các dải của các khối phải rời nhau?
3. Hàm của Kolmogorov khả tích. Vì sao định lý Carleson không áp dụng cho nó?
:::
