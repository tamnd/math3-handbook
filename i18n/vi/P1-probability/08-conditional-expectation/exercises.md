---
title: Bài tập
source: content/P1-probability/08-conditional-expectation/exercises.md
source_hash: "c0c7dd22"
translator: agent
reviewed_by: ""
---

::: exercise exr:ce-table {level=1}
Cặp $(X, Y)$ có hàm khối xác suất đồng thời dưới đây.

| | $y = 0$ | $y = 1$ | $y = 2$ |
| --- | --- | --- | --- |
| $x = 0$ | 0.1 | 0.2 | 0.1 |
| $x = 1$ | 0.2 | 0.1 | 0.3 |

1. Hãy tìm $p_{Y \mid X}(\cdot \mid 0)$ và $p_{Y \mid X}(\cdot \mid 1)$.
2. Hãy tìm $\mathbb{E}[Y \mid X = x]$ với $x = 0, 1$, viết $\mathbb{E}[Y \mid X]$ như một hàm của $X$, và kiểm tra quy tắc tháp.
3. Hãy tìm $p_{X \mid Y}(\cdot \mid 2)$.
4. $X$ và $Y$ có độc lập không?
:::

::: exercise exr:ce-density {level=1}
Cho $(X, Y)$ có mật độ $x + y$ trên hình vuông $[0, 1]^2$.

1. Hãy tìm $f_X$ và $f_{Y \mid X}(\cdot \mid x)$.
2. Hãy tìm $\mathbb{E}[Y \mid X = x]$, và kiểm tra quy tắc tháp.
3. Hãy tìm $\mathbb{P}(Y > \frac12 \mid X = 0)$ và $\mathbb{P}(Y > \frac12 \mid X = 1)$.
:::

::: exercise exr:ce-dice {level=1}
Gieo hai con xúc xắc cân đối $X_1$ và $X_2$, và cho $S = X_1 + X_2$.

1. Hãy tìm $\mathbb{E}[S \mid X_1]$ và $\operatorname{Var}(S \mid X_1)$.
2. Hãy tìm phân phối có điều kiện của $X_1$ khi biết $S = 9$.
3. Hãy giải thích vì sao $\mathbb{E}[X_1 \mid S] = \mathbb{E}[X_2 \mid S]$, và suy ra rằng $\mathbb{E}[X_1 \mid S] = \frac{S}{2}$.
:::

::: exercise exr:ce-two-heads {level=2}
Tung một đồng xu cân đối cho đến khi xuất hiện hai lần mặt ngửa liên tiếp, và cho $T$ là số lần tung.

1. Lấy điều kiện theo lần tung đầu, và theo lần tung thứ hai khi lần đầu là mặt ngửa, để chứng minh rằng $m = \mathbb{E}[T]$ thỏa $m = \frac12 (1 + m) + \frac14 \cdot 2 + \frac14 (2 + m)$. Hãy tìm $m$.
2. Hãy chứng minh rằng $\mathbb{P}(T > 2k) \le (\frac34)^k$, để $m < \infty$.
3. Hãy tìm số lần tung trung bình cho đến khi xuất hiện mẫu mặt ngửa, mặt sấp. Vì sao nó nhỏ hơn?
4. Hãy tìm $\mathbb{E}[T]$ cho một đồng xu có xác suất mặt ngửa $p$.
:::

::: exercise exr:ce-normal-regression {level=2}
Chiều cao $X$ của những người cha và $Y$ của những người con trai trưởng thành của họ có phân phối chuẩn hai chiều với các kỳ vọng 175 cm, các độ lệch chuẩn 7 cm và hệ số tương quan $\rho = 0.5$.

1. Một người cha cao 189 cm. Hãy tìm chiều cao trung bình của con trai ông và độ lệch chuẩn có điều kiện của nó.
2. Hãy tìm xác suất để người con trai cao hơn cha mình, khi biết $X = 189$. Dùng $\Phi(1.15) \approx 0.875$.
3. Một người con trai cao 189 cm. Hãy tìm chiều cao trung bình của cha anh ấy.
4. Hãy giải thích vì sao phần 1 và phần 3 không mâu thuẫn với nhau.
:::

::: exercise exr:ce-binning-sim {level=2 compute=true}
Bài tập này dùng gói `examples/P1/condmean` của @sec:ce-densities.

1. Điểm $(X, Y)$ với $Y \ge 0$ có mật độ $\frac2\pi$ trên nửa trên của hình tròn đơn vị. Hãy chứng minh rằng với $-1 \le a < b \le 1$,
$$ \mathbb{E}[Y \mid a \le X < b] = \frac{\int_a^b (1 - x^2) \, dx}{2 \int_a^b \sqrt{1 - x^2} \, dx} . $$
2. Hãy chạy phép ước lượng với $10^3$ và với $10^5$ điểm và 10 ngăn. Sai số lớn nhất trên các ngăn thay đổi thế nào, và vì sao?
3. Hãy dùng 50 ngăn với $10^5$ điểm. Những ngăn nào tệ hơn, và vì sao?
4. Hãy sửa chương trình để ước lượng $\mathbb{E}[\,|X| \mid Y = y]$ theo các ngăn của $Y$, và tìm hàm chính xác.
:::

::: exercise exr:ce-lean-tower {level=2 lean=true}
Trong Mathlib, kỳ vọng có điều kiện của `Y` đối với một σ-đại số `m` là `P[Y | m]`, từ `MeasureTheory.condExp`, như trong @def:ce-general với σ-đại số `m` thay cho $\sigma(X)$. Điều kiện `hm : m ≤ m₀` nói rằng `m` là một phần của σ-đại số các biến cố. Quy tắc tháp là định lý `MeasureTheory.integral_condExp`. Hãy hoàn thành chứng minh.

```lean
open MeasureTheory

example {Ω : Type*} [m₀ : MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (m : MeasurableSpace Ω) (hm : m ≤ m₀) (Y : Ω → ℝ) :
    ∫ ω, (P[Y | m]) ω ∂P = ∫ ω, Y ω ∂P := by
  sorry
```
:::

::: lean exr:ce-lean-tower
:::

::: exercise exr:ce-prediction {level=2}
Cho $\mathbb{E}[X^2]$ và $\mathbb{E}[Y^2]$ hữu hạn, với $\operatorname{Var}(X) > 0$.

1. Hãy chứng minh rằng $\mathbb{E}[(Y - a - bX)^2]$ nhỏ nhất khi $b = \operatorname{Cov}(X, Y)/\operatorname{Var}(X)$ và $a = \mathbb{E}[Y] - b \, \mathbb{E}[X]$, và giá trị nhỏ nhất là $\operatorname{Var}(Y)(1 - \rho^2)$, trong đó $\rho$ là hệ số tương quan.
2. Hãy chứng minh rằng nếu $\mathbb{E}[Y \mid X] = \alpha + \beta X$ với các số $\alpha$ và $\beta$ nào đó thì $\alpha = a$ và $\beta = b$.
3. Hãy tìm dự đoán tuyến tính tốt nhất của $Y$ từ $X$ cho bốn lần tung của @sec:ce-discrete.
:::

::: exercise exr:ce-poisson-split {level=2}
Một cửa hàng có $N$ khách hàng trong một ngày, với $N$ có phân phối Poisson với kỳ vọng $\lambda$ (@def:poisson). Mỗi khách hàng mua một thứ gì đó với xác suất $p$, độc lập với những người khác và với $N$. Cho $K$ là số người mua và $L = N - K$, và cho $q = 1 - p$.

1. Hãy chứng minh rằng $\mathbb{P}(K = k, L = l) = e^{-p\lambda} \frac{(p\lambda)^k}{k!} \cdot e^{-q\lambda} \frac{(q\lambda)^l}{l!}$. Điều này nói gì về $K$ và $L$?
2. Hãy tìm $\mathbb{E}[K \mid N]$ và $\mathbb{E}[N \mid K]$.
:::

::: exercise exr:ce-general-check {level=2}
Cho $U$ đều trên $(0, 1)$ và $W = \max(U, \frac12)$, như trong @ex:ce-general-examples.

1. Hãy kiểm tra tính chất 2 của @def:ce-general cho phiên bản $g(W)$ của $\mathbb{E}[U \mid W]$ được cho ở đó.
2. Cho $\tilde g = g$ trừ tại điểm $0.7$, nơi $\tilde g(0.7) = 5$. $\tilde g(W)$ có cũng là một phiên bản không?
3. Bạn có thể thay đổi $g$ tại điểm $\frac12$ mà vẫn có một phiên bản không?
:::

::: exercise exr:ce-variance-zero {level=2}
Cho $\mathbb{E}[Y^2] < \infty$, và cho $X$ rời rạc hoặc cho $(X, Y)$ có mật độ đồng thời.

1. Hãy chứng minh rằng $\mathbb{E}[\operatorname{Var}(Y \mid X)] = \mathbb{E}[(Y - \mathbb{E}[Y \mid X])^2]$.
2. Hãy suy ra rằng $\operatorname{Var}(\mathbb{E}[Y \mid X]) = \operatorname{Var}(Y)$ đúng khi $Y = \mathbb{E}[Y \mid X]$ với xác suất 1.
:::

::: exercise exr:ce-slice-limit {level=3}
Cho $(X, Y)$ có mật độ đồng thời $f$, cho $y$ là một số, và cho $x$ là một điểm với $f_X(x) > 0$. Giả sử $f_X$ và hàm $F(s) = \int_{-\infty}^{y} f(s, t) \, dt$ liên tục tại $x$. Hãy chứng minh rằng
$$ \lim_{h \to 0^+} \mathbb{P}(Y \le y \mid x \le X \le x + h) = \int_{-\infty}^{y} f_{Y \mid X}(t \mid x) \, dt . $$
:::

::: exercise exr:ce-random-sum-variance {level=3}
1. Cho $N$ có phân phối Poisson với kỳ vọng $\lambda$, độc lập với các số hạng độc lập $X_1, X_2, \dots$, vốn có cùng một phân phối với $\mathbb{E}[X_1^2] < \infty$. Hãy chứng minh rằng $\operatorname{Var}(S) = \lambda \, \mathbb{E}[X_1^2]$ với $S = X_1 + \cdots + X_N$.
2. Tung một đồng xu cân đối, cho $X_i$ là hàm chỉ thị của mặt ngửa ở lần tung thứ $i$, và cho $N$ là lần tung ra mặt ngửa đầu tiên. Hãy chứng minh rằng $N$ là một thời điểm dừng và $S = 1$. Hãy so sánh $\operatorname{Var}(S)$ với $\mathbb{E}[N] \sigma^2 + \mu^2 \operatorname{Var}(N)$.
3. Hãy giải thích bước nào của chứng minh @thm:wald-identity không đúng trong phần 2.
:::

::: exercise exr:ce-wald-proof {level=3}
Cho $X_1, X_2, \dots$ độc lập có cùng một phân phối và kỳ vọng $\mu$, và cho $N$ là một thời điểm dừng: với mỗi $n$, biến cố $\{N = n\}$ được quyết định bởi $X_1, \dots, X_n$.

1. Hãy chứng minh rằng $\{N \ge i\}$ độc lập với $X_i$.
2. Cho $N \le m$ với một số $m$. Hãy chứng minh $\mathbb{E}[S] = \mathbb{E}[N] \mu$ từ $S = \sum_{i=1}^{m} X_i \mathbf{1}_{\{N \ge i\}}$.
3. Cho các $X_i$ không âm và $\mathbb{E}[N] < \infty$, không có cận cho $N$. Hãy áp dụng phần 2 cho $\min(N, m)$, và cho $m \to \infty$.
:::

::: exercise exr:ce-mean-independence {level=3}
Ta nói $Y$ độc lập trung bình với $X$ khi $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$. Cho $X$ rời rạc, và cho $X$ và $Y$ có mômen bậc hai hữu hạn.

1. Hãy chứng minh rằng tính độc lập kéo theo tính độc lập trung bình.
2. Hãy chứng minh rằng tính độc lập trung bình kéo theo $\operatorname{Cov}(X, Y) = 0$.
3. Cho $X$ đều trên $\{-1, 0, 1\}$ và $Y = X^2$. Hãy chứng minh rằng $\operatorname{Cov}(X, Y) = 0$, nhưng $Y$ không độc lập trung bình với $X$. $X$ có độc lập trung bình với $Y$ không?
4. Hãy dùng ví dụ sau @prop:independent-conditioning để chỉ ra rằng không thể đảo ngược phép kéo theo thứ nhất.
:::

::: exercise exr:ce-conditional-jensen {level=3}
Cho $X$ rời rạc, cho $\varphi$ lồi trên $\mathbb{R}$, và cho $Y$ và $\varphi(Y)$ có kỳ vọng.

1. Hãy chứng minh bất đẳng thức Jensen có điều kiện $\varphi(\mathbb{E}[Y \mid X]) \le \mathbb{E}[\varphi(Y) \mid X]$.
2. Hãy suy ra $\mathbb{E}\big[\mathbb{E}[Y \mid X]^2\big] \le \mathbb{E}[Y^2]$ và $\mathbb{E}\big[|\mathbb{E}[Y \mid X]|\big] \le \mathbb{E}[|Y|]$.
3. Hãy so sánh phần 2 với hình vẽ của @fig:ce-projection.
:::

::: exercise exr:ce-borel-kolmogorov {level=4 source=kolmogorov1933}
Bài tập này giải chi tiết nghịch lý của @rem:ce-borel-kolmogorov, mà Kolmogorov đã giải thích năm 1933 [@kolmogorov1933, Chapter V]. Một điểm phân phối đều trên mặt cầu đơn vị, với kinh độ $\Lambda \in [-\pi, \pi)$ và vĩ độ $\Phi \in [-\frac\pi2, \frac\pi2]$.

1. Điểm $(\cos\varphi \cos\lambda, \cos\varphi \sin\lambda, \sin\varphi)$ dịch chuyển $\cos \varphi \, d\lambda$ và $d\varphi$ khi các góc thay đổi $d\lambda$ và $d\varphi$. Hãy giải thích vì sao cặp $(\Lambda, \Phi)$ có mật độ $\frac{1}{4\pi} \cos \varphi$.
2. Hãy tìm phân phối có điều kiện của $\Lambda$ khi biết $|\Phi| < \varepsilon$, và giới hạn của nó khi $\varepsilon \to 0$.
3. Hãy tìm phân phối có điều kiện của $\Phi$ khi biết $|\Lambda| < \varepsilon$, và giới hạn của nó.
4. Hãy xoay mặt cầu sao cho đường tròn lớn của phần 3 trở thành xích đạo. Hãy mô tả hai họ biến cố của phần 2 và phần 3 trong hình mới, và giải thích các câu trả lời khác nhau.
5. Một thiết bị đo vĩ độ của điểm với một sai số nhỏ, và báo “trên xích đạo”. Câu trả lời nào được áp dụng? Một thiết bị đo kinh độ sẽ báo gì về kinh tuyến?
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn, bằng con xúc xắc và các đồng xu, vì sao trung bình của các trung bình nhóm là trung bình chung. Khi nào một trung bình đơn giản của các trung bình nhóm cho câu trả lời sai?
- Thảo luận với một người bạn: một trường học báo cáo rằng học sinh của trường tiến bộ ít hơn trong năm thứ hai so với năm thứ nhất, và một bản tin đổ lỗi cho giáo viên. Sự hồi quy về trung bình có thể giải thích điều đó thế nào? Dữ liệu nào sẽ giải quyết được câu hỏi?
- Hãy thảo luận trong nhóm về nghịch lý Borel và Kolmogorov. “Một điểm đều trên một đường tròn lớn” có phải là một câu hỏi được đặt đúng không? Mỗi người hãy bảo vệ một câu trả lời.
