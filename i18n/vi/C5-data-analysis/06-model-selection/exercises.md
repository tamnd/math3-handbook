---
title: "Bài tập"
source: content/C5-data-analysis/06-model-selection/exercises.md
source_hash: "3a322632"
translator: agent
reviewed_by: ""
---

::: exercise exr:msel-mean-model {level=1}
Một mô hình dự đoán mọi biến đáp ứng bằng trung bình $\bar y$ của $n$ biến đáp ứng huấn luyện. Hãy chứng minh rằng sai số huấn luyện của nó là $\frac{n-1}{n} s^2$, trong đó $s^2$ là phương sai mẫu. Nếu các biến đáp ứng độc lập với trung bình $\mu$ và phương sai $\tau^2$, hãy chứng minh rằng sai số kiểm tra kỳ vọng của nó là $\tau^2 (1 + 1/n)$.
:::

::: exercise exr:msel-df-ls {level=1}
Cho $X$ là một ma trận cỡ $n \times p$ có hạng $p$, và cho $H = X(X^{\mathsf T} X)^{-1} X^{\mathsf T}$. Hãy chứng minh rằng $\operatorname{tr} H = p$, nên bình phương tối thiểu với $p$ cột có $p$ bậc tự do. Độ lạc quan của @prop:msel-smoother-optimism bằng bao nhiêu với $p = 3$, $n = 50$ và $\sigma^2 = 20$?
:::

::: exercise exr:msel-left-out {level=1}
Hãy tìm xác suất để một hàng cho trước bị bỏ ra khỏi một mẫu bootstrap cỡ $n$. Hãy tính nó với $n = 50$, và cho số kỳ vọng các xe trong 50 xe huấn luyện mà một mẫu bootstrap của chúng bỏ ra.
:::

::: exercise exr:msel-bias-variance-random {level=2}
Hãy chứng minh @thm:msel-bias-variance cho một điểm ngẫu nhiên. Cho $X^0$ độc lập với dữ liệu huấn luyện và với $\varepsilon^0$, và cho $Y^0 = f(X^0) + \varepsilon^0$. Hãy chứng minh rằng sai số kiểm tra kỳ vọng là $\sigma^2 + E\big[b(X^0)^2\big] + E\big[v(X^0)\big]$, trong đó $b(x)$ và $v(x)$ là độ chệch và phương sai của $\hat f(x)$. Đây là trung bình trên 201 điểm của @fig:msel-bias-variance khi $X^0$ phân phối đều trên các điểm đó.
:::

::: exercise exr:msel-knn-weights {level=2}
Hãy mở rộng @prop:msel-knn-bias-variance cho phép khớp có trọng số $\hat f(x_0) = \sum_{j \in N_k(x_0)} w_j y_j$ với các trọng số cố định $w_j \ge 0$ có tổng bằng 1. Hãy chứng minh rằng phương sai của nó là $\sigma^2 \sum_j w_j^2$, và rằng trong mọi bộ trọng số như vậy, phương sai nhỏ nhất khi $w_j = 1/k$.
:::

::: exercise exr:msel-correlated {level=2}
Hãy chứng minh @prop:msel-smoother-optimism khi nhiễu có ma trận hiệp phương sai $\Sigma$ thay cho $\sigma^2 I$. Hãy chứng minh rằng $\omega = 2 \operatorname{tr}(S\Sigma)/n$. Điều này cho kết quả gì với các hàng lặp lại, khi hai hàng có chung một nhiễu?
:::

::: exercise exr:msel-distinct-once {level=2}
Bài tập này mở rộng @prop:msel-bootstrap-distinct.

1. Hãy chứng minh rằng một hàng cho trước xuất hiện đúng một lần trong một mẫu bootstrap cỡ $n$ với xác suất $(1 - 1/n)^{n-1}$, và rằng xác suất này tiến tới $1/e$.
2. Hãy chứng minh rằng $(1 - 1/n)^n$ tăng theo $n$, nên xác suất của @prop:msel-bootstrap-distinct giảm dần về 0.632. Hãy dùng bất đẳng thức giữa trung bình cộng và trung bình nhân cho $n + 1$ số $1, 1 - 1/n, \dots, 1 - 1/n$.
:::

::: exercise exr:msel-gcv-ls {level=2}
Hãy chứng minh rằng với bình phương tối thiểu có $p$ cột, $\operatorname{GCV} = \frac{\operatorname{RSS}/n}{(1 - p/n)^2}$. Khi $p/n$ nhỏ, hãy so sánh nó với $C_p$ của @eq:msel-cp, với $\hat\sigma^2 = \operatorname{RSS}/n$.
:::

::: exercise exr:msel-knn-shortcut {level=2}
Cho phép khớp k láng giềng gần nhất tại điểm thiết kế $x_i$ dùng chính $x_i$ và $k - 1$ điểm khác gần nhất của nó, không có trường hợp bằng nhau. Hãy chứng minh rằng $S_{ii} = 1/k$, và rằng $(y_i - \hat y_i)/(1 - S_{ii})$ bằng $y_i - m_i$, trong đó $m_i$ là trung bình của các biến đáp ứng tại $k - 1$ điểm khác gần nhất. Vậy lối tắt cho phần dư bỏ một của $(k-1)$ láng giềng gần nhất, chứ không phải của $k$ láng giềng gần nhất. Phép kiểm thử `TestLOOShortcut` kiểm tra điều này với $k = 5$ trên 50 điểm mô phỏng.
:::

::: exercise exr:msel-lean {level=2 lean=true}
Hãy chứng minh trong Lean, với Mathlib, đồng nhất thức trong chứng minh của @thm:msel-bias-variance.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

example (y c m : ℝ) :
    (y - c) ^ 2 = (y - m) ^ 2 + 2 * (y - m) * (m - c) + (m - c) ^ 2 := by
  sorry
```
:::

::: lean exr:msel-lean
:::

::: exercise exr:msel-ridge-cv {level=2 compute=true}
Với hồi quy ridge trên 1199 mẫu rượu vang huấn luyện với các trọng số $\lambda = 10^{k/20}$, $k = -40, \dots, 120$, và hệ số chặn không bị phạt, hãy tính ba ước lượng. Đó là sai số kiểm định chéo 10 phần với các phần của hạt giống 6, trong đó mỗi phần chuẩn hóa bằng chính các hàng huấn luyện của nó, sai số bỏ một theo @alg:msel-loocv-smoother, và GCV. Mỗi ước lượng chọn trọng số nào, với $\operatorname{df}(\lambda)$ bằng bao nhiêu, và sai số kiểm tra của ba lựa chọn là bao nhiêu?
:::

::: exercise exr:msel-cars-folds {level=2 compute=true}
Hãy lặp lại kiểm định chéo 10 phần của các đa thức bậc 1 đến 12 trên 50 xe huấn luyện với các hạt giống chia phần từ 1 đến 10. Mỗi hạt giống chọn bậc nào? Điều này nói gì về năm xe mỗi phần?
:::

::: exercise exr:msel-stein {level=3}
Cho $y = \mu + \varepsilon$ với $\varepsilon \sim N(0, \sigma^2 I)$, và cho $\hat y = g(y)$, trong đó mỗi $g_i$ khả vi với các đạo hàm riêng bị chặn.

1. Hãy chứng minh bổ đề Stein dưới dạng $\operatorname{Cov}(\hat y_i, y_i) = \sigma^2 E\big[\partial g_i / \partial y_i\big]$, bằng tích phân từng phần theo $y_i$.
2. Từ @thm:msel-optimism hãy suy ra rằng số bậc tự do của $g$ là $E \sum_i \partial g_i / \partial y_i$.
3. Cho $g_i(y) = S_\lambda(y_i)$ là phép ngưỡng mềm, tức lasso với $X = I$. Hãy chứng minh rằng số bậc tự do của nó là số kỳ vọng các hệ số khác không. Phép ngưỡng mềm không khả vi tại $\pm\lambda$, nhưng nó liên tục Lipschitz, và bổ đề mở rộng được cho nó.
:::

::: exercise exr:msel-cp-sigma {level=3}
Bài tập này nói về $\hat\sigma^2$ của @thm:msel-cp-unbiased.

1. Cho mô hình lớn nhất có $p$ cột, và cho $\mathbf f$ nằm trong không gian cột của nó. Hãy chứng minh rằng $\hat\sigma^2 = \operatorname{RSS}/(n - p)$ của mô hình lớn nhất có trung bình $\sigma^2$, nên $C_p$ của mỗi bộ làm trơn tuyến tính nhỏ hơn là không chệch.
2. Nếu $\mathbf f$ không nằm trong không gian cột đó, hãy chứng minh rằng $E\hat\sigma^2 > \sigma^2$. Khi đó $C_p$ sai lệch theo hướng nào, và nó ưu tiên các mô hình nhỏ hơn hay lớn hơn?
:::

::: exercise exr:msel-sherman-morrison {level=3}
Hãy chứng minh @thm:msel-smoother-loocv theo cách thứ hai. Hãy dùng công thức Sherman-Morrison $(A - x x^{\mathsf T})^{-1} = A^{-1} + \frac{A^{-1} x x^{\mathsf T} A^{-1}}{1 - x^{\mathsf T} A^{-1} x}$ để viết $\hat b_{-i} = A_{-i}^{-1}(X^{\mathsf T} y - y_i x_i)$ theo $\hat b$, và tính $y_i - x_i^{\mathsf T} \hat b_{-i}$.
:::

::: exercise exr:msel-gcv-rotation {level=3}
Cho $S$ là một ma trận làm trơn đối xứng với $S = U D U^{\mathsf T}$, $U$ trực giao. Cho $F$ là ma trận Fourier unita cỡ $n \times n$, với các phần tử $F_{jk} = e^{2\pi \mathrm{i} jk/n}/\sqrt n$ với $j, k = 0, \dots, n-1$, và cho $W = F U^{\mathsf T}$.

1. Hãy chứng minh rằng $\tilde S = W S W^{*} = F D F^{*}$ là một ma trận tuần hoàn, nên mọi phần tử đường chéo của nó bằng $\operatorname{tr}(S)/n$.
2. Cho $\tilde y = W y$. Hãy chứng minh rằng $\lVert \tilde y - \tilde S \tilde y \rVert = \lVert y - S y \rVert$.
3. Hãy áp dụng lối tắt @eq:msel-loocv-shortcut cho $\tilde y$ và $\tilde S$, với $\lvert \cdot \rvert^2$ thay cho bình phương, và chứng minh rằng kết quả là GCV [@golub1979].
:::

::: exercise exr:msel-aic {level=4 source=akaike1974}
Hãy hoàn thành phác thảo sau @thm:msel-aic, như Akaike đã làm.

1. Với $\hat\theta - \theta_0 \approx (nI)^{-1} \nabla\ell(\theta_0)$, hãy chứng minh rằng $-2\ell(\theta_0) + 2\ell(\hat\theta) \approx n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$.
2. Hãy chứng minh rằng $T(\hat\theta) - T(\theta_0) \approx n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$, dùng việc gradient của $T$ triệt tiêu tại $\theta_0$ và ma trận Hessian của nó là $2nI$.
3. Hãy dùng phân phối giới hạn trong dạng nhiều tham số của @thm:mle-asymptotic-normal ở @sec:mle-asymptotic để chứng minh rằng cả hai hiệu đều hội tụ theo phân phối tới $\chi^2_p$. Hãy kết luận bằng giả thiết về các trung bình trong @thm:msel-aic.
4. Khi $g$ không thuộc họ phân phối, hãy chứng minh rằng số hạng phạt trở thành $2\operatorname{tr}(J^{-1} K)$, với $J$ là ma trận Hessian trung bình và $K$ là ma trận hiệp phương sai của hàm điểm của một quan sát tại $\theta$ tốt nhất.
:::

::: exercise exr:msel-ambroise {level=4 source=ambroise2002}
Ambroise và McLachlan đã nghiên cứu dữ liệu biểu hiện gen với vài chục mẫu mô và hàng nghìn gen, trong đó các gen được chọn cho một bộ phân loại.

1. Với @fig:msel-pitfall, hãy giải thích vì sao sai số của một quy tắc được ước lượng sau khi chọn trên mọi mẫu mô có thể gần 0 ngay cả khi các nhãn độc lập với các gen.
2. Họ đề xuất hai cách khắc phục: chọn bên trong mỗi phần của kiểm định chéo, và bootstrap .632+ trong bài báo năm 1997 của Efron và Tibshirani [@efron1997], với việc chọn bên trong mỗi mẫu bootstrap. Hãy mô tả cả hai dưới dạng thuật toán, và nói rõ mỗi bước được phép dùng những hàng nào.
3. Hãy chứng minh rằng với dữ liệu không có tín hiệu và hai lớp cân bằng, tỉ lệ sai kỳ vọng của mọi quy tắc trên một hàng để riêng là 1/2, bất kể quy tắc đã làm gì với các hàng khác.
:::

## Cùng trao đổi

- Tập kiểm tra và kiểm định chéo đều chọn bậc 2 cho các xe, còn AIC chọn bậc 7. Bạn sẽ báo cáo lựa chọn nào, và bạn sẽ nói gì về các lựa chọn còn lại?
- Một bài báo báo cáo một bộ phân loại có sai số kiểm định chéo 3 phần trăm từ 40 bệnh nhân và 20000 gen. Bạn sẽ đặt những câu hỏi nào trước khi tin nó?
- Quy tắc một sai số chuẩn ưu tiên một mô hình đơn giản hơn. Đó là một quy tắc thống kê hay là vấn đề sở thích?
