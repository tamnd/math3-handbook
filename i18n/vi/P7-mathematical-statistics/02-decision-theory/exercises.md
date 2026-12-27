---
title: "Bài tập"
source: content/P7-mathematical-statistics/02-decision-theory/exercises.md
source_hash: "676ecd71"
translator: agent
reviewed_by: ""
---

::: exercise exr:dcsn-half {level=1}
Tính rủi ro của ước lượng hằng $\frac12$ của một tỉ lệ $p$ với tổn thất bình phương. Với $p$ nào thì nó nhỏ hơn rủi ro của $X/n$?
:::

::: exercise exr:dcsn-weighted {level=1}
Cho $X$ có phân phối nhị thức với $n$ phép thử và xác suất $p \in (0, 1)$, cho $A = [0, 1]$, và cho tổn thất là $\frac{(p - a)^2}{p(1 - p)}$. Chứng minh rằng $X/n$ là quy tắc Bayes đối với tiên nghiệm đều. Xét riêng $X = 0$ và $X = n$.
:::

::: exercise exr:dcsn-plus-one {level=1}
Cho $X$ có phân phối $N(\theta, 1)$. Tìm một quy tắc tốt hơn hẳn $X + 1$ với tổn thất bình phương, và so sánh các rủi ro.
:::

::: exercise exr:dcsn-risk-set {level=1}
Vẽ tập rủi ro cho hai phân phối $(\frac12, \frac12, 0)$ và $(0, \frac12, \frac12)$ trên ba điểm với tổn thất $0$ hoặc $1$. Tìm giá trị, một quy tắc minimax và một tiên nghiệm bất lợi nhất.
:::

::: exercise exr:dcsn-weighted-minimax {level=2}
Chứng minh rằng $X/n$ là minimax trong @exr:dcsn-weighted.
:::

::: exercise exr:dcsn-constant-risk {level=2}
Chứng minh rằng một quy tắc chấp nhận được có rủi ro hằng hữu hạn là minimax.
:::

::: exercise exr:dcsn-uniform-prior {level=2}
Tính các rủi ro Bayes của $X/n$ và của quy tắc minimax $\delta_n$ với tổn thất bình phương và tiên nghiệm đều của $p$. Chứng minh rằng $X/n$ có rủi ro Bayes nhỏ hơn khi và chỉ khi $n \ge 20$. Quy tắc nào tốt nhất đối với tiên nghiệm này?
:::

::: exercise exr:dcsn-linex {level=2}
Cho $X$ có phân phối $N(\theta, 1)$, và cho tổn thất là $e^{a - \theta} - (a - \theta) - 1$. Chứng minh rằng $X - \frac12$ là quy tắc Bayes suy rộng đối với độ đo Lebesgue, với rủi ro $0.5$. Tính rủi ro của $X$. Quy tắc $X$ có chấp nhận được không?
:::

::: exercise exr:dcsn-affine {level=2}
Cho $X$ có phân phối $N(\theta, 1)$. Chứng minh rằng $aX + b$ không chấp nhận được với tổn thất bình phương nếu $a > 1$ hoặc $a < 0$. Với $a < 0$, hãy so sánh với một hằng số.
:::

::: exercise exr:dcsn-quantile {level=2}
Cho $0 < \alpha < 1$, và cho tổn thất với một tham số thực là $\alpha (\theta - a)$ khi $\theta \ge a$ và $(1 - \alpha)(a - \theta)$ khi $\theta < a$. Chứng minh rằng mỗi $\alpha$-phân vị của phân phối hậu nghiệm làm tổn thất hậu nghiệm nhỏ nhất, nếu phân phối này có trung bình.
:::

::: exercise exr:dcsn-common-mean {level=3}
Cho $X$ có phân phối $N(\theta, \mathbf{1}_d)$ với $d \ge 4$, gọi $\bar X$ là trung bình của các tọa độ, và đặt $Y = X - \bar X \mathbf{1}$. Chứng minh rằng $\bar X \mathbf{1} + \big( 1 - \frac{d - 3}{\lvert Y \rvert^2} \big) Y$ có rủi ro $d - (d - 3)^2 E_\theta \lvert Y \rvert^{-2} < d$. Gợi ý: quay $\mathbf{1}$ về một trục.
:::

::: exercise exr:dcsn-exponential {level=3}
Cho $X_i = \theta + \varepsilon_i$ với các $\varepsilon_i$ độc lập có mật độ $e^{-t}$, $t > 0$. Tìm ước lượng Pitman và rủi ro của nó. So sánh với $\bar X - 1$.
:::

::: exercise exr:dcsn-not-closed {level=3}
Tìm một bài toán quyết định có hai tham số, không có quy tắc minimax và không có quy tắc chấp nhận được. Gợi ý: cho tập các hành động là $(0, 1]$, và cho dữ liệu không nói lên điều gì.
:::

::: exercise exr:dcsn-plane {level=4 source=brown1971a}
Cho $X$ có phân phối $N(\theta, \mathbf{1}_2)$ với $\theta \in \mathbb{R}^2$. Dùng @thm:dcsn-blyth để chứng minh rằng $X$ chấp nhận được với tổn thất bình phương.

1. Cho $\pi$ có mật độ $h^2$, trong đó $h \ge 0$ là Lipschitz và bằng $0$ bên ngoài một hình tròn, và đặt $m(x) = \int \varphi(x - \theta) h(\theta)^2 \, d\theta$, với $\varphi$ là mật độ của $N(0, \mathbf{1}_2)$. Chứng minh rằng $r(\pi, X) - r(\pi) = \int \lvert \nabla m \rvert^2/m \, dx \le 4 \int \lvert \nabla h \rvert^2 \, d\theta$.
2. Dùng $h_j(\theta) = 1$ với $\lvert \theta \rvert \le 1$, $1 - \frac{\ln \lvert \theta \rvert}{\ln j}$ với $1 \le \lvert \theta \rvert \le j$, và $0$ ở những nơi khác.
:::

::: exercise exr:dcsn-three-points {level=2 compute=true}
Cho $X$ có phân phối $N(\theta, 1)$ với $\lvert \theta \rvert \le 1.5$. Dùng gói `examples/P7/risk`, tìm một tiên nghiệm có khối lượng $w$ tại $0$ và $\frac{1 - w}{2}$ tại $\pm 1.5$ mà quy tắc Bayes của nó có rủi ro bằng nhau tại $0$ và $1.5$. Kiểm tra trên một lưới rằng rủi ro không nơi nào lớn hơn. Ta suy ra điều gì?
:::

::: exercise exr:dcsn-lean {level=2 lean=true}
Chứng minh trong Lean rằng một quy tắc Bayes có rủi ro hằng là minimax, với $\Theta$ hữu hạn. Ở đây `R t d` là rủi ro của quy tắc `d` tại `t`, và `p` là tiên nghiệm. Các tên hữu ích là `le_ciSup` và `Finset.sum_le_sum`.

```lean
example {Θ D : Type*} [Fintype Θ] [Nonempty Θ] (R : Θ → D → ℝ) (p : Θ → ℝ)
    (hp : ∀ t, 0 ≤ p t) (hsum : ∑ t, p t = 1) (d : D) (c : ℝ) (hc : ∀ t, R t d = c)
    (hd : ∀ e, ∑ t, p t * R t d ≤ ∑ t, p t * R t e) (e : D) :
    ⨆ t, R t d ≤ ⨆ t, R t e := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:dcsn-risk-set để giải thích vì sao một quy tắc minimax có thể cần đến một lần rút ngẫu nhiên.
- **Thảo luận.** Một bệnh viện có $20$ khoa và một tỉ lệ sai sót cho mỗi khoa. Ai được lợi và ai có thể bị thiệt nếu các tỉ lệ được co lại về trung bình chung?
- **Dự án.** Lấy kết quả của các đội trong một giải đấu sau năm trận. Co chúng lại như trong @ex:dcsn-players, và so sánh với kết quả cuối mùa giải.
