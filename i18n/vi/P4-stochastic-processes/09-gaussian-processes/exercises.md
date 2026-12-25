---
title: Bài tập
source: content/P4-stochastic-processes/09-gaussian-processes/exercises.md
source_hash: "021bedb8"
translator: agent
reviewed_by: ""
---

::: exercise exr:gpr-min {level=1}
Cho $0 = t_0 < t_1 < \cdots < t_n$ và cho $M$ là ma trận với các phần tử $\min(t_i, t_j)$, $i, j \ge 1$.

1. Hãy chứng minh rằng $\sum_{i, j} a_i a_j \min(t_i, t_j) = \sum_{k=1}^{n} (t_k - t_{k-1}) (a_k + \cdots + a_n)^2$. Suy ra rằng $\min(s, t)$ là một hàm hiệp phương sai trên $[0, \infty)$, và $M$ xác định dương.
2. Hãy tìm $\det M$.
3. Hàm $\max(s, t)$ có phải là một hàm hiệp phương sai trên $[0, \infty)$ không?
:::

::: exercise exr:gpr-bridge-numbers {level=1}
Cho $X_t = B_t - t B_1$ với một chuyển động Brown $B$.

1. Hãy tìm phương sai của $X_t$ và hệ số tương quan của $X_{1/4}$ và $X_{3/4}$.
2. Hãy tìm $\mathbb{P}(|X_{1/2}| > 1)$, và so sánh với $\mathbb{P}(|B_{1/2}| > 1)$.
:::

::: exercise exr:gpr-cosine {level=1}
1. Hãy tìm một quá trình Gauss dừng trên $\mathbb{R}$ với hiệp phương sai $r(t) = \cos t$.
2. Cho $X$ là một quá trình Gauss quy tâm bất kỳ với hiệp phương sai này. Hãy chứng minh rằng $X_t = X_0 \cos t + X_{\pi/2} \sin t$ hầu chắc chắn, với mỗi $t$.
3. Với quá trình trong phần 1, hãy tìm $\mathbb{P}(\sup_t X_t > x)$ với $x > 0$.
:::

::: exercise exr:gpr-closure {level=2}
Cho $K$ là một hàm hiệp phương sai trên $T$.

1. Cho $K(t, t) > 0$ với mọi $t$. Hãy chứng minh rằng $K(s, t) / \sqrt{K(s, s) K(t, t)}$ là một hàm hiệp phương sai.
2. Cho $|K(s, t)| < 1$ với mọi $s, t$. Hãy chứng minh rằng $1/(1 - K(s, t))$ và $-\ln(1 - K(s, t))$ là các hàm hiệp phương sai.
3. Hàm $e^{-|s - t|} - \frac12$ đối xứng và dương trên đường chéo. Hãy chứng minh rằng nó không phải là một hàm hiệp phương sai trên $\mathbb{R}$, nên @prop:gpr-closure không có quy tắc nào cho hiệu.
:::

::: exercise exr:gpr-stationary {level=2}
1. Cho $U$ có phân phối đều trên $[0, 2\pi)$ và $X_t = \sqrt2 \cos(t + U)$. Hãy chứng minh rằng $X$ là quá trình dừng, tìm hiệp phương sai của nó, và chứng minh rằng $X$ không phải là quá trình Gauss.
2. Cho các biến $\xi_n$, $n \in \mathbb{Z}$, độc lập, cùng phân phối, với kỳ vọng $0$ và phương sai $1$. Đặt $X_n = \xi_n + c \, \xi_{n-1}$. Hãy chứng minh rằng $X$ là quá trình dừng, và tìm $r$.
3. Những giá trị nào của $r(1)/r(0)$ có thể xảy ra trong phần 2? Những giá trị nào có thể xảy ra với một dãy dừng yếu có $r(h) = 0$ khi $|h| \ge 2$?
:::

::: exercise exr:gpr-ou-inverse {level=2}
Cho $X$ là một quá trình Ornstein-Uhlenbeck trên $\mathbb{R}$ với $\sigma = 1$, tốc độ $\lambda$ và các quỹ đạo liên tục. Đặt $W_0 = 0$ và $W_t = \sqrt{t} \, X_{(\ln t)/(2 \lambda)}$ với $t > 0$. Hãy chứng minh rằng $W$ là một chuyển động Brown. Với tính liên tục tại $0$, hãy so sánh các giá trị tại các thời điểm hữu tỉ với các giá trị của một chuyển động Brown.
:::

::: exercise exr:gpr-bridge-time {level=2}
Cho $B$ là một chuyển động Brown, $Y_t = (1 - t) B_{t/(1-t)}$ với $0 \le t < 1$, và $Y_1 = 0$. Hãy chứng minh rằng $Y$ là một cầu Brown. Suy ra rằng $\mathbb{P}(X_t \le a (1 - t) + bt \text{ với mọi } t \in [0, 1]) = \mathbb{P}(B_u \le a + bu \text{ với mọi } u \ge 0)$ với một cầu Brown $X$ và $a, b > 0$.
:::

::: exercise exr:gpr-eigenvalues {level=2}
Hãy chứng minh @eq:gpr-brownian-eigen cho $K(s, t) = \min(s, t)$ trên $[0, 1]$. Những điều kiện biên nào thay thế các điều kiện biên của @ex:gpr-bridge-expansion? Công thức @eq:gpr-trace nói gì?
:::

::: exercise exr:gpr-hurst {level=2}
Xét $K_H$ trong @eq:gpr-fbm với $H \ge 1$.

1. Với $H = 1$, hãy tìm một quá trình Gauss với hiệp phương sai này. Các quỹ đạo của nó trông như thế nào?
2. Với $H > 1$, hãy chứng minh rằng $K_H$ không phải là một hàm hiệp phương sai. Hãy dùng các thời điểm $1$ và $2$.
3. Chứng minh của @prop:gpr-fbm hỏng ở đâu khi $H \ge 1$?
:::

::: exercise exr:gpr-existence {level=3}
Hãy chứng minh phần 2 của @thm:gpr-existence với $m = 0$ trong hai trường hợp mà không dùng định lý mở rộng Kolmogorov. Cho $Z_1, Z_2, \ldots$ độc lập và có phân phối chuẩn tắc.

1. Cho $T = \{t_1, t_2, \ldots\}$ đếm được. Hãy tìm các số $L_{nj}$ sao cho $X_{t_n} = \sum_{j \le n} L_{nj} Z_j$ có hiệp phương sai $K$. Các ma trận có thể suy biến.
2. Cho $T = \mathbb{R}$ và cho $K$ liên tục. Hãy mở rộng quá trình của phần 1 từ các thời điểm hữu tỉ lên $\mathbb{R}$ bằng các giới hạn theo trung bình bình phương.
:::

::: exercise exr:gpr-herglotz {level=3}
Hãy chứng minh dạng của @thm:gpr-spectral cho các dãy. Một hàm chẵn $r \colon \mathbb{Z} \to \mathbb{R}$ là hiệp phương sai của một dãy dừng yếu khi và chỉ khi $r(n) = \int \cos(nx) \, \mu(dx)$ với một độ đo hữu hạn $\mu$ trên $[-\pi, \pi]$. Với chiều khó hơn, hãy xét
$$ f_N(x) = \frac{1}{2 \pi N} \sum_{j=1}^{N} \sum_{k=1}^{N} r(j - k) e^{-i(j - k)x} . $$
Hãy chứng minh rằng $f_N \ge 0$, tính $\int_{-\pi}^{\pi} e^{inx} f_N(x) \, dx$, và dùng @thm:wconv-prokhorov.
:::

::: exercise exr:gpr-markov {level=3}
Cho $(X_t)_{t \in T}$ là một quá trình Gauss quy tâm trên một khoảng $T$ với hiệp phương sai $K$, và $K(t, t) > 0$ với mọi $t \in T$.

1. Hãy chứng minh rằng $X$ có tính chất Markov khi và chỉ khi $K(s, u) K(t, t) = K(s, t) K(t, u)$ với mọi $s < t < u$ trong $T$.
2. Hãy kiểm tra điều này cho chuyển động Brown trên $(0, \infty)$ và cho cầu Brown trên $(0, 1)$. Từ đó suy ra lại @prop:gpr-doob cho một hiệp phương sai liên tục.
3. Hãy chứng minh rằng chuyển động Brown phân thứ trên $(0, \infty)$ có tính chất Markov chỉ khi $H = \frac12$. Hãy dùng các thời điểm $1$, $2$, $3$.
:::

::: exercise exr:gpr-posterior {level=3}
Hãy mở rộng @thm:gpr-posterior cho một ma trận suy biến $A$, nên $\sigma^2 = 0$.

1. Hãy chứng minh rằng với mỗi $s$, hệ $A w = k(s)$ có một nghiệm $w(s)$.
2. Hãy chứng minh rằng $\hat m(s) = m(s) + \langle w(s), Y - m_n \rangle$ hầu chắc chắn không phụ thuộc vào nghiệm, và phần 1 của định lý đúng với $\hat K(s, t) = K(s, t) - \langle w(s), k(t) \rangle$.
3. Hãy áp dụng điều này cho $K(s, t) = \cos(s - t)$ và các thời điểm $0$, $\frac{\pi}{2}$, $\pi$.
:::

::: exercise exr:gpr-bridge-square {level=3}
Cho $X$ là một cầu Brown và $U = \int_0^1 X_t^2 \, dt$.

1. Hãy chứng minh rằng $U = \sum_{k \ge 1} Z_k^2 / (k^2 \pi^2)$ hầu chắc chắn, với $Z_k$ lấy từ @eq:gpr-coefficients.
2. Hãy tìm kỳ vọng và phương sai của $U$. Bạn có thể dùng $\sum 1/k^4 = \pi^4/90$.
3. Hãy chứng minh rằng $\mathbb{E}[e^{-uU}] = \prod_{k \ge 1} \big( 1 + 2u/(k^2 \pi^2) \big)^{-1/2}$ với $u \ge 0$.
:::

::: exercise exr:gpr-displacement {level=4 source=uhlenbeckornstein1930}
Cho vận tốc $V$ của một hạt là một quá trình Ornstein-Uhlenbeck với các quỹ đạo liên tục, và $D_t = \int_0^t V_s \, ds$ là độ dời của hạt.

1. Hãy chứng minh rằng $D_t$ có phân phối chuẩn với kỳ vọng $0$ và phương sai $\frac{2 \sigma^2}{\lambda^2} (\lambda t - 1 + e^{-\lambda t})$. Đại lượng này xấp xỉ bằng bao nhiêu khi $t$ nhỏ hoặc lớn?
2. Cho $\lambda \to \infty$ với $2 \sigma^2 / \lambda = c$ cố định. Hãy chứng minh rằng các phân phối hữu hạn chiều của $D$ hội tụ đến các phân phối hữu hạn chiều của $\sqrt{c} \, B$.
3. Hãy đọc bài báo. Tìm công thức của bài báo cho độ dời bình phương trung bình, và xác định xem ở đó điểm xuất phát của vận tốc là cố định hay ngẫu nhiên.
:::

::: exercise exr:gpr-mercer {level=4 source=mercer1909}
Hãy chứng minh @prop:gpr-mercer. Đặt $\mathcal{K} f(s) = \int_0^1 K(s, t) f(t) \, dt$. Bạn có thể dùng việc $\mathcal{K}$ là một toán tử tự liên hợp compact trên $L^2$. Vậy $\mathcal{K} f = \sum_k \lambda_k \langle f, e_k \rangle e_k$ trong $L^2$ với một dãy trực chuẩn $(e_k)$ gồm các hàm riêng với $\lambda_k \ne 0$.

1. Hãy chứng minh rằng $\langle \mathcal{K} f, f \rangle \ge 0$ với $f$ liên tục, rằng $\lambda_k > 0$, và rằng có thể chọn mỗi $e_k$ liên tục.
2. Hãy chứng minh rằng $K - \sum_{k \le n} \lambda_k e_k(s) e_k(t)$ không âm trên đường chéo. Suy ra $\sum_k \lambda_k e_k(t)^2 \le K(t, t)$.
3. Với $s$ cố định, hãy chứng minh rằng $\sum_k \lambda_k e_k(s) e_k(t)$ hội tụ đều theo $t$, đến $K(s, t)$.
4. Hãy kết thúc bằng định lý Dini trên đường chéo.
5. Hãy đọc bài báo. Bài báo có những bước nào trong các bước này, và với giả thiết nào về $K$?
:::

::: exercise exr:gpr-fit {level=3 compute=true}
Hãy khớp một quá trình Gauss với các tháng của `co2_mm_mlo.txt` đến hết tháng 12 năm 2015, với hiệp phương sai @eq:gpr-mauna-loa và $\theta_8 = 1$. Hãy dùng ít nhất $30$ điểm xuất phát.

1. Hãy báo cáo các tham số và hàm log hợp lý của hai cực đại địa phương tốt nhất.
2. Với cả hai, hãy báo cáo sai số trung bình trên 2016 đến 2025 và số tháng nằm trong dải $95$ phần trăm.
3. Hãy lặp lại phép kiểm tra với dữ liệu đến hết tháng 12 năm 2005 và mười năm sau đó. Hãy cố định quy tắc chọn cực đại trước khi nhìn vào các tháng về sau.
:::

::: exercise exr:gpr-lean-min {level=2 lean=true}
Mathlib có ma trận hiệp phương sai của chuyển động Brown trên một tập hữu hạn các thời điểm, dưới tên `ProbabilityTheory.BrownianReal.covMatrix`. Hãy chứng minh rằng mọi dạng toàn phương của nó không âm.

```lean
open ProbabilityTheory

example (I : Finset NNReal) (a : I → ℝ) :
    0 ≤ a ⬝ᵥ (BrownianReal.covMatrix I).mulVec a := by
  sorry
```
:::
