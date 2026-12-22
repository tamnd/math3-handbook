---
title: Bài tập
source: content/P1-probability/07-joint-distributions/exercises.md
source_hash: "9209570e"
translator: agent
reviewed_by: ""
---

::: exercise exr:jd-table-marginals {level=1}
Một cặp $(X, Y)$ có hàm khối xác suất đồng thời cho trong bảng dưới đây.

| | $X = 0$ | $X = 1$ | $X = 2$ |
| --- | --- | --- | --- |
| $Y = 0$ | 0.1 | 0.2 | 0.1 |
| $Y = 1$ | 0.2 | 0.3 | 0.1 |

1. Hãy tìm các hàm khối xác suất biên của $X$ và $Y$.
2. $X$ và $Y$ có độc lập không?
3. Hãy tìm $\mathbb{P}(X > Y)$ và $\operatorname{Cov}(X, Y)$.
:::

::: exercise exr:jd-cdf-rectangle {level=1}
Một cặp $(X, Y)$ với giá trị trong $[0, 1]^2$ có hàm phân phối đồng thời $F(x, y) = \frac12 xy(x + y)$ với $0 \le x, y \le 1$.

1. Hãy tìm hàm phân phối biên $F_X$.
2. Hãy tìm $\mathbb{P}(\frac12 < X \le 1, \ \frac12 < Y \le 1)$ bằng công thức hình chữ nhật của @thm:jd-joint-cdf-properties.
3. Hãy tính $\frac{\partial^2 F}{\partial x \, \partial y}$, và so sánh với @ex:jd-x-plus-y.
:::

::: exercise exr:jd-factor-check {level=1}
Với mỗi mật độ đồng thời, hãy tìm các mật độ biên và xét xem $X$ và $Y$ có độc lập không.

1. $f(x, y) = e^{-x-y}$ với $x, y > 0$.
2. $f(x, y) = 8xy$ với $0 < x < y < 1$.
3. $f(x, y) = \frac14 (1 + xy)$ với $-1 \le x, y \le 1$.
:::

::: exercise exr:jd-exponential-sum {level=2}
Cho $X$ và $Y$ độc lập với phân phối $\operatorname{Exp}(\lambda)$, có mật độ $\lambda e^{-\lambda x}$ với $x > 0$.

1. Hãy chứng minh bằng @thm:convolution-density rằng $X + Y$ có mật độ $\lambda^2 s e^{-\lambda s}$ với $s > 0$.
2. Hãy chứng minh bằng quy nạp rằng tổng của $n$ biến $\operatorname{Exp}(\lambda)$ độc lập có mật độ $\lambda^n s^{n-1} e^{-\lambda s} / (n-1)!$ với $s > 0$, mật độ gamma của @def:gamma-law.
3. Một bóng đèn có tuổi thọ $\operatorname{Exp}(1)$ tính theo năm, và có một bóng đèn dự phòng. Hãy tìm xác suất để hai bóng đèn cùng nhau dùng được hơn 3 năm.
:::

::: exercise exr:jd-indicator-covariance {level=2}
Một cái bình có $N$ quả bóng, trong đó $K$ quả màu đỏ. Rút $n \le N$ quả bóng không hoàn lại, và cho $I_i$ là biến chỉ thị của biến cố lần rút thứ $i$ ra bóng đỏ, với $p = K/N$.

1. Hãy chứng tỏ rằng $\mathbb{P}(I_i = 1) = p$ và $\mathbb{P}(I_i = 1, I_j = 1) = \frac{K(K-1)}{N(N-1)}$ với $i \ne j$.
2. Hãy tìm $\operatorname{Cov}(I_i, I_j)$ với $i \ne j$. Vì sao nó âm?
3. Hãy suy ra phương sai $np(1-p) \frac{N-n}{N-1}$ của phân phối siêu bội từ @thm:variance-of-sum.
:::

::: exercise exr:jd-min-max {level=2}
Cho $U$ và $V$ độc lập và có phân phối đều trên $[0, 1]$, và cho $m = \min(U, V)$ và $M = \max(U, V)$.

1. Hãy tìm $\mathbb{E}[m]$ và $\mathbb{E}[M]$ bằng mật độ của @ex:jd-min-max-density.
2. Hãy chứng tỏ rằng $mM = UV$, và tìm $\operatorname{Cov}(m, M)$.
3. Hãy tìm $\operatorname{Var}(m)$ và $\rho(m, M)$.
:::

::: exercise exr:jd-binomial-sum {level=2}
Cho $X \sim \operatorname{Bin}(m, p)$ và $Y \sim \operatorname{Bin}(n, p)$ độc lập.

1. Hãy chứng minh rằng $X + Y \sim \operatorname{Bin}(m + n, p)$ bằng @prop:jd-convolution-pmf và đẳng thức $\sum_k \binom{m}{k} \binom{n}{j-k} = \binom{m+n}{j}$.
2. Hãy chứng minh đẳng thức này bằng cách đếm số cách chọn $j$ người từ $m$ phụ nữ và $n$ nam giới.
3. Hãy giải thích kết quả bằng $m + n$ phép thử độc lập.
:::

::: exercise exr:jd-lean-covariance {level=2 lean=true}
Trong Mathlib, `cov[X, Y; μ]` là hiệp phương sai, và `ProbabilityTheory.IndepFun.covariance_eq_zero` là phần 4 của @prop:jd-covariance-rules. Hãy hoàn thành chứng minh. Sau đó hãy giải thích các giả thiết `MemLp X 2 μ` và `MemLp Y 2 μ` bằng ngôn ngữ của chương này.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {X Y : Ω → ℝ}
    (h : IndepFun X Y μ) (hX : MemLp X 2 μ) (hY : MemLp Y 2 μ) :
    cov[X, Y; μ] = 0 := by
  sorry
```
:::

::: lean exr:jd-lean-covariance
:::

::: exercise exr:jd-bertrand-sim {level=2 compute=true}
Bài tập này dùng gói `examples/P1/bertrand`.

1. Hãy chạy `Simulate` cho ba mô hình với $10^6$ dây cung, và so sánh kết quả với bảng của @sec:jd-change-of-variables.
2. Hãy thêm một mô hình thứ tư: chọn một điểm có phân phối đều trong hình tròn và một hướng có phân phối đều trong $[0, \pi)$, một cách độc lập, và lấy dây cung đi qua điểm đó theo hướng này. Hãy ước lượng xác suất có một dây cung dài.
3. Hãy chứng tỏ rằng trong mô hình thứ tư, khoảng cách từ dây cung đến tâm là $R \lvert \sin \Phi \rvert$. Ở đây $R$ là khoảng cách từ điểm đến tâm và $\Phi$ là góc giữa hướng và bán kính. Hãy tính chính xác xác suất có một dây cung dài, và so sánh với phần 2.
:::

::: exercise exr:jd-convolution-general {level=3}
Cho $(X, Y)$ có một mật độ đồng thời $f$, không nhất thiết là một tích.

1. Hãy chứng minh rằng $S = X + Y$ có mật độ $f_S(s) = \int_{-\infty}^{\infty} f(x, s - x) \, dx$. Hãy làm theo chứng minh của @thm:convolution-density.
2. Với $f(x, y) = x + y$ trên $[0, 1]^2$, hãy chứng tỏ rằng $f_S(s) = s^2$ với $0 \le s \le 1$ và $f_S(s) = s(2 - s)$ với $1 \le s \le 2$.
3. Hãy kiểm tra rằng tích phân của $f_S$ bằng 1, và tìm $\mathbb{E}[S]$ bằng hai cách.
:::

::: exercise exr:jd-uncorrelated-dependent {level=3}
1. Cho $\Theta$ có phân phối đều trên $[0, 2\pi)$, $X = \cos \Theta$ và $Y = \sin \Theta$. Hãy chứng tỏ rằng $X$ và $Y$ không tương quan và phụ thuộc nhau.
2. Cho $X$ và $Y$ mỗi biến chỉ nhận hai giá trị. Hãy chứng minh rằng nếu $X$ và $Y$ không tương quan thì chúng độc lập.
3. Hãy tìm hai biến, mỗi biến nhận ba giá trị, không tương quan và phụ thuộc nhau.
:::

::: exercise exr:jd-ratio-cauchy {level=3}
(Liên kết với N2, không bắt buộc.) Cho $X$ và $Y$ độc lập và có phân phối chuẩn tắc.

1. Hãy viết $(X, Y)$ trong tọa độ cực như trong @sec:jd-change-of-variables. Hãy chứng tỏ rằng $Y / X = \tan \Theta$, với $\Theta$ có phân phối đều trên $[0, 2\pi)$.
2. Hãy suy ra rằng $Y / X$ có mật độ Cauchy $\frac{1}{\pi (1 + t^2)}$ của @def:cauchy-law.
3. Phân phối Cauchy không có kỳ vọng. Hãy giải thích vì sao tỉ số của hai biến có kỳ vọng lại có thể không có kỳ vọng.
:::

::: exercise exr:jd-ellipse-probability {level=3}
(Liên kết với N2, không bắt buộc.) Cho $(X, Y)$ có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $\rho$, và cho $c > 0$.

1. Cho $W = (Y - \rho X) / \sqrt{1 - \rho^2}$. Hãy chứng tỏ rằng $X$ và $W$ độc lập và có phân phối chuẩn tắc, bằng phần 3 của @prop:jd-bivariate-normal.
2. Hãy chứng tỏ rằng $x^2 - 2\rho xy + y^2 = (1 - \rho^2)(x^2 + w^2)$ với $w = (y - \rho x)/\sqrt{1 - \rho^2}$.
3. Hãy chứng minh bằng tọa độ cực rằng elip $x^2 - 2\rho xy + y^2 \le (1 - \rho^2) c$ có xác suất $1 - e^{-c/2}$.
4. Hãy tìm các giá trị của $c$ ứng với các xác suất $0.25$, $0.5$, $0.75$ và $0.95$ của @fig:jd-bivariate-normal-contours.
:::

::: exercise exr:jd-bertrand {level=4 source=bertrand1889}
Năm 1889, Joseph Bertrand hỏi xác suất để một dây cung ngẫu nhiên của một đường tròn dài hơn cạnh của tam giác đều nội tiếp, và đưa ra ba câu trả lời [@bertrand1889].

1. Với đường tròn đơn vị, hãy tìm hàm phân phối của độ dài $L$ của dây cung trong mỗi mô hình trong ba mô hình của @sec:jd-change-of-variables. Hãy kiểm tra các độ dài trung bình $4/\pi$, $\pi/2$ và $4/3$.
2. Năm 1973, Edwin Jaynes lập luận rằng bài toán có một câu trả lời khi nó mô tả những cọng rơm được ném lên một đường tròn từ xa [@jaynes1973]. Hãy đọc lập luận của ông và giải thích ông tìm ra mô hình nào, và ông đòi hỏi tính bất biến nào.
3. Hãy ném một que 50 lần lên một đường tròn vẽ trên giấy, và ghi lại những dây cung nào là dài. Số liệu của bạn ủng hộ mô hình nào?
:::

## Cùng trao đổi

- Thảo luận với một người bạn: một tờ báo đưa tin về hệ số tương quan 0.3 giữa số giờ ngủ và điểm số của học sinh. Con số này nói lên điều gì, và nó không nói lên điều gì?
- Giải thích nghịch lý Bertrand cho một người không biết gì về xác suất. Bài toán được đặt ra không tốt, hay ba câu trả lời là câu trả lời cho ba câu hỏi khác nhau?
- Dự án nhỏ: vẽ chiều cao đã được công bố của con cái theo chiều cao trung bình của cha mẹ chúng. Bạn có thấy hiện tượng hồi quy về trung bình của @sec:jd-bivariate-normal không?
