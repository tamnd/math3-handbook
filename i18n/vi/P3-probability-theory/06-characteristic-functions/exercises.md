---
title: Bài tập
source: content/P3-probability-theory/06-characteristic-functions/exercises.md
source_hash: "14b17853"
translator: agent
reviewed_by: ""
---

::: exercise exr:chf-die {level=1}
Cho $X$ là số chấm của một con xúc xắc cân đối, có phân phối đều trên $\{1, \ldots, 6\}$.

1. Viết $\varphi_X(t)$ dưới dạng một tổng, và dưới dạng một phân thức khi $e^{it} \ne 1$.
2. Tính $\varphi_X(\pi)$ và $\varphi_X(2\pi)$, và giải thích giá trị thứ hai.
3. Dùng @thm:chf-moments để tìm $\mathbb{E} X$ từ $\varphi_X'(0)$.
:::

::: exercise exr:chf-poisson-sum {level=1}
Cho $X$ và $Y$ độc lập và có phân phối Poisson với kỳ vọng $\lambda$ và $\kappa$.

1. Chứng minh rằng $X + Y$ có phân phối Poisson với kỳ vọng $\lambda + \kappa$.
2. Tìm hàm đặc trưng của $X - Y$. $X - Y$ có phân phối Poisson không?
:::

::: exercise exr:chf-conjugate {level=1}
Cho $X$ và $X'$ độc lập, có cùng phân phối và cùng hàm đặc trưng $\varphi$.

1. Chứng tỏ rằng $X - X'$ có hàm đặc trưng $\lvert \varphi \rvert^2$, một hàm thực và lớn hơn hoặc bằng $0$.
2. Với $X$ có phân phối Bernoulli($p$), chứng tỏ rằng $\lvert \varphi(t) \rvert^2 = 1 - 2p(1 - p)(1 - \cos t)$, và tìm trực tiếp phân phối của $X - X'$.
:::

::: exercise exr:chf-normal-series {level=2}
Cho $Z$ có phân phối chuẩn tắc.

1. Khai triển $e^{-t^2/2}$ thành chuỗi lũy thừa theo $t$.
2. Dùng @thm:chf-moments để chứng tỏ rằng $\mathbb{E} Z^{2k} = \frac{(2k)!}{2^k k!}$ và $\mathbb{E} Z^{2k+1} = 0$ với $k \ge 0$. Kiểm tra các giá trị $1$, $3$ và $15$ với $k = 1, 2, 3$.
:::

::: exercise exr:chf-symmetric {level=2}
1. Chứng minh rằng $\varphi_X$ là hàm thực khi và chỉ khi $X$ và $-X$ có cùng phân phối, và khi đó $\varphi_X(t) = \mathbb{E}[\cos tX]$.
2. Tìm mọi phân phối trên $\{-1, 0, 1\}$ có hàm đặc trưng thực, và viết ra hàm đặc trưng đó.
:::

::: exercise exr:chf-gamma {level=2}
Cho $r \ge 1$ là một số nguyên và $\lambda > 0$, và cho $X$ là tổng của $r$ biến mũ độc lập với cường độ $\lambda$.

1. Chứng tỏ rằng $\varphi_X(t) = \big(\lambda / (\lambda - it)\big)^r$.
2. Dùng @thm:chf-moments để chứng tỏ rằng $\mathbb{E} X = r/\lambda$ và $\mathbb{E} X^2 = r(r + 1)/\lambda^2$.
:::

::: exercise exr:chf-cauchy-stable {level=2}
Cho $X_1, \ldots, X_n$ độc lập và có phân phối Cauchy chuẩn tắc, và cho $a_1, \ldots, a_n > 0$.

1. Chứng tỏ rằng $a_1 X_1 + \cdots + a_n X_n$ có phân phối của $(a_1 + \cdots + a_n) X_1$.
2. Suy ra rằng trung bình $(X_1 + \cdots + X_n)/n$ có phân phối Cauchy chuẩn tắc với mọi $n$, và giải thích @ex:slaw-cauchy-means.
:::

::: exercise exr:chf-lattice {level=2}
Cho $t_0 \ne 0$. Chứng minh rằng $\lvert \varphi_X(t_0) \rvert = 1$ khi và chỉ khi có một số thực $a$ sao cho $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ hầu chắc chắn. Dùng $\varphi_X(t_0) = e^{i\theta}$ và kỳ vọng của $1 - \cos(t_0 X - \theta)$.
:::

::: exercise exr:chf-not-cf {level=2}
Thừa nhận kết quả của @exr:chf-second-derivative. Chứng tỏ rằng $g(t) = e^{-t^4}$ không phải là một hàm đặc trưng, mặc dù $g$ liên tục, $g(0) = 1$ và $0 < g \le 1$. Trước hết hãy tìm $g''(0)$.
:::

::: exercise exr:chf-atoms-sum {level=3}
Cho $X$ có phân phối $\mu$ và hàm đặc trưng $\varphi$.

1. Dùng @exr:chf-conjugate và @prop:chf-atoms để chứng minh rằng
$$ \sum_{a} \mu(\{a\})^2 = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} \lvert \varphi(t) \rvert^2 \, dt , $$
trong đó tổng lấy trên các nguyên tử của $\mu$.
2. Suy ra rằng $\mu$ không có nguyên tử khi và chỉ khi giới hạn bằng $0$. Kiểm tra điều này với phân phối Bernoulli của @exr:chf-conjugate và với phân phối chuẩn tắc.
:::

::: exercise exr:chf-levy-uniform {level=3}
Cho $\mu_n \Rightarrow \mu$ trên $\mathbb{R}$, với các hàm đặc trưng $\varphi_n$ và $\varphi$. Chứng minh rằng $\varphi_n \to \varphi$ đều trên mỗi khoảng $[-K, K]$.

1. Chứng tỏ rằng $\lvert \varphi_n(t) - \varphi_n(s) \rvert \le a \lvert t - s \rvert + 2 \mu_n(\{ \lvert x \rvert > a \})$ với $a > 0$.
2. Dùng tính chặt của dãy (phần 2 của @thm:wconv-prokhorov) và một lưới hữu hạn của $[-K, K]$.
:::

::: exercise exr:chf-mgf-moments {level=3}
Cho $X$ có mọi mômen hữu hạn, với $m_k = \mathbb{E} \lvert X \rvert^k$, và giả sử rằng $m_k / k! \le C h^{-k}$ với mọi $k$, với các hằng số $C$ và $h > 0$.

1. Áp dụng @prop:chf-taylor-bound với $x = yX$, nhân với $e^{it_0 X}$ và lấy kỳ vọng, để chứng tỏ rằng $\varphi_X(t_0 + y) = \sum_k \varphi_X^{(k)}(t_0) y^k / k!$ với $\lvert y \rvert < h$.
2. Suy ra, như trong @prop:chf-mgf-uniqueness, rằng mọi $Y$ với $\mathbb{E} Y^k = \mathbb{E} X^k$ với mọi $k$ đều có phân phối của $X$.
3. Kiểm tra điều kiện này với phân phối chuẩn tắc, và chứng tỏ rằng nó không thỏa với phân phối lôga chuẩn của @ex:chf-lognormal-twins.
:::

::: exercise exr:chf-polya-general {level=3}
Tiêu chuẩn Pólya. Cho $g$ là một hàm chẵn liên tục với $g(0) = 1$, lồi và không tăng trên $[0, \infty)$, với $g(t) \to 0$ khi $t \to \infty$.

1. Trước hết giả sử rằng $g$ tuyến tính trên mỗi khoảng $[s_{j-1}, s_j]$ với $0 = s_0 < s_1 < \cdots < s_m$, và bằng $0$ trên $[s_m, \infty)$. Cho $c_j \ge 0$ là lượng tăng của hệ số góc tại $s_j$. Chứng tỏ rằng $g(t) = \sum_j c_j s_j (1 - \lvert t \rvert / s_j)_+$ và rằng $\sum_j c_j s_j = 1$.
2. Với $g$ tổng quát, cho $g_m$ là hàm trùng với $g$ tại các điểm $k/m$, $0 \le k \le m^2$, tuyến tính giữa các điểm đó, rồi tiếp tục với hệ số góc cuối cùng của nó cho đến khi đạt $0$. Chứng tỏ rằng $g_m$ như ở phần 1 và rằng $g_m \to g$ tại mỗi điểm.
3. Kết luận bằng @prop:chf-polya và @thm:chf-levy-continuity rằng $g$ là một hàm đặc trưng. Áp dụng điều này cho $e^{-\lvert t \rvert^a}$ với $0 < a \le 1$.
:::

::: exercise exr:chf-second-derivative {level=3}
Giả sử rằng $\varphi_X$ khả vi hai lần tại $0$.

1. Chứng tỏ rằng $\frac{2 - \varphi(h) - \varphi(-h)}{h^2} = \mathbb{E}\Big[ \frac{2(1 - \cos hX)}{h^2} \Big]$ và rằng biểu thức này dần tới $-\varphi''(0)$ khi $h \to 0$.
2. Dùng bổ đề Fatou (@thm:mct-fatou) để chứng minh $\mathbb{E} X^2 \le -\varphi''(0) < \infty$, rồi chứng minh $\mathbb{E} X^2 = -\varphi''(0)$.
:::

::: exercise exr:chf-levy-1925 {level=4 source=levy1925}
Đọc chương về hàm đặc trưng trong cuốn sách năm 1925 của Lévy. Tìm công thức nghịch đảo của ông và dạng định lý liên tục của ông. Ông đòi hỏi tính liên tục của giới hạn tại $0$, hay sự hội tụ đều gần $0$? So sánh với @thm:chf-inversion và @thm:chf-levy-continuity, và giải thích phiên bản nào mạnh hơn.
:::

::: exercise exr:chf-cramer-wold-1936 {level=4 source=cramerwold1936}
Đọc bài báo năm 1936 của Cramér và Wold. Tìm phát biểu mà ngày nay được gọi là phương pháp Cramér-Wold, và bài toán đã dẫn họ đến phát biểu đó. So sánh chứng minh của họ với chứng minh của @thm:chf-cramer-wold, chứng minh dùng tính chặt và @thm:wconv-prokhorov.
:::

::: exercise exr:chf-three-uniforms {level=2 compute=true}
Cho $U_1$, $U_2$ và $U_3$ độc lập và có phân phối đều trên $[0, 1]$.

1. Chứng tỏ rằng mật độ của $U_1 + U_2 + U_3$ là bậc hai từng khúc: $x^2/2$ trên $[0, 1]$, $(-2x^2 + 6x - 3)/2$ trên $[1, 2]$ và $(3 - x)^2/2$ trên $[2, 3]$.
2. Dùng @alg:chf-inversion với $\varphi(t) = \big((e^{it} - 1)/(it)\big)^3$ để tính sai lệch lớn nhất so với mật độ này trên $[-0.5, 3.5]$ với $T = 5$, $20$ và $100$.
3. Chứng minh rằng phần cắt bỏ gây sai số không quá $4/(\pi T^2)$, và so sánh các sai lệch với các sai lệch trong ví dụ mở đầu của @sec:chf-inversion. Vì sao chúng giảm nhanh hơn?
:::

::: exercise exr:chf-lean {level=2 lean=true}
Trong Mathlib, `MeasureTheory.charFun μ t` là hàm đặc trưng $\int e^{i \langle x, t \rangle} \, d\mu(x)$ của một độ đo $\mu$ trên một không gian tích trong thực. Chứng minh phần 1 của @prop:chf-basic: $\varphi(0) = 1$ và $\lvert \varphi(t) \rvert \le 1$ với một độ đo xác suất trên $\mathbb{R}$. Hãy tìm các bổ đề `charFun_zero` và `norm_charFun_le_one`.

```lean
open MeasureTheory

example (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ) :
    charFun μ 0 = 1 ∧ ‖charFun μ t‖ ≤ 1 := by
  sorry
```
:::
