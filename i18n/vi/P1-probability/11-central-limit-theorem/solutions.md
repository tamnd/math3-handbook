---
title: Lời giải
source: content/P1-probability/11-central-limit-theorem/solutions.md
source_hash: "83561ae1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:clt-statement
1. Ở đây $\mu = p$ và $\sigma^2 = p(1 - p)$, nên $Z_n = \frac{S_n - np}{\sqrt{np(1 - p)}}$.
2. Tổng có kỳ vọng 200 và độ lệch chuẩn $2\sqrt{100} = 20$. Giá trị 230 cao hơn kỳ vọng $1.5$ độ lệch chuẩn, nên xác suất khoảng $1 - \Phi(1.5) \approx 0.067$.
3. Nếu $\sigma^2 = 0$, mỗi $X_i$ bằng $\mu$ với xác suất 1, nên $S_n - n\mu = 0$, và phép chia cho $\sigma\sqrt n$ không xác định. Không có tính ngẫu nhiên nào để mô tả.
:::

::: answer chk:clt-distribution
1. Với $0 \le x < 1$, $F_n(x) = \frac{\lfloor nx \rfloor}{n}$, và $|F_n(x) - x| \le \frac1n$. Với $x < 0$ cả hai hàm bằng 0, và với $x \ge 1$ cả hai bằng 1. Vậy $F_n(x) \to x$ tại mọi $x$, hàm phân phối của $U$.
2. Có. Giới hạn liên tục, nên @prop:clt-polya áp dụng được. Trực tiếp, cận $|F_n(x) - F(x)| \le \frac1n$ đúng cùng lúc với mọi $x$.
3. Trước hết, $-Z_n \xrightarrow{d} Z$. Thật vậy, $\Phi$ liên tục, nên cũng có $\mathbb{P}(Z_n < x) \to \Phi(x)$, và $\mathbb{P}(-Z_n \le y) = 1 - \mathbb{P}(Z_n < -y) \to 1 - \Phi(-y) = \Phi(y)$. Khi đó @prop:clt-affine với $a = 2$ và $b = 3$ cho $3 - 2Z_n \xrightarrow{d} 3 + 2Z$, là chuẩn với kỳ vọng 3 và phương sai 4.
:::

::: answer chk:clt-de-moivre
1. Ở đây $np = 50$ và $\sqrt{npq} = 5$, nên $\mathbb{P}(S = 50) \approx \frac15 \varphi(0) = \frac{1}{5\sqrt{2\pi}} \approx 0.0798$. Giá trị chính xác là $\binom{100}{50}2^{-100} \approx 0.0796$.
2. Với $p = \frac12$. Đến bậc này phần dư là $\frac{x^3(q - p)}{6\sqrt{npq}}$, và $q - p = 0$. Phân phối nhị thức với $p = \frac12$ đối xứng quanh kỳ vọng của nó, giống phân phối chuẩn.
3. Ngăn có phân phối nhị thức với kỳ vọng 10 và độ lệch chuẩn $\sqrt5 \approx 2.24$. Khoảng $10 \pm 1.96 \cdot 2.24 = 10 \pm 4.4$ cho các ngăn từ 6 đến 14. Xác suất chính xác của các ngăn này là $0.959$.
:::

::: answer chk:clt-mgf-continuity
1. $M_{Z_n}(t) = \frac{n}{2}\int_{-1/n}^{1/n} e^{tx} \, dx = \frac{\sinh(t/n)}{t/n}$ với $t \ne 0$, và nó tiến về 1, hàm sinh mômen của hằng 0. Vậy $Z_n \xrightarrow{d} 0$.
2. Cơ số là $1 + \frac{c_n}{n}$ với $c_n = -2 + \frac1n \to -2$, nên giới hạn là $e^{-2}$.
3. $\mathbb{E}[X^2] = \int_1^\infty 3x^{-2} \, dx = 3$ hữu hạn. Với mọi $t > 0$, $e^{tx} x^{-4} \to \infty$ khi $x \to \infty$, nên $\mathbb{E}[e^{tX}] = \infty$. Hàm sinh mômen chỉ hữu hạn với $t \le 0$, và không hữu hạn trên một khoảng quanh 0.
:::

::: answer chk:clt-mgf-proof
1. Tính độc lập được dùng ở bước 2: hàm sinh mômen của tổng là tích các hàm sinh mômen. Việc có cùng phân phối được dùng để viết tích đó thành lũy thừa của một hàm $M_Y$ duy nhất.
2. $\cosh s = 1 + \frac{s^2}{2} + \frac{s^4}{24} + \cdots$. Với $s = \frac{t}{\sqrt n}$, $\cosh\frac{t}{\sqrt n} = 1 + \frac{c_n}{n}$ với $c_n = \frac{t^2}{2} + \frac{t^4}{24n} + \cdots \to \frac{t^2}{2}$. @lem:clt-exp-limit cho giới hạn $e^{t^2/2}$.
3. @lem:clt-exp-limit cần $c_n \to \frac{t^2}{2}$. Nếu $\rho$ chỉ bị chặn, $c_n$ có thể tiến về một số khác hoặc không có giới hạn, và giới hạn của lũy thừa có thể khác $e^{t^2/2}$.
:::

::: answer chk:clt-general
1. @thm:clt áp dụng được, vì phương sai là $3 - \frac94 = \frac34$, hữu hạn. @thm:clt-mgf thì không, vì phân phối không có hàm sinh mômen gần 0.
2. $s_n^2 = \sum_{k=1}^n k^2 \approx \frac{n^3}{3}$, và $\sum_{k=1}^n \mathbb{E}|X_k|^3 = \sum k^3 \approx \frac{n^4}{4}$. Tỉ số trong điều kiện Lyapunov với $\delta = 1$ xấp xỉ $\frac{n^4/4}{(n^3/3)^{3/2}} = \frac{3^{3/2}}{4\sqrt n} \to 0$, nên điều kiện đúng.
3. Ở đây $s_n = 1$, và tổng trong @eq:clt-lindeberg là $\mathbb{E}[X_1^2 \, \mathbf{1}\{|X_1| > \varepsilon\}]$, một số dương cố định. Điều kiện không đúng. Nhưng $\frac{S_n}{s_n} = X_1$ chuẩn một cách chính xác. Điều kiện Lindeberg là đủ cho định lý; nó không cần.
:::

::: answer chk:clt-uses
1. Kỳ vọng là 50 và độ lệch chuẩn là 5. Không có hiệu chỉnh, $\Phi(\frac{40 - 50}{5}) = \Phi(-2) \approx 0.0228$. Có hiệu chỉnh, $\Phi(\frac{40.5 - 50}{5}) = \Phi(-1.9) \approx 0.0287$. Giá trị chính xác là $0.0284$.
2. $12.3 \pm 1.96 \cdot \frac{2.0}{\sqrt{400}} = 12.3 \pm 0.196$, nên khoảng là $[12.10, 12.50]$.
3. $1.96 \cdot \frac{1}{2\sqrt n} \le 0.01$ cho $n \ge 98^2 = 9604$.
:::

::: answer chk:clt-berry-esseen
1. $\rho = \mathbb{E}|U - \frac12|^3 = 2\int_0^{1/2} x^3 \, dx = \frac{1}{32}$, và $\sigma^3 = 12^{-3/2}$. Vậy $\frac{\rho}{\sigma^3} = \frac{12^{3/2}}{32} \approx 1.299$.
2. Cận là $\frac{0.4748}{\sqrt n} < 0.01$ khi $n > 47.48^2 \approx 2254.4$, nên $n \ge 2255$.
3. Giả sử hàm phân phối của $Z_n$ nhảy một lượng $J$ tại một điểm $x_0$. Tại các điểm hơi bên trái $x_0$, nó gần $F_n(x_0-)$, và tại $x_0$ nó bằng $F_n(x_0-) + J$. Hàm $\Phi$ liên tục, nên gần $x_0$ nó gần một số duy nhất $\Phi(x_0)$. Số này khác $F_n(x_0-)$ hoặc khác $F_n(x_0-) + J$ ít nhất $\frac J2$.
:::

## Bài tập

::: solution exr:clt-normal-binomial
Kỳ vọng là 50 và độ lệch chuẩn là 5. Không có hiệu chỉnh, $\mathbb{P}(S \ge 60) \approx 1 - \Phi(2) = 0.02275$. Có hiệu chỉnh, $1 - \Phi\big(\frac{59.5 - 50}{5}\big) = 1 - \Phi(1.9) = 0.02872$. Các sai số là $0.0057$ và $0.0003$, nên phép hiệu chỉnh làm sai số nhỏ đi 20 lần.
:::

::: solution exr:clt-normal-poisson
Kỳ vọng là 100 và độ lệch chuẩn là 10. Có hiệu chỉnh, $\mathbb{P}(X \le 90) \approx \Phi\big(\frac{90.5 - 100}{10}\big) = \Phi(-0.95) = 0.1711$. Không có hiệu chỉnh, $\Phi(-1) = 0.1587$. Giá trị chính xác là $0.1714$. Một biến Poisson với kỳ vọng 100 có phân phối của tổng 100 biến Poisson độc lập với kỳ vọng 1, các biến này có phương sai hữu hạn, nên @thm:clt áp dụng được. @ex:clt-poisson-normal cho cùng kết quả qua hàm sinh mômen.
:::

::: solution exr:clt-standardize
1. $\mathbb{E}[\overline{U}] = \frac12$ và $\operatorname{Var}(\overline{U}) = \frac{1}{12 \cdot 50} = \frac{1}{600}$, nên độ lệch chuẩn là $\frac{1}{\sqrt{600}} \approx 0.0408$.
2. $Z_{50} = \sqrt{600}\,(\overline{U} - \frac12)$.
3. $\mathbb{P}(\overline{U} > 0.55) = \mathbb{P}(Z_{50} > 0.05\sqrt{600}) \approx 1 - \Phi(1.225) \approx 0.110$.
:::

::: solution exr:clt-dice-sum
Tổng có kỳ vọng 350 và độ lệch chuẩn $\sqrt{100 \cdot 35/12} \approx 17.08$. Có hiệu chỉnh, $\mathbb{P}(S \le 330) \approx \Phi\big(\frac{330.5 - 350}{17.08}\big) = \Phi(-1.142) \approx 0.1268$, so với giá trị chính xác $0.12695$. Với 1 phần trăm phía trên, $1 - \Phi(z) = 0.01$ cho $z = 2.326$. Khi đó $\mathbb{P}(S \ge c + 1) \approx 1 - \Phi\big(\frac{c + 0.5 - 350}{17.08}\big) = 0.01$ cho $c + 0.5 \approx 389.7$, nên $c \approx 389$.
:::

::: solution exr:clt-uniform-twelve
1. $\mathbb{E}[W] = 12 \cdot \frac12 - 6 = 0$, và $\operatorname{Var}(W) = 12 \cdot \frac{1}{12} = 1$ theo @thm:variance-of-sum.
2. $W = \frac{1}{\sqrt{12}}(Y_1 + \cdots + Y_{12})$ với các $Y_i$ độc lập, có kỳ vọng 0 và phương sai 1. Trong $\mathbb{E}[(Y_1 + \cdots + Y_{12})^4]$, chỉ các số hạng $Y_i^4$ và $Y_i^2 Y_j^2$ có kỳ vọng khác 0. Có 12 số hạng loại thứ nhất và $3 \cdot 12 \cdot 11$ số hạng loại thứ hai. Vậy $\mathbb{E}[W^4] = \frac{12 \cdot \frac95 + 396}{144} = 2.9$, nhỏ hơn 3 một chút. Các đuôi của $W$ nhẹ hơn các đuôi chuẩn.
3. Luôn có $|W| \le 6$, nên $\mathbb{P}(|W| > 6) = 0$. Phân phối chuẩn cho $2 \cdot 10^{-9}$. Ở phần giữa, $W$ tốt, nhưng nó không có các đuôi xa. Một mô phỏng các biến cố hiếm bằng $W$ sẽ không bao giờ thấy chúng. Chương 13 cho các phương pháp chính xác.
:::

::: solution exr:clt-monte-carlo-samples
1. $\mathbb{E}[e^U] = e - 1$ và $\mathbb{E}[e^{2U}] = \frac{e^2 - 1}{2}$, nên $\operatorname{Var}(e^U) = \frac{e^2 - 1}{2} - (e - 1)^2 \approx 0.2420$, và $\sigma \approx 0.492$.
2. $1.96 \cdot \frac{0.492}{\sqrt n} \le 0.001$ cho $n \ge 930{,}000$ xấp xỉ.
3. Hoeffding đòi hỏi $2e^{-2n\varepsilon^2/(e - 1)^2} \le 0.05$, nên $n \ge \frac{(e - 1)^2 \ln 40}{2 \cdot 10^{-6}} \approx 5.45$ triệu, gần gấp 6 lần.
:::

::: solution exr:clt-poll-small-p
Hàm $p(1 - p)$ tăng trên $[0, \frac12]$, nên $p(1 - p) \le 0.09$ với $p \le 0.1$. Điều kiện $1.96\sqrt{0.09/n} \le 0.03$ cho $n \ge \frac{1.96^2 \cdot 0.09}{0.0009} = 384.2$, nên 385 người là đủ. Không biết $p \le 0.1$, cuộc thăm dò của @ex:clt-poll cần 1068 người. Một chút hiểu biết về $p$ tiết kiệm gần hai phần ba mẫu.
:::

::: solution exr:clt-sample-sd
Khai triển bình phương: $\sum_i (X_i - \overline{X}_n)^2 = \sum_i X_i^2 - 2\overline{X}_n \sum_i X_i + n\overline{X}_n^2 = \sum_i X_i^2 - n\overline{X}_n^2$. Chia cho $n - 1$ để được công thức. Các biến $X_i^2$ là i.i.d. với kỳ vọng hữu hạn $\sigma^2 + \mu^2$, nên $\frac1n\sum X_i^2 \to \sigma^2 + \mu^2$ hầu chắc chắn theo luật mạnh. Ngoài ra $\overline{X}_n \to \mu$ hầu chắc chắn. Cả hai đều đúng bên ngoài một biến cố có xác suất 0, vì hợp của hai biến cố như vậy có xác suất 0. Ở đó, $s_n^2 \to 1 \cdot (\sigma^2 + \mu^2 - \mu^2) = \sigma^2$, và $s_n \to \sigma$ vì căn bậc hai liên tục.
:::

::: solution exr:clt-maximum-uniform
Với $x \ge 0$ và $n > x$, $\mathbb{P}(n(1 - M_n) > x) = \mathbb{P}(M_n < 1 - \frac xn) = (1 - \frac xn)^n \to e^{-x}$ theo @prop:elem-exp-limit. Vậy $\mathbb{P}(n(1 - M_n) \le x) \to 1 - e^{-x}$ với $x \ge 0$, và cả hai vế bằng 0 với $x < 0$. Đây là phân phối mũ với kỳ vọng 1. Với $n = 1000$, $\mathbb{P}(M_{1000} < 0.999) = \mathbb{P}(1000(1 - M_{1000}) > 1) \approx e^{-1} \approx 0.368$. Giá trị chính xác là $0.999^{1000} \approx 0.3677$.
:::

::: solution exr:clt-galton
Phép kiểm thử `TestBoardHundredRows` của gói làm việc này với hạt giống $(2026, 2)$.

1. Ngăn 50 chứa 7975 viên bi. Kỳ vọng của nó là $7958.9$, và dạng địa phương cho $100000 \cdot \frac{\varphi(0)}{5} = 7978.8$. Độ lệch chuẩn của số đếm khoảng $\sqrt{7958.9 \cdot 0.92} \approx 86$, nên số đếm nằm gọn trong mức nhiễu.
2. Các ngăn từ 31 đến 69 có số đếm kỳ vọng ít nhất là 5; có 39 ngăn như vậy. Thống kê bằng $32.23$. Kỳ vọng của nó với một bảng đúng khoảng 38, nên giá trị này bình thường.
3. Các ngăn $k \le 29$ và $k \ge 71$, tổng cộng 60 ngăn, có số đếm kỳ vọng dưới 1. Ngăn 0 có xác suất $2^{-100} \approx 7.9 \cdot 10^{-31}$, nên trung bình phải chờ $2^{100} \approx 1.3 \cdot 10^{30}$ viên bi.
:::

::: solution exr:clt-sup-distance
Phép kiểm thử `TestBernoulliTenth` của gói làm việc này, với các hạt giống $(2026, 300)$, $(2026, 301)$ và $(2026, 302)$. Nó tìm được $D_n = 0.2353$, $0.0822$ và $0.0284$, nên $\sqrt n \, D_n = 0.744$, $0.822$ và $0.897$. Cả ba đều dưới giá trị Berry-Esseen $1.298$. Khoảng cách chính xác tại $n = 1000$ là $\frac{0.841}{\sqrt{1000}} = 0.0266$. Hàm phân phối thực nghiệm của 100000 bản sao khác hàm thật đến khoảng $0.003$, và cận trên đúng nhặt lấy nhiễu này tại điểm tệ nhất của nó. Vậy ước lượng hơi quá lớn.
:::

::: solution exr:clt-lean
Các điều kiện của bài tập chính là các điều kiện của định lý Mathlib, nên chứng minh chỉ có một dòng:

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {P : Measure Ω} [IsProbabilityMeasure P] {P' : Measure Ω'} [IsProbabilityMeasure P']
    (X : ℕ → Ω → ℝ) (Y : Ω' → ℝ)
    (hY : HasLaw Y (gaussianReal 0 Var[X 0; P].toNNReal) P')
    (hX : MemLp (X 0) 2 P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    TendstoInDistribution (fun n ω ↦ (√n)⁻¹ * (∑ k ∈ Finset.range n, X k ω - n * P[X 0]))
      atTop Y (fun _ ↦ P) P' :=
  tendstoInDistribution_inv_sqrt_mul_sum_sub hY hX hindep hident
```

Giới hạn `Y` có phương sai $\sigma^2$, không phải 1, nên không có phép chia cho $\sigma$. Tổng chuẩn hóa của @thm:clt bằng $\frac1\sigma$ lần dãy trong phát biểu. Theo @prop:clt-affine với $a_n = \frac1\sigma$ và $b_n = 0$, nó hội tụ theo phân phối đến $\frac{Y}{\sigma}$, là chuẩn tắc. Điều kiện `MemLp (X 0) 2 P` nói rằng $\mathbb{E}[X_0^2] < \infty$, tức phương sai hữu hạn.
:::

::: solution exr:clt-berry-esseen-n
Với một con xúc xắc, $\frac{\rho}{\sigma^3} = 1.280$, và $\frac{0.4748 \cdot 1.280}{\sqrt n} < 0.01$ cho $n \ge 3693$. Với phân phối Bernoulli có $p = 0.1$, tỉ số là $2.733$ và $n \ge 16{,}843$. Với đồng xu cân đối, $\frac{0.399}{\sqrt n} < 0.01$ cho $n \ge 1592$, trong khi cận đòi hỏi $n \ge 2255$. Với đồng xu, cận chỉ lãng phí một thừa số $1.4$ theo $n$.
:::

::: hint exr:clt-fixed-point
1. Hàm sinh mômen của $\frac{W + W'}{\sqrt2}$ là $M(\frac{t}{\sqrt2})^2$ theo @thm:mgf-sum-independent. Áp dụng đẳng thức $k$ lần.
2. Như trong @eq:clt-mgf-taylor, $M(s) = 1 + \frac{s^2}{2} + o(s^2)$. Với $n = 2^k$, $M(\frac{t}{\sqrt n})^n \to e^{t^2/2}$ theo @lem:clt-exp-limit, nhưng vế trái bằng $M(t)$ với mọi $k$. Kết thúc bằng @thm:mgf-uniqueness và @prop:mgf-normal.
:::

::: hint exr:clt-de-moivre-full
1. Viết $\binom{2m}{m + d} / \binom{2m}{m}$ thành thương các giai thừa, rồi giản ước.
2. $\ln\frac{m - j + 1}{m + j} = \ln\big(1 - \frac{2j - 1}{m + j}\big)$, bằng $-\frac{2j - 1}{m} + O\big(\frac{d^2}{m^2}\big)$ với $j \le d$. Tổng của $2j - 1$ trên $j = 1, \ldots, d$ là $d^2$, và $\frac{d^2}{m} = \frac{2d^2}{n}$. Các sai số cộng lại thành $O(\frac{d^3}{m^2})$, tiến về 0.
3. $\binom{2m}{m} 4^{-m} \sim \frac{1}{\sqrt{\pi m}}$ theo @thm:stirling. Ghép hai phần lại và so sánh với $\frac{2}{\sqrt n}\varphi\big(\frac{2d}{\sqrt n}\big)$.
:::

::: hint exr:clt-gamma
Viết $(n - 1)! = \frac{n!}{n}$ và dùng công thức Stirling cho $n!$. Với $x = n + \sqrt n z$, $\ln(x^{n-1}e^{-x}) = (n - 1)\ln n + (n - 1)\ln(1 + \frac{z}{\sqrt n}) - n - \sqrt n z$. Khai triển $\ln(1 + u) = u - \frac{u^2}{2} + O(u^3)$; các số hạng bậc $\sqrt n$ triệt tiêu, và còn lại $-\frac{z^2}{2}$. Với đỉnh, cho đạo hàm của $(n - 1)\ln x - x$ bằng 0.
:::

::: hint exr:clt-cauchy
1. Phân phối Cauchy chuẩn tắc có $\mathbb{P}(|X| \le 1) = \frac{2}{\pi}\arctan 1 = \frac12$.
2. $\mathbb{P}(|\sqrt n \, \overline{X}_n| \le a) = \frac2\pi \arctan\frac{a}{\sqrt n} \to 0$. Nếu giới hạn $W$ tồn tại, thì $\mathbb{P}(-a < W \le a) = 0$ tại các điểm liên tục $\pm a$, với mọi $a$ như vậy, điều này không thể xảy ra.
3. $a_n = n$: $\frac{S_n}{n} = \overline{X}_n$ là Cauchy chuẩn tắc với mọi $n$.
:::

::: hint exr:clt-lindeberg
1. Trên biến cố đó, $\frac{|X_k - \mu_k|}{\varepsilon s_n} > 1$, nên $(X_k - \mu_k)^2 \le \frac{|X_k - \mu_k|^{2+\delta}}{(\varepsilon s_n)^{\delta}}$. Lấy tổng theo $k$ và chia cho $s_n^2$.
2. Tách $\sigma_k^2 = \mathbb{E}[(X_k - \mu_k)^2]$ trên các biến cố $|X_k - \mu_k| \le \varepsilon s_n$ và $|X_k - \mu_k| > \varepsilon s_n$. Phần thứ nhất không vượt quá $\varepsilon^2 s_n^2$.
3. $|X_k| \le n^a$ với $k \le n$, và $s_n^2 = \frac13 \sum_{k \le n} k^{2a} \ge c \, n^{2a+1}$. Vậy $\frac{n^a}{s_n} \to 0$, và các hàm chỉ thị triệt tiêu khi $n$ lớn.
4. $\frac{\sigma_n^2}{s_n^2} \to \frac34$. Tổng $S_n$ nhận $2^n$ giá trị $\pm 2 \pm 4 \pm \cdots \pm 2^n$ với các xác suất bằng nhau, và các giá trị này cách đều nhau. Giới hạn của $\frac{S_n}{s_n}$ là phân phối đều trên $[-\sqrt3, \sqrt3]$, không phải chuẩn.
:::
