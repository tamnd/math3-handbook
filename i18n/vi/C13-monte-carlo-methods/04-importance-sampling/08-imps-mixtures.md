---
title: "Hỗn hợp các phân phối đề xuất"
source: content/C13-monte-carlo-methods/04-importance-sampling/08-imps-mixtures.md
source_hash: "4f2e87b7"
translator: agent
reviewed_by: ""
---

Một phân phối đề xuất có thể tốt trong một vùng và thất bại trong một vùng khác. Mục này trộn các phân phối đề xuất theo hai cách. Một hỗn hợp phòng vệ thêm một phần nhỏ của chính $\pi$, nên các trọng số luôn bị chặn. Lấy mẫu quan trọng nhiều đề xuất rút từ nhiều phân phối đề xuất và cân mỗi điểm theo tất cả các phân phối đó.

## Hỗn hợp phòng vệ

Trong mục này, $\pi$ là một mật độ đã chuẩn hóa mà ta có thể lấy mẫu, như trong các bài toán biến cố hiếm của @sec:imps-tilting.

::: definition def:imps-defensive-mixture (Hỗn hợp phòng vệ) {lean="none: Mathlib has no name for this density"}
Cho $q$ là một phân phối đề xuất và $a \in (0, 1)$. **Hỗn hợp phòng vệ** (defensive mixture) là mật độ $q_a = a\pi + (1 - a) q$. Ta rút từ nó bằng cách rút từ $\pi$ với xác suất $a$, và rút từ $q$ trong trường hợp ngược lại.
:::

Trọng số là $w_a = \pi/q_a$, và $q_a > 0$ ở mọi nơi mà $\pi > 0$, bất kể $q$ là gì. Ý tưởng và cái tên này là của Hesterberg [@hesterberg1995].

```go file=examples/C13/impsamp/impsamp.go region=defensive
for range n {
    var x float64
    if r.Float64() < a {
        x = pi.Draw(r)
    } else {
        x = q.Draw(r)
    }
    p := pi.Pdf(x)
    acc.Add(p / (a*p + (1-a)*q.Pdf(x)) * f(x))
}
```

::: proposition prop:imps-defensive (Hỗn hợp phòng vệ chặn các trọng số) {lean="none: the bound is a pointwise inequality and MeasureTheory.integral_mono; the statement is not in Mathlib"}
Giả sử $\pi(f^2) < \infty$, và cho $\hat{\theta}_{n,a}$ là ước lượng của @def:imps-estimator với phân phối đề xuất $q_a$.

1. $w_a \le 1/a$, và $\operatorname{Var} \hat{\theta}_{n,a} \le \pi(f^2)/(an)$.
2. Nếu $q > 0$ ở mọi nơi mà $\pi > 0$, thì $\operatorname{Var} \hat{\theta}_{n,a} \le \mathbb{E}_q (wf)^2 / ((1 - a) n)$, với $w = \pi/q$.
:::

::: proof
1. $q_a \ge a\pi$, nên $w_a \le 1/a$ ở những nơi $\pi > 0$. Theo @eq:imps-variance, $n \operatorname{Var} \hat{\theta}_{n,a} \le \mathbb{E}_{q_a}(w_a f)^2 = \int w_a f^2 \pi \, d\lambda \le \pi(f^2)/a$.
2. $q_a \ge (1 - a) q$, nên $w_a \le w/(1 - a)$. Khi đó $\mathbb{E}_{q_a}(w_a f)^2 = \int w_a f^2 \pi \, d\lambda \le \frac{1}{1 - a} \int w f^2 \pi \, d\lambda = \frac{1}{1 - a} \mathbb{E}_q (wf)^2$.
:::

Vậy so với Monte Carlo thô, hỗn hợp tốn nhiều nhất là thừa số $1/a$, và so với riêng $q$, nó tốn nhiều nhất là thừa số $1/(1 - a)$. Nó không bao giờ có thể tệ hơn nhiều so với phương pháp tốt hơn trong hai phương pháp đó.

Đây là một phân phối đề xuất có đuôi quá nhẹ. Cho $\pi = \mathcal{N}(0, 1)$, $f(x) = x^2$, nên $\pi(f) = 1$ và $\pi(f^2) = 3$, và cho $q = \mathcal{N}(0, 0.4)$. Theo @exr:imps-normal-weights, $\mathbb{E}_q (wf)^2 = \infty$. Năm lần chạy với $n = 10^4$ và các hạt giống từ $(2026, 20)$ đến $(2026, 24)$ cho:

| hạt giống | chỉ $q$ | sai số chuẩn | $q_{0.1}$ | sai số chuẩn |
| --- | --- | --- | --- | --- |
| 20 | $1.7759$ | $0.7188$ | $1.0354$ | $0.0455$ |
| 21 | $1.0246$ | $0.0979$ | $1.0105$ | $0.0435$ |
| 22 | $1.0294$ | $0.1057$ | $1.0361$ | $0.0418$ |
| 23 | $0.8437$ | $0.0388$ | $0.9698$ | $0.0394$ |
| 24 | $0.8444$ | $0.0357$ | $1.0235$ | $0.0393$ |

Với riêng $q$, các lần chạy 23 và 24 nằm dưới 1 một khoảng bằng 4 sai số chuẩn đã báo cáo, và lần chạy 20 có một trọng số rất lớn. Đây là @pit:imps-small-error-bar: phần lớn các lần chạy bỏ lỡ các trọng số lớn hiếm gặp, và thanh sai số của chúng quá nhỏ. Với $a = 0.1$, phần 1 chặn độ lệch chuẩn bởi $\sqrt{3 \cdot 10/10^4} = 0.0548$. Giá trị chính xác của nó, tính bằng cầu phương, là $\sqrt{17.50312/10^4} = 0.04184$, và cả năm lần chạy đều nằm cách 1 không quá một sai số chuẩn. @fig:imps-mixture cho thấy hỗn hợp chặn các trọng số như thế nào.

::: figure fig:imps-mixture {fig=c13-imps-mixture width=1.0 panels=2}
Hỗn hợp phòng vệ với $\pi = \mathcal{N}(0, 1)$ và $q = \mathcal{N}(0, 0.4)$. (a) Các mật độ $\pi$ (nét đứt), $q$ (nét mảnh) và $q_{0.1}$ (nét đậm). (b) Các trọng số $\pi/q$ và $\pi/q_{0.1}$ trên thang lôgarit. Trọng số thứ nhất tăng như $e^{3x^2/4}$, còn trọng số thứ hai luôn nằm dưới đường chấm chấm $1/a = 10$.
:::

## Lấy mẫu quan trọng nhiều đề xuất

Cho $q_1, \ldots, q_J$ là các phân phối đề xuất. Với mỗi $j$, rút $n_j \ge 1$ điểm $X_{j1}, \ldots, X_{jn_j}$ từ $q_j$, với mọi lần rút đều độc lập.

::: definition def:imps-multiple-importance-sampling (Lấy mẫu quan trọng nhiều đề xuất) {lean="none: Mathlib has no name for this estimator"}
Cho $\beta_1, \ldots, \beta_J \ge 0$ là các hàm với $\sum_j \beta_j = 1$ ở mọi nơi mà $f\pi \ne 0$, và với $\beta_j = 0$ ở mọi nơi mà $q_j = 0$. Ước lượng **lấy mẫu quan trọng nhiều đề xuất** là

$$ \hat{\theta} = \sum_{j=1}^{J} \frac{1}{n_j} \sum_{k=1}^{n_j} \frac{\beta_j(X_{jk}) f(X_{jk}) \pi(X_{jk})}{q_j(X_{jk})} . $$

Cách chọn $\beta_j = n_j q_j / \sum_l n_l q_l$ là **quy tắc kinh nghiệm cân bằng** (balance heuristic).
:::

Hai điều kiện này nói rằng các phân phối đề xuất gộp lại phủ phân phối mục tiêu, và rằng mỗi phân phối đề xuất chỉ được hỏi về vùng mà nó ghé tới. Một phân phối đề xuất đơn lẻ không cần phủ $\pi$.

::: proposition prop:imps-mis-unbiased (Lấy mẫu quan trọng nhiều đề xuất không chệch) {lean="none: linearity is MeasureTheory.integral_finset_sum; the statement is not in Mathlib"}
Nếu $f\pi$ khả tích, thì $\mathbb{E} \hat{\theta} = \pi(f)$.
:::

::: proof
Các hàm $\beta_j f\pi/q_j$ bằng 0 ở những nơi $q_j = 0$, và $\lvert \beta_j f\pi \rvert \le \lvert f\pi \rvert$. Vậy với mỗi $j$ và $k$,

$$ \mathbb{E} \frac{\beta_j(X_{jk}) f(X_{jk}) \pi(X_{jk})}{q_j(X_{jk})} = \int_{\{q_j > 0\}} \beta_j f \pi \, d\lambda = \int \beta_j f \pi \, d\lambda . $$

Trung bình bên trong theo $k$ cũng có kỳ vọng này. Cộng lại theo $j$: $\mathbb{E} \hat{\theta} = \int \big( \sum_j \beta_j \big) f\pi \, d\lambda = \int f \pi \, d\lambda$, vì $\sum_j \beta_j = 1$ ở mọi nơi mà $f\pi \ne 0$.
:::

Với quy tắc kinh nghiệm cân bằng, mỗi lần rút cộng thêm $f\pi/\sum_l n_l q_l$, bất kể nó đến từ phân phối đề xuất nào:

```go file=examples/C13/impsamp/impsamp.go region=balance
for j, q := range qs {
    for range ns[j] {
        x := q.Draw(r)
        d := 0.0
        for k, qk := range qs {
            d += float64(ns[k]) * qk.Pdf(x)
        }
        sum += g(x) / d
    }
}
```

Ở đây $g = f\pi$. Đây là lấy mẫu quan trọng thông thường từ hỗn hợp $\sum_l (n_l/n) q_l$, với các số lượng mẫu cố định. Veach đã chứng minh rằng không có cách chọn $\beta_j$ nào khác tốt hơn nhiều.

::: theorem thm:imps-balance-heuristic (Cận của Veach cho quy tắc kinh nghiệm cân bằng) {lean="none: the theorem is not in Mathlib"}
Cho $\hat{\theta}$ dùng các hàm $\beta_j$ bất kỳ như trong @def:imps-multiple-importance-sampling, và cho $\hat{\theta}_{\mathrm{bal}}$ dùng quy tắc kinh nghiệm cân bằng, với cùng các $n_j$. Khi đó

$$ \operatorname{Var} \hat{\theta}_{\mathrm{bal}} \le \operatorname{Var} \hat{\theta} + \Big( \frac{1}{\min_j n_j} - \frac{1}{\sum_j n_j} \Big) \pi(f)^2 . $$
:::

Ta phát biểu định lý này mà không chứng minh [@veach1997, Theorem 9.2], [@veach1995]. Số hạng thêm vào không phụ thuộc vào các phân phối đề xuất. Nó ít ảnh hưởng khi phương sai tương đối $\operatorname{Var} \hat{\theta}/\pi(f)^2$ lớn so với $1/\min_j n_j$, và đó là trường hợp của một tích phân khó. Với $\pi(f) = \int x^2 \varphi(x) \, dx = 1$, với hai phân phối đề xuất $\mathcal{N}(\mp 1.5, 1)$ và 20 lần rút cho mỗi phân phối, $10^4$ lần chạy với các hạt giống $(2026, 1000 + s)$ cho trung bình $0.99925 \pm 0.00069$ và độ lệch chuẩn $0.0686$ cho mỗi lần chạy. Một phân phối đề xuất đơn lẻ với 40 lần rút có phương sai chính xác $203.5793/40$ và độ lệch chuẩn $2.2560$, vì nó chỉ phủ tốt một trong hai bướu của $x^2 \varphi(x)$.

::: check chk:imps-mixtures

1. Vì sao hỗn hợp phòng vệ không thể giúp ích khi ta chỉ biết $\pi$ sai khác một hằng số và không thể lấy mẫu từ $\pi$?
2. Chỉ ra rằng quy tắc kinh nghiệm cân bằng thỏa hai điều kiện của @def:imps-multiple-importance-sampling.
3. Với $J = 1$, ước lượng lấy mẫu quan trọng nhiều đề xuất là gì, và @thm:imps-balance-heuristic nói gì?
:::
