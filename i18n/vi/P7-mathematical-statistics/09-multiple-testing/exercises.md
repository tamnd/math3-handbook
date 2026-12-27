---
title: "Bài tập"
source: content/P7-mathematical-statistics/09-multiple-testing/exercises.md
source_hash: "8e227a01"
translator: agent
reviewed_by: ""
---

::: exercise exr:mltp-by-hand {level=1}
Sáu giá trị p là $0.002$, $0.011$, $0.012$, $0.021$, $0.030$ và $0.6$. Các quy tắc Bonferroni, Holm, Hochberg, Benjamini-Hochberg và Benjamini-Yekutieli bác bỏ bao nhiêu giả thuyết ở mức $0.05$?
:::

::: exercise exr:mltp-many-true {level=1}
Mọi giả thuyết đều đúng, các kiểm định độc lập, và mỗi kiểm định sai với xác suất $\alpha'$.

1. Cho $\alpha' = 0.05$. Từ bao nhiêu kiểm định trở lên thì xác suất có ít nhất một kết quả sai lớn hơn $0.9$?
2. Với $100$ kiểm định, $\alpha'$ nào làm cho xác suất này đúng bằng $0.05$? So sánh với giá trị của Bonferroni.
:::

::: exercise exr:mltp-all-true {level=1}
Chỉ ra rằng tỉ lệ phát hiện sai kỳ vọng và tỉ lệ sai lầm theo họ của một quy tắc bằng nhau nếu mọi giả thuyết đều đúng.
:::

::: exercise exr:mltp-coin {level=1}
Một quy tắc không xem dữ liệu. Quy tắc này bác bỏ cả $m$ giả thuyết với xác suất $q$, và trong trường hợp còn lại thì không bác bỏ giả thuyết nào. Tính tỉ lệ phát hiện sai kỳ vọng và tỉ lệ sai lầm theo họ của nó. Hai tỉ lệ này nói gì về quy tắc?
:::

::: exercise exr:mltp-closure-simes {level=2}
Cho $p_1 \le p_2 \le p_3$, và cho $\phi_I$ là kiểm định Simes cho các giá trị p có chỉ số trong $I$. Bao đóng bác bỏ những giả thuyết nào? So sánh với thủ tục Hochberg.
:::

::: exercise exr:mltp-opposite {level=2}
Hai giả thuyết đều đúng, $p_1$ có phân phối đều và $p_2 = 1 - p_1$. Tính tỉ lệ phát hiện sai kỳ vọng của @alg:mltp-bh với mỗi $q \in (0, 1]$. So sánh phần vượt quá lớn nhất của nó với @prop:mltp-simes-worst.
:::

::: exercise exr:mltp-two-tests {level=2}
Cho $Z \sim N(0, 1)$, $T_1 = Z$ và $T_2 = Z + \mu$ với $\mu \ge 0$, và $p_i = 1 - \Phi(T_i)$. Các giả thuyết nói rằng các kỳ vọng không vượt quá $0$. Tìm phân phối của tỉ lệ phát hiện sai của @alg:mltp-bh khi $\mu = 0$ và khi $\mu > 0$.
:::

::: exercise exr:mltp-storey-bias {level=2}
Giả sử các giá trị p đúng đều hợp lệ. Chỉ ra rằng $E \hat\pi > \frac{m_0}{m}$ trong @eq:mltp-share. Hiệu này lớn bao nhiêu nếu các giá trị p đúng có phân phối đều và $P(p_i > \lambda) = \varepsilon$ với mọi giá trị p còn lại?
:::

::: exercise exr:mltp-largest {level=2}
Cho $T_1, \ldots, T_{20}$ độc lập, $T_i \sim N(\theta_i, 1)$. Một bản báo cáo chỉ đưa ra khoảng cho tham số có ước lượng lớn nhất. Giả sử mọi $\theta_i = 0$. Khoảng $T_i \pm 1.96$ chứa tham số với xác suất nào? @thm:mltp-fcr cho khoảng nào với $q = 0.05$, và xác suất của khoảng đó là bao nhiêu?
:::

::: exercise exr:mltp-window {level=2}
Trong $10000$ thống kê, có $48$ thống kê thuộc khoảng $[2.9, 3.1]$. Một giả thuyết đúng cho phân phối $N(0, 1)$. Ước lượng tỉ lệ địa phương tại $3$ mà không dùng mô hình nào cho các hiệu ứng. Vì sao ước lượng này là thận trọng? So sánh nó với mô hình của @ex:mltp-two-groups.
:::

::: exercise exr:mltp-normal-simes {level=3}
Cho $X \sim N(\mu, \Sigma)$ trong $\mathbb{R}^m$ với $\Sigma_{ii} = 1$ và mọi $\Sigma_{ij} \ge 0$, cho $H_i$ là giả thuyết $\mu_i \le 0$, và $p_i = 1 - \Phi(X_i)$. Chỉ ra rằng thủ tục Hochberg kiểm soát tỉ lệ sai lầm theo họ. Cũng chỉ ra rằng điều này có thể không đúng khi $m = 2$ và $\Sigma_{12}$ âm.
:::

::: exercise exr:mltp-best-cut {level=3}
Trong mô hình hai nhóm, cho $f_0$ và $f_1$ là các mật độ của $N(0, 1)$ và $N(\mu, 1)$ với $\mu > 0$, đặt $p_i = 1 - \Phi(T_i)$, và cho $0 < q < 1$.

1. Chỉ ra rằng ngưỡng $\frac{q}{m} \max(R, 1)$ của @alg:mltp-bh hội tụ hầu chắc chắn đến một số $t^* \in (0, 1)$ khi $m \to \infty$.
2. Chỉ ra rằng quy tắc “bác bỏ nếu $p_i \le t^*$” có tỉ lệ biên $\pi_0 q$, và quy tắc này tìm ra nhiều hiệu ứng nhất trong mọi quy tắc có $E V \le \pi_0 q \, E R$.
:::

::: exercise exr:mltp-dense {level=3}
Cho $X_1, \ldots, X_m$ độc lập, $X_i \sim N(a_m, 1)$, với $a_m = 0$ dưới $H_0$ và $a_m = \sqrt c \, m^{-1/4}$ dưới $H_1$, $c > 0$. Cho $0 < \alpha < 1$ và $m \to \infty$.

1. Chỉ ra rằng lực của kiểm định theo giá trị lớn nhất tiến tới $\alpha$.
2. Chỉ ra rằng kiểm định bác bỏ khi $\sum X_i^2 > m + z_\alpha \sqrt{2m}$ có kích thước tiến tới $\alpha$ và có lực tiến tới $\Phi \big( \frac{c}{\sqrt 2} - z_\alpha \big)$.
:::

::: exercise exr:mltp-criticism {level=4 source=donohojin2004}
Trong bối cảnh của @thm:mltp-boundary, cho $r > \rho(\beta)$ và $p_i = 1 - \Phi(X_i)$. Xét kiểm định bác bỏ $H_0$ nếu $\mathrm{HC}^* > \ln m$. Chỉ ra rằng cả hai xác suất sai lầm tiến tới $0$. Gợi ý: dưới $H_0$, quá trình $\frac{N(t) - m t}{1 - t}$ là một martingale, trong đó $N(t)$ là số giá trị p không vượt quá $t$. Dưới $H_1$, hãy xét một ngưỡng $\sqrt{2 s \ln m}$ với $s = \min(4r, 1)$.
:::

::: exercise exr:mltp-factor {level=2 compute=true}
Cho $Z, \varepsilon_1, \ldots, \varepsilon_m$ độc lập và có phân phối $N(0, 1)$, và đặt $T_i = \mu_i + b_i Z + \sqrt{1 - b_i^2} \, \varepsilon_i$, với một kiểm định hai phía của $\mu_i = 0$. Với $96$ phần trăm các kiểm định, $(\mu_i, b_i) = (0, 0.3)$, với $1$ phần trăm thì $(2.4, -0.3)$, và với $3$ phần trăm thì $(4.4, -0.72)$, như trong [@dobriban2026]. Dùng `examples/P7/manytests` để tính tỉ lệ phát hiện sai kỳ vọng của @alg:mltp-bh với $q = 0.01$, trong giới hạn $m \to \infty$ và bằng mô phỏng với $m = 1000$, kèm theo sai số chuẩn. Có nhìn thấy phần vượt quá không?
:::

::: exercise exr:mltp-lean {level=2 lean=true}
Chứng minh @thm:mltp-closed trong Lean cho một họ hữu hạn. Tập `φ I` là biến cố kiểm định của `I` bác bỏ. Các tên hữu ích là `Finset.eq_empty_or_nonempty` và `MeasureTheory.measure_mono`.

```lean
example {Ω ι : Type*} [MeasurableSpace Ω] (P : MeasureTheory.Measure Ω)
    (α : ENNReal) (I₀ : Finset ι) (φ : Finset ι → Set Ω)
    (h : I₀.Nonempty → P (φ I₀) ≤ α) :
    P {ω | ∃ i ∈ I₀, ∀ I : Finset ι, i ∈ I → ω ∈ φ I} ≤ α := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:mltp-process để giải thích vì sao quy tắc của Benjamini và Hochberg bắt đầu từ giá trị p lớn nhất.
- **Thảo luận.** Một tạp chí chỉ nhận các bài báo có giá trị p nhỏ hơn $0.05$. Ở đây họ các kiểm định là gì?
- **Dự án.** Tìm một bài báo có bảng gồm ít nhất mười giá trị p. Áp dụng ba quy tắc của chương này cho bảng đó. Những kết quả nào còn lại?
