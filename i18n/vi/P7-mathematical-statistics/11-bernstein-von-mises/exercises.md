---
title: "Bài tập"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/exercises.md
source_hash: "2cca15ec"
translator: agent
reviewed_by: ""
---

::: exercise exr:brvm-poisson {level=1}
Mười số đếm Poisson với kỳ vọng $\theta$ có tổng $30$. Mật độ tiên nghiệm là $\theta e^{-\theta}$ trên $(0, \infty)$. Tìm phân phối hậu nghiệm cùng với kỳ vọng và độ lệch chuẩn của nó, và tìm phân phối chuẩn của @eq:brvm-main.
:::

::: exercise exr:brvm-three-of-twenty {level=1}
Một đồng xu cho $3$ mặt ngửa trong $20$ lần tung, và tiên nghiệm là tiên nghiệm đều. Khoảng giữa các phân vị hậu nghiệm $0.025$ và $0.975$ là $(0.054, 0.363)$. Tính khoảng của phân phối chuẩn trong @eq:brvm-main. Bạn sẽ báo cáo khoảng nào?
:::

::: exercise exr:brvm-shrink {level=1}
Cho $P_\theta = N(\theta, 1)$ với tiên nghiệm $N(0, 1)$, $n = 4$ và $\bar X = 1$. Tìm phân phối hậu nghiệm, và tìm phân phối chuẩn của định lý với $T_n = \bar X$. Với những $n$ nào thì hai tâm khác nhau ít hơn $\frac1{10}$ độ lệch chuẩn hậu nghiệm?
:::

::: exercise exr:brvm-stirling {level=1}
Viết $n! = \int_0^\infty x^n e^{-x} \, dx$ với $x = nu$, và dùng phương pháp Laplace tại $u = 1$. Chứng minh rằng $n! = \sqrt{2 \pi n} \, (n/e)^n \, (1 + o(1))$.
:::

::: exercise exr:brvm-two-normals {level=2}
Cho $\Sigma$ là ma trận xác định dương. Chỉ ra rằng $d_{TV} ( N(a, \Sigma), N(b, \Sigma) ) = 2 \Phi ( \frac12 \lvert \Sigma^{-1/2} (a - b) \rvert ) - 1$. Khoảng cách này lớn bao nhiêu nếu tâm sai một phần mười độ lệch chuẩn? Điều kiện đối với $T_n$ trong phần 2 của @thm:brvm-main có cần thiết không?
:::

::: exercise exr:brvm-no-mean {level=2}
Một đồng xu có xác suất ngửa $g(\theta) = \frac12 + \frac{\theta}{4 (1 + \lvert \theta \rvert)}$ với $\theta \in \mathbb{R}$, và tiên nghiệm là phân phối Cauchy.

1. Chỉ ra rằng kỳ vọng hậu nghiệm không tồn tại, dù dữ liệu là gì.
2. Chỉ ra rằng các điều kiện của @thm:brvm-main đúng tại mỗi $\theta_0$.
3. Chỉ ra rằng với $P_\theta = N(\theta, 1)$ và cùng tiên nghiệm đó, kỳ vọng hậu nghiệm tồn tại.
:::

::: exercise exr:brvm-point {level=2}
Cho $P_\theta = N(\theta, 1)$ và $Z = \sqrt n \, \bar X$. So sánh $M_0 \colon \theta = 0$ với $M_1 \colon \theta \sim N(0, 1)$.

1. Chỉ ra rằng $B_{01} = \sqrt{1 + n} \, \exp ( {-\frac{n Z^2}{2 (n + 1)}} )$. Với $Z = 1.96$, các xác suất tiên nghiệm $\frac12$, và $n = 10$, $1000$ và $10^6$, tìm xác suất hậu nghiệm của $M_0$.
2. Cho giá trị đúng là $\theta = h/\sqrt n$. Chỉ ra rằng $B_{01} \to \infty$ theo xác suất với mỗi $h$. Kiểm định với mức $0.05$ cho kết quả thế nào khi $h = 5$?
:::

::: exercise exr:brvm-price-one {level=2}
Chọn mô hình có $\hat\ell_j - c_n k_j$ lớn nhất. Cho $M_1$ là $N(\theta, 1)$, và cho $M_0$ là phân phối của nó với $\theta = 0$. Chỉ ra rằng với $c_n = 1$, dưới $M_0$ quy tắc này chọn $M_1$ với xác suất $0.157$ với mỗi $n$. Với những $c_n$ nào thì xác suất chọn mô hình đúng tiến tới $1$ dưới mọi phân phối của $M_1$?
:::

::: exercise exr:brvm-finite {level=2}
Cho $\Theta = \{ \theta_0, \ldots, \theta_m \}$ với $m + 1$ phân phối khác nhau, và cho mỗi điểm có xác suất tiên nghiệm dương $\pi_j$. Chỉ ra rằng $\frac1n \ln \Pi_n \{ \theta_j \} \to -D(P_{\theta_0} \Vert P_{\theta_j})$ với $j \ge 1$, với xác suất $1$ dưới $P_{\theta_0}$, kể cả khi số này vô hạn.
:::

::: exercise exr:brvm-jeffreys {level=2}
Giả sử các điều kiện của @thm:brvm-laplace được thỏa mãn với mật độ tiên nghiệm $\frac1C \sqrt{\det I(\theta)}$ và một hằng số hữu hạn $C$, và giả sử $I(\theta)$ liên tục và khả nghịch.

1. Từ @eq:brvm-laplace, ta được công thức nào cho bằng chứng?
2. Với $36$ mặt ngửa trong $100$ lần tung, tính $\ln B_{10}$ của mô hình này so với đồng xu cân đối theo công thức đó, và so sánh nó với giá trị chính xác $1.4419$.
3. Tiên nghiệm này có làm thay đổi phân phối giới hạn của @thm:brvm-main không?
:::

::: exercise exr:brvm-start {level=3}
Cho $P_\theta$ có mật độ $e^{\theta - x}$ với $x > \theta$, và đặt $m_n = \min(X_1, \ldots, X_n)$. Tiên nghiệm trên $\mathbb{R}$ có ở gần $\theta_0$ một mật độ liên tục và dương tại $\theta_0$.

1. Chỉ ra rằng với xác suất $1$, phân phối của $n (m_n - \theta)$ dưới $\Pi_n$ tiến tới phân phối mũ với kỳ vọng $1$ theo biến phân toàn phần.
2. Tìm khoảng $[m_n - c/n, m_n]$ có xác suất phủ đúng bằng $1 - \alpha$, và tìm giới hạn của khối lượng hậu nghiệm của nó.
3. Với mật độ tiên nghiệm $1$ trên $\mathbb{R}$, so sánh các sai số bình phương trung bình của $m_n$, của kỳ vọng hậu nghiệm và của trung vị hậu nghiệm.
:::

::: exercise exr:brvm-boundary {level=3}
Cho $P_\theta = N(\theta, 1)$, $\Theta = [0, \infty)$ và $\theta_0 = 0$. Cho tiên nghiệm có trên $[0, \varrho]$ một mật độ liên tục và dương. Đặt $Z = \sqrt n \, \bar X$, và gọi $Q_z$ là phân phối $N(z, 1)$ thu hẹp trên $[0, \infty)$ và chuẩn hóa.

1. Chỉ ra rằng khoảng cách giữa phân phối của $\sqrt n \, \theta$ dưới $\Pi_n$ và $Q_Z$ tiến tới $0$ theo xác suất dưới $P_{\theta_0}$.
2. Chỉ ra rằng một khoảng giữa hai phân vị hậu nghiệm có mức thuộc $(0, 1)$ không bao giờ chứa $\theta_0$.
3. Lấy mật độ tiên nghiệm $1$ trên $[0, \infty)$. Chỉ ra rằng khoảng có mật độ hậu nghiệm cao nhất với khối lượng $1 - \alpha$ chứa $\theta_0$ với xác suất $\frac{1}{1 + \alpha}$, với mỗi $n$.
:::

::: exercise exr:brvm-regression {level=3}
Mô hình là $Y = \theta x + e$ với $e \sim N(0, 1)$, và mật độ tiên nghiệm là $1$ trên $\mathbb{R}$. Thực ra $Y = \theta_0 x + \sigma(x) e$. Ở đây $x = 1$ có xác suất $0.9$ và $\sigma(1) = 1$, còn $x = 3$ có xác suất $0.1$ và $\sigma(3) = 2$. Tìm phân phối hậu nghiệm từ $n$ cặp độc lập, và tìm giới hạn của xác suất phủ của khoảng giữa các phân vị $0.025$ và $0.975$ của nó. Lũy thừa $\eta$ nào của hàm hợp lý sửa được khoảng này?
:::

::: exercise exr:brvm-sequence {level=4 source=freedman1999}
Cho $X_i = \theta_i + n^{-1/2} e_i$ với $i \ge 1$, trong đó các $e_i \sim N(0, 1)$ độc lập. Theo tiên nghiệm, các $\theta_i \sim N(0, i^{-2a - 1})$ độc lập, còn giá trị đúng là $\theta_{0, i} = i^{-b - 1/2}$ với $0 < b < a$. Gọi $\hat\theta$ là kỳ vọng hậu nghiệm, và gọi $r_n$ là bán kính sao cho hình cầu $\{ \sum_i (\theta_i - \hat\theta_i)^2 \le r_n^2 \}$ có khối lượng hậu nghiệm $0.95$.

1. Tìm phân phối hậu nghiệm, và chỉ ra rằng $r_n^2 \le C n^{-2a/(2a + 1)}$ với một hằng số $C$.
2. Chỉ ra rằng bình phương độ chệch $\sum_i (E \hat\theta_i - \theta_{0, i})^2$ ít nhất là $c \, n^{-2b/(2a + 1)}$ với $c > 0$.
3. Kết luận rằng hình cầu chứa giá trị đúng với một xác suất tiến tới $0$.
:::

::: exercise exr:brvm-rare {level=2 compute=true}
Một tỉ lệ $\theta$ ở gần $0$, và $n = 50$. Tính xác suất phủ của khoảng giữa các phân vị hậu nghiệm $0.025$ và $0.975$ với các tiên nghiệm $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(\frac12, \frac12)$ và $\operatorname{Beta}(1, 19)$, và của khoảng của Bob trong Mục 11.1, với $\theta = 0.005, 0.01, 0.02, 0.03, 0.05$. Vì sao xác suất phủ có các bước nhảy?
:::

::: exercise exr:brvm-lean {level=2 lean=true}
Chứng minh trong Lean bất đẳng thức @eq:brvm-weights cho một tập hữu hạn $\Theta$. Các tên hữu ích là `Finset.abs_sum_le_sum_abs` và `abs_add_le`.

```lean
example {Θ : Type*} [Fintype Θ] (w v : Θ → ℝ) (hw : ∀ t, 0 ≤ w t)
    (hW : 0 < ∑ t, w t) (hV : 0 < ∑ t, v t) :
    (∑ t, |w t / (∑ s, w s) - v t / (∑ s, v s)|) / 2 ≤
      (∑ t, |w t - v t|) / ∑ s, v s := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:brvm-one-likelihood để giải thích vì sao tiên nghiệm mất ảnh hưởng khi $n$ lớn.
- **Thảo luận.** Ann và Bob báo cáo gần như cùng một khoảng. Họ có nói cùng một điều không?
- **Dự án.** Chọn một tỉ lệ trong cuộc sống của chính bạn, và viết ra tiên nghiệm của bạn trước khi đếm. Bạn cần bao nhiêu dữ liệu để hai tiên nghiệm cho gần như cùng một khoảng?
