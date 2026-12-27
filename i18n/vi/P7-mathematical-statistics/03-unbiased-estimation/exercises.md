---
title: "Bài tập"
source: content/P7-mathematical-statistics/03-unbiased-estimation/exercises.md
source_hash: "14e9e4a4"
translator: agent
reviewed_by: ""
---

::: exercise exr:unbi-poisson-square {level=1}
Tìm ước lượng không chệch tốt nhất của $\lambda^2$ từ $n$ số đếm Poisson độc lập có trung bình $\lambda$.
:::

::: exercise exr:unbi-exponential-information {level=1}
Tính thông tin của $n$ giá trị độc lập có mật độ $\frac1\beta e^{-x/\beta}$, $x > 0$, về trung bình $\beta$ và về cường độ $\frac1\beta$. Tham số nào trong hai tham số này có một ước lượng không chệch đạt cận?
:::

::: exercise exr:unbi-normal-information {level=1}
Tìm ma trận thông tin của $N(\mu, \sigma^2)$ theo các tham số $(\mu, \sigma)$ và theo $(\mu, \sigma^2)$. Cận cho $\sigma^2$ từ $n$ giá trị là bao nhiêu? Thống kê $S^2$ có đạt cận đó không?
:::

::: exercise exr:unbi-root {level=1}
Chứng minh rằng $\sqrt p$ không có ước lượng không chệch nào từ $n$ lần tung một đồng xu với xác suất ngửa $p \in (0, 1)$.
:::

::: exercise exr:unbi-exponential-of-mean {level=2}
Cho $X_1, \ldots, X_n$ độc lập có phân phối $N(\theta, 1)$. Tìm ước lượng không chệch tốt nhất của $e^\theta$. Chứng minh rằng phương sai của nó là $e^{2\theta}(e^{1/n} - 1)$, lớn hơn cận $\frac1n e^{2\theta}$ với mọi $n$. Từ @thm:unbi-hcr, ta có được một cận tốt hơn không?
:::

::: exercise exr:unbi-groups {level=2}
Mười món hàng bị lỗi một cách độc lập, mỗi món với xác suất $p$. Một phép thử cho cả nhóm chỉ cho biết liệu có ít nhất một món bị lỗi hay không. Tìm thông tin về $p$ trong số món bị lỗi và trong kết quả của phép thử. Tỉ lệ thông tin còn lại là bao nhiêu với $p = 0.01$ và $p = 0.2$?
:::

::: exercise exr:unbi-product {level=2}
Cho $X$ và $Y$ độc lập với các phân phối $N(\alpha, 1)$ và $N(\beta, 1)$. Tìm cận cho một ước lượng không chệch của $\alpha\beta$, và phương sai của ước lượng tốt nhất.
:::

::: exercise exr:unbi-equality-family {level=2}
Cho $\Theta$ là một khoảng mở và cho mô hình thỏa mãn các điều kiện thông tin với $I > 0$. Cho $T$ là một thống kê thực, không hầu chắc chắn bằng một hằng số, với $E_\theta T^2$ bị chặn ở gần mỗi $\theta$, và cho $T$ đạt cận @eq:unbi-cramer-rao tại mỗi $\theta \in \Theta$. Chứng minh rằng $p_\theta(x) = e^{a(\theta) T(x) - b(\theta)} p_{\theta_0}(x)$ với $\mu$-hầu mọi $x$.
:::

::: exercise exr:unbi-location {level=2}
Cho $f > 0$ là một mật độ khả vi liên tục trên $\mathbb{R}$ với $J = \int f'^2/f < \infty$. Chứng minh rằng các mật độ $f(x - \theta)$, $\theta \in \mathbb{R}$, thỏa mãn các điều kiện thông tin với $I(\theta) = J$. Tính $J$ cho phân phối logistic có hàm phân phối $\frac{1}{1 + e^{-x}}$.
:::

::: exercise exr:unbi-gini {level=2}
Tính phương sai của độ sai khác trung bình Gini cho $n$ giá trị độc lập có phân phối đều trên $(0, 1)$. Nó ước lượng đại lượng nào?
:::

::: exercise exr:unbi-same-information {level=3}
Cho mô hình thỏa mãn các điều kiện thông tin, và cho $T$ là một thống kê có $I_T(\theta) = I(\theta)$ với mọi $\theta$.

1. Cho $\Theta$ liên thông. Chứng minh rằng $T$ là đủ. Gợi ý: lấy tích phân của hàm điểm dọc theo một đường.
2. Tìm một mô hình với $\Theta = (0, 1) \cup (2, 3)$ và một $T$ như vậy mà không đủ.
:::

::: exercise exr:unbi-van-trees-vector {level=4 source=gilllevit1995}
Cho mô hình thỏa mãn các điều kiện thông tin trên $\Theta \subseteq \mathbb{R}^k$. Cho $w = u^2$ là một mật độ tiên nghiệm, trong đó $u \ge 0$ khả vi liên tục trên $\mathbb{R}^k$ và bằng $0$ bên ngoài một tập con compact của $\Theta$. Cho $\psi \colon \Theta \to \mathbb{R}$ khả vi liên tục. Đặt $J = 4 \int \nabla u \nabla u^{\mathsf T} \, d\theta$, $M = \int I w \, d\theta + J$ và $a = \int w \nabla \psi \, d\theta$. Chứng minh rằng $M$ khả nghịch, và rằng $\int E_\theta (T - \psi(\theta))^2 w(\theta) \, d\theta \ge a^{\mathsf T} M^{-1} a$ với mọi thống kê thực $T$.
:::

::: exercise exr:unbi-hcr-constant {level=3}
Đặt $B_n = \sup_{0 < u < 1} \frac{u^2}{(1 - u)^{-n} - 1}$. Chứng minh rằng $n^2 B_n \to \max_{x > 0} \frac{x^2}{e^x - 1} = 0.6476\ldots$, và rằng giá trị lớn nhất đạt tại nghiệm dương của $x = 2(1 - e^{-x})$.
:::

::: exercise exr:unbi-negative-chance {level=2 compute=true}
Dùng `NegativeChance` của `examples/P7/bounds`, lập bảng xác suất @eq:unbi-negative cho sáu lô, mỗi lô năm giá trị, theo $\sigma_A^2/\sigma^2$. Với tỉ số nào thì nó nhỏ hơn $0.05$? So sánh với mười lăm lô, mỗi lô hai giá trị.
:::

::: exercise exr:unbi-lean {level=2 lean=true}
Chứng minh trong Lean phần đại số của @thm:unbi-zero-covariance. Trong một không gian có tích vô hướng, cho $d$ trực giao với một không gian con $Z$. Khi đó không vectơ $d + u$ nào với $u \in Z$ ngắn hơn $d$. Một tên có ích là `norm_add_sq_real`.

```lean
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] (Z : Submodule ℝ H)
    (d : H) (hd : ∀ u ∈ Z, inner ℝ d u = 0) (u : H) (hu : u ∈ Z) :
    ‖d‖ ≤ ‖d + u‖ := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:unbi-score-projection để giải thích vì sao một tham số tỉ lệ chưa biết làm cho ước lượng của tham số hình dạng kém đi.
- **Thảo luận.** Một chương trình báo phương sai giữa các lô là $-12$. Bạn viết gì trong báo cáo?
- **Dự án.** Đo năm vật cùng loại, mỗi vật bốn lần. Ước lượng cả hai thành phần phương sai.
