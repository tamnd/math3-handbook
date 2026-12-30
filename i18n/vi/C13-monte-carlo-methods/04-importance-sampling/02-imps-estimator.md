---
title: "Ước lượng"
source: content/C13-monte-carlo-methods/04-importance-sampling/02-imps-estimator.md
source_hash: "9d6da80b"
translator: agent
reviewed_by: ""
---

@sec:imps-opening đã rút từ một phân phối và hiệu chỉnh bằng một tỉ số của các mật độ. Mục này phát biểu phương pháp một cách tổng quát, chứng minh rằng nó không chệch, tính phương sai của nó, và tìm phân phối đề xuất có phương sai nhỏ nhất.

Trong cả chương, $\pi$ và $q$ là các mật độ xác suất trên một không gian đo được $E$ đối với một độ đo tham chiếu $\lambda$; đó là độ đo Lebesgue trên $\mathbb{R}^d$ nếu ta không nói khác. Hàm $f$ đo được với $\pi(\lvert f \rvert) = \int \lvert f \rvert \pi \, d\lambda < \infty$, và $\theta = \pi(f)$. Ta gọi $\pi$ là mật độ mục tiêu và $q$ là mật độ đề xuất.

## Trọng số và ước lượng

::: definition def:imps-importance-weight (Trọng số quan trọng) {lean="none: on the set q > 0 the weight is a version of MeasureTheory.Measure.rnDeriv; Mathlib has no name for importance sampling"}
**Trọng số quan trọng** của $\pi$ đối với $q$ là hàm $w(x) = \pi(x)/q(x)$ tại những nơi $q(x) > 0$, và $w(x) = 0$ tại những nơi $q(x) = 0$.
:::

Khi $q > 0$ ở mọi nơi mà $\pi > 0$, phân phối mục tiêu có mật độ $w$ đối với phân phối đề xuất: $w$ là [[radon-nikodym-derivative|đạo hàm Radon-Nikodym]] $d\pi/dq$ (@thm:radn-radon-nikodym). Giá trị của $w$ tại những nơi $q = 0$ không ảnh hưởng gì, vì phân phối đề xuất không bao giờ rút những điểm như vậy.

::: definition def:imps-estimator (Ước lượng lấy mẫu quan trọng) {lean="none: Mathlib has no name for this estimator"}
Cho $X_1, X_2, \dots$ độc lập với mật độ $q$. **Ước lượng lấy mẫu quan trọng** của $\theta = \pi(f)$ từ $n$ mẫu là

$$ \hat{\theta}_n = \frac{1}{n} \sum_{i=1}^{n} w(X_i) f(X_i) . $$
:::

Trong chương trình, vòng lặp có ba dòng. Ở đây `draw` trả về một mẫu từ $q$, còn `acc` giữ trung bình và phương sai của các số hạng bằng công thức truy hồi Welford của @sec:mcin-sequential.

```go file=examples/C13/impsamp/impsamp.go region=plain
for range n {
    x := draw()
    acc.Add(w(x) * f(x))
}
```

P1 đã gặp ước lượng này trong @exr:sim-importance. Mệnh đề tiếp theo cho điều kiện đối với $q$ và phương sai.

::: proposition prop:imps-unbiased (Ước lượng không chệch) {lean="none: the change of measure is MeasureTheory.integral_toReal_rnDeriv_mul; the estimator is not in Mathlib"}
Giả sử $q(x) > 0$ với $\lambda$-hầu hết mọi $x$ có $f(x)\pi(x) \ne 0$.

1. $\mathbb{E}[w(X_1) f(X_1)] = \theta$. Vậy $\hat{\theta}_n$ không chệch, và $\hat{\theta}_n \to \theta$ hầu chắc chắn.
2. Nếu $\int_{\{q > 0\}} f^2 \pi^2/q \, d\lambda < \infty$, thì

   $$ \operatorname{Var} \hat{\theta}_n = \frac{\sigma_q^2}{n} , \qquad \sigma_q^2 = \int_{\{q > 0\}} \frac{f^2 \pi^2}{q} \, d\lambda - \theta^2 . $$ {#eq:imps-variance}
:::

::: proof
Đặt $Y_i = w(X_i) f(X_i)$. Các $Y_i$ độc lập và có cùng một phân phối, vì mỗi $Y_i$ là cùng một hàm của một $X_i$.

1. Đặt $N = \{q > 0\}$. Mật độ của $X_1$ là $q$, nên

   $$ \mathbb{E} \lvert Y_1 \rvert = \int_N \frac{\pi}{q} \lvert f \rvert q \, d\lambda = \int_N \lvert f \rvert \pi \, d\lambda \le \pi(\lvert f \rvert) < \infty . $$

   Cùng phép tính đó, khi bỏ các dấu giá trị tuyệt đối, cho $\mathbb{E} Y_1 = \int_N f \pi \, d\lambda$. Theo giả thiết, $f\pi = 0$ hầu khắp nơi trên phần bù của $N$, nên tích phân này bằng $\int f \pi \, d\lambda = \theta$. Theo tính tuyến tính, $\mathbb{E} \hat{\theta}_n = \theta$. Luật mạnh số lớn (@prop:mcin-consistency, phần 1, cho phân phối $q$ và hàm $wf$) cho $\hat{\theta}_n \to \theta$ hầu chắc chắn.
2. Bây giờ $\mathbb{E} Y_1^2 = \int_N (\pi/q)^2 f^2 q \, d\lambda = \int_N f^2 \pi^2/q \, d\lambda < \infty$. Vậy $\operatorname{Var} Y_1 = \mathbb{E} Y_1^2 - \theta^2 = \sigma_q^2$, và phần 2 của @prop:mcin-consistency cho $\operatorname{Var} \hat{\theta}_n = \sigma_q^2/n$.
:::

Ước lượng thô là trường hợp $q = \pi$, với $w = 1$ và $\sigma_q^2 = \sigma^2$. Phương sai @eq:imps-variance có thể nhỏ hơn $\sigma^2$, như trong @sec:imps-opening, hoặc lớn hơn, hoặc vô hạn. Tích phân $\int f^2 \pi^2/q \, d\lambda$ chỉ hữu hạn khi $q$ không giảm nhanh hơn $\lvert f \rvert \pi$ quá nhiều. Vậy ở những nơi $f$ không nhỏ, một phân phối đề xuất cần có đuôi ít nhất cũng nặng như đuôi của phân phối mục tiêu. @fig:imps-weights cho thấy hai trường hợp với phân phối mục tiêu $\mathcal{N}(0, 1)$.

::: figure fig:imps-weights {fig=c13-imps-weights width=0.85}
Trọng số $w = \pi/q$ với phân phối mục tiêu $\pi = \mathcal{N}(0, 1)$, trên thang lôgarit. Với phân phối đề xuất $q = \mathcal{N}(0, 2)$, trọng số là $\sqrt{2}\, e^{-x^2/4} \le \sqrt{2}$. Với phân phối đề xuất $q = \mathcal{N}(0, 0.4)$, trọng số là $\sqrt{0.4}\, e^{3x^2/4}$, và nó tăng không bị chặn ở các đuôi. Đường nét đứt là $w = 1$.
:::

::: pitfall pit:imps-support (Một phân phối đề xuất bỏ sót một phần của giá)
Nếu $q = 0$ trên một tập mà trên đó $f\pi \ne 0$, ước lượng vẫn hội tụ, nhưng tới $\int_{\{q > 0\}} f\pi \, d\lambda$. Không mẫu nào cho thấy sai số này, vì không mẫu nào rơi vào tập bị bỏ sót. Hãy kiểm tra giá của $q$ bằng phân tích, chứ không bằng một lần chạy.
:::

## Phân phối đề xuất tốt nhất

$q$ nào làm cho $\sigma_q^2$ nhỏ nhất? Câu trả lời suy ra từ bất đẳng thức Cauchy-Schwarz.

::: proposition prop:imps-zero-variance (Mật độ quan trọng tối ưu) {lean="none: not in Mathlib; the Cauchy-Schwarz step is the case p = q = 2 of ENNReal.lintegral_mul_le_Lp_mul_Lq"}
Giả sử $\pi(\lvert f \rvert) > 0$, và $q$ thỏa giả thiết của @prop:imps-unbiased. Khi đó

$$ \int_{\{q > 0\}} \frac{f^2 \pi^2}{q} \, d\lambda \ge \big( \pi(\lvert f \rvert) \big)^2 , $$

và dấu bằng xảy ra với mật độ $q^*(x) = \lvert f(x) \rvert \pi(x)/\pi(\lvert f \rvert)$. Vậy phương sai nhỏ nhất của một số hạng là $\sigma_{q^*}^2 = (\pi(\lvert f \rvert))^2 - \theta^2$. Nó bằng $0$ khi $f \ge 0$.
:::

::: proof
Đặt $N = \{q > 0\}$. Theo giả thiết, $\lvert f \rvert \pi = 0$ hầu khắp nơi ngoài $N$. Theo bất đẳng thức Cauchy-Schwarz,

$$ \pi(\lvert f \rvert) = \int_N \frac{\lvert f \rvert \pi}{\sqrt{q}} \sqrt{q} \, d\lambda \le \Big( \int_N \frac{f^2 \pi^2}{q} \, d\lambda \Big)^{1/2} \Big( \int_N q \, d\lambda \Big)^{1/2} . $$

Thừa số cuối không quá 1, và bình phương hai vế cho bất đẳng thức. Mật độ $q^*$ dương đúng tại những nơi $f\pi \ne 0$, nên nó thỏa giả thiết. Trên $\{q^* > 0\}$, $f^2\pi^2/q^* = \lvert f \rvert \pi \cdot \pi(\lvert f \rvert)$, và tích phân của nó là $(\pi(\lvert f \rvert))^2$. Trừ đi $\theta^2$ để được $\sigma_{q^*}^2$. Nếu $f \ge 0$, thì $\pi(\lvert f \rvert) = \theta$ và $\sigma_{q^*}^2 = 0$.
:::

Ta gọi $q^*$ là **mật độ quan trọng tối ưu**. Với $f \ge 0$, mọi số hạng $w(X_i) f(X_i) = \pi(f)$ đều là cùng một số, nên một mẫu đã cho đáp số chính xác. Nhưng $q^*$ chứa đại lượng chưa biết $\pi(\lvert f \rvert)$ trong hằng số của nó, nên ta không thể dùng nó. Mệnh đề là một chỉ dẫn: một phân phối đề xuất tốt xấp xỉ tỉ lệ với $\lvert f \rvert \pi$.

## Lại là đuôi tại 5

Với $p = \mathbb{P}(Z > 5)$, ta có $f = \mathbf{1}_{(5, \infty)}$, và $q^*$ là mật độ chuẩn với điều kiện nằm trong đuôi, $\varphi(x)\mathbf{1}\{x > 5\}/p$. Kỳ vọng của nó là $\varphi(5)/p = 5.186504$. Vậy $q^*$ nằm cao hơn 5 một chút, và tại khoảng cách $t$ phía trên 5, mật độ của nó giảm theo thừa số $e^{-5t - t^2/2}$. Phân phối đề xuất chuẩn $\mathcal{N}(\mu, 1)$ lãng phí các lần rút dưới 5. Phép dịch tốt nhất là $\mu = 5.097184$ (@exr:imps-best-shift). Với phép dịch này, phương sai của một số hạng chia cho $p^2$ là $5.6455$, chỉ tốt hơn một chút so với $5.6773$ tại $\mu = 5$.

Một phân phối đề xuất mũ trên $(5, \infty)$ gần $q^*$ hơn. Đặt $q_\kappa(x) = \kappa e^{-\kappa(x - 5)}$ với $x > 5$, với cường độ $\kappa > 0$. Mọi lần rút đều rơi vào đuôi, và mômen bậc hai của một số hạng là

$$ \int_5^\infty \frac{\varphi(x)^2}{q_\kappa(x)} \, dx = \frac{e^{\kappa^2/4 - 5\kappa}}{2\pi\kappa} \int_5^\infty e^{-(x - \kappa/2)^2} \, dx = \frac{e^{\kappa^2/4 - 5\kappa} \operatorname{erfc}(5 - \kappa/2)}{4 \kappa \sqrt{\pi}} , $$

trong đó bước thứ nhất biến đổi về dạng bình phương. Chương trình tính giá trị của công thức này.

| $\kappa$ | $4$ | $5$ | $5.2$ | $5.3535$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| phương sai của một số hạng chia cho $p^2$ | $0.066818$ | $0.005097$ | $0.001705$ | $0.000923$ | $0.014744$ |

Cường độ tốt nhất là $\kappa = 5.3535$. Ngay cả $\kappa = 5$ cũng cần ít lần rút hơn khoảng $1100$ lần so với phân phối chuẩn dịch chuyển. Với $\kappa = 5$, $n = 10^4$ và hạt giống $(2026, 5)$, chương trình tìm được $2.868198 \cdot 10^{-7}$ với sai số chuẩn $1.997 \cdot 10^{-10}$. Sai số bằng $0.84$ sai số chuẩn, và sai số chuẩn tương đối là $0.0007$.

::: check chk:imps-estimator

1. Cho $\pi$ là phân phối đều trên $[0, 1]$ và $q(x) = 2x$. @prop:imps-unbiased áp dụng được cho những $f$ nào? $\sigma_q^2$ có hữu hạn với $f = 1$ không?
2. $q^*$ là gì khi $f(x) = x$ và $\pi = \mathcal{N}(0, 1)$? $\sigma_{q^*}^2$ bằng bao nhiêu?
3. Vì sao phân phối đề xuất mũ với $\kappa = 5$ thắng phân phối đề xuất chuẩn $\mathcal{N}(5, 1)$?
:::
