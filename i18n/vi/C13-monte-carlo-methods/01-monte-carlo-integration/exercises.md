---
title: "Bài tập"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/exercises.md
source_hash: "58e85442"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcin-exp-interval {level=1}
Một mẫu gồm $n = 100$ điểm đều $U_i$ cho các giá trị $e^{U_i}$ có trung bình $1.7254$ và độ lệch chuẩn mẫu $s_n = 0.4776$. Hãy cho khoảng 95% của $\int_0^1 e^x \, dx$. Khoảng đó có chứa $e - 1$ không?
:::

::: exercise exr:mcin-quarter-variance {level=1}
Gọi $p$ là diện tích của phần tư hình tròn và $Y$ là hàm chỉ thị của @sec:mcin-opening. Chỉ ra rằng $\operatorname{Var} Y = p(1 - p)$ và $\operatorname{Var}(4\bar{Y}_n) = 16 p(1 - p)/n$. Với $n$ nào thì $4\bar{Y}_n$ có căn sai số bình phương trung bình $10^{-4}$?
:::

::: exercise exr:mcin-halve {level=1}
Một lần chạy với $n$ mẫu cho một khoảng có nửa độ rộng $w$. Khoảng bao nhiêu mẫu cho nửa độ rộng $w/2$? Bao nhiêu mẫu cho thêm một chữ số đúng?
:::

::: exercise exr:mcin-chebyshev-n {level=1}
Dùng @eq:mcin-chebyshev để tìm $n$ với $\varepsilon = 0.01$, $\delta = 0.05$ và $\sigma = 1$. Hãy so sánh nó với $z^2\sigma^2/\varepsilon^2$.
:::

::: exercise exr:mcin-hoeffding-clt {level=2}
Cho $f$ là một hàm chỉ thị và $\varepsilon = 0.01$. Hãy tìm $n$ của @eq:mcin-hoeffding và giá trị $z^2/(4\varepsilon^2)$ của định lý giới hạn trung tâm với $\delta = 0.05$ và với $\delta = 10^{-6}$, trong đó $z = \Phi^{-1}(1 - \delta/2)$. Chỉ ra rằng tỉ số của chúng là $2\ln(2/\delta)/z^2$. Dùng $1 - \Phi(x) \le \frac{1}{2} e^{-x^2/2}$ với $x \ge 0$ để chỉ ra rằng tỉ số này ít nhất bằng 1.
:::

::: exercise exr:mcin-sample-variance {level=2}
Cho $\pi(f^2) < \infty$. Chỉ ra rằng $\mathbb{E} s_n^2 = \sigma^2$. Hãy tìm độ chệch của $\frac{n-1}{n} s_n^2$.
:::

::: exercise exr:mcin-power-singularity {level=2}
Cho $f(x) = x^{-a}$ trên $(0, 1]$ với $\frac{1}{2} \le a < 1$, và $\pi$ là phân phối đều. Chỉ ra rằng $\pi(f) = 1/(1 - a)$ và $\pi(f^2) = \infty$. Chỉ ra rằng $\mathbb{P}(f(X) > t) = t^{-1/a}$ với $t \ge 1$, và $\mathbb{P}(\max_{i \le n} f(X_i) > n^a) \to 1 - e^{-1}$. Hãy giải thích sai số bậc $n^{a-1}$ mà bảng của @sec:mcin-crude cho thấy với $a = 3/4$.
:::

::: exercise exr:mcin-mom-levels {level=2}
Cho $\delta \in (0, 1)$, $k = \lceil 8\ln(1/\delta) \rceil$ và $n = km$. Chỉ ra rằng trung vị của các trung bình lệch quá $2\sigma\sqrt{(8\ln(1/\delta) + 1)/n}$ với xác suất không quá $\delta$. Với $n = 1000$, $\sigma = 1$ và $\delta = 10^{-3}$, hãy tìm $k$, $m = \lfloor n/k \rfloor$ và bán kính.
:::

::: exercise exr:mcin-hit-or-miss {level=2}
Gọi $p$ là diện tích của phần tư hình tròn. Ước lượng trúng-trượt dùng hai số đều cho mỗi mẫu và hàm chỉ thị của @sec:mcin-opening. Ước lượng giá trị trung bình dùng một số đều $U$ và giá trị $\sqrt{1 - U^2}$. Chỉ ra rằng cả hai đều không chệch. Hãy tìm cả hai phương sai và cả hai phương sai nhân chi phí, với công việc đếm bằng số các số đều. Ước lượng nào thắng, và thắng bao nhiêu lần tính theo số các số đều?
:::

::: exercise exr:mcin-relative-error {level=2}
Chứng minh @eq:mcin-relative-error. Sau đó chỉ ra rằng $\mathbb{P}(\text{không trúng lần nào}) \ge 1 - np$, nên một lần chạy với $n \le 1/(10p)$ không trúng lần nào với xác suất ít nhất $0.9$. Hãy tính xác suất này với $p = 10^{-6}$ và $n = 10^5$.
:::

::: exercise exr:mcin-one-dimension {level=2}
Cho $d = 1$.

1. Chỉ ra rằng các hàm lều của @thm:mcin-bakhvalov-lower cho chặn $1/(16n)$.
2. Cho $x_1, \dots, x_n$ là các nút của một quy tắc, và gọi $g(x)$ là khoảng cách từ $x$ tới nút gần nhất. Chỉ ra rằng $g \in F_1$ và $\int_0^1 g \ge 1/(4n)$, nên $e(Q, F_1) \ge 1/(4n)$.
3. Chỉ ra rằng công thức trung điểm với các nút $(2i - 1)/(2n)$ và các trọng số $1/n$ có $e(Q, F_1) \le 1/(4n)$.
:::

::: exercise exr:mcin-t3-coverage {level=2 compute=true}
Rút phân phối Student $t_3$ dưới dạng $Z/\sqrt{(G_1^2 + G_2^2 + G_3^2)/3}$ từ bốn số chuẩn tắc. Dùng `Welford` và `Interval` của examples/C13/mcint để ước lượng độ phủ của khoảng 95% cho kỳ vọng 0 tại $n = 10$, $100$ và $1000$, mỗi trường hợp với ít nhất $2 \cdot 10^4$ lần chạy có hạt giống. Định lý nào trong @thm:mcin-clt-interval và @prop:mcin-berry-esseen áp dụng được?
:::

::: exercise exr:mcin-midpoint-lipschitz {level=3}
Chỉ ra rằng công thức trung điểm dạng tích với $k^d$ nút có $e(Q, F_d) \le 1/(2k)$. Sau đó gọi $F_d'$ là lớp các hàm $f$ thỏa $\lvert f(x) - f(y) \rvert \le \sum_j \lvert x_j - y_j \rvert$. Chỉ ra rằng $e(Q, F_d') \le d/(4k)$.
:::

::: exercise exr:mcin-stratified-one {level=3}
Cho $d = 1$, và cho $X_i$ có phân phối đều trên $[(i - 1)/n, i/n]$, độc lập với $i = 1, \dots, n$. Chỉ ra rằng $Q(f) = \frac{1}{n} \sum_i f(X_i)$ đúng chính xác trên các hằng số và không chệch, và căn sai số bình phương trung bình của nó không quá $n^{-3/2}/\sqrt{12}$ với mọi $f \in F_1$.
:::

::: exercise exr:mcin-randomized-lower {level=3 source=novak2016}
Cho $Q$ là một quy tắc ngẫu nhiên hóa với $n$ nút như trong @def:mcin-randomized-rule. Chỉ ra rằng

$$ e_{\mathrm{ran}}(Q, F_d) \ge \frac{n^{-1/2 - 1/d}}{(d + 1) \, 2^{d + 3 + 1/d}} . $$

Hãy dùng lưới của @thm:mcin-bakhvalov-lower, một hàm lều trên mỗi hình lập phương, và các dấu ngẫu nhiên độc lập trên các hàm lều.
:::

::: exercise exr:mcin-lean-variance {level=2 lean=true}
Chứng minh trong Lean rằng trung bình của $n$ biến độc lập có phương sai $s$ thì có phương sai $s/n$. Dùng `ProbabilityTheory.IndepFun.variance_sum` và `ProbabilityTheory.variance_const_mul`.

```lean
open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)]
    (n : ℕ) (hn : 0 < n) (Y : ℕ → Ω → ℝ) (s : ℝ) (hL : ∀ i, MemLp (Y i) 2)
    (hind : Pairwise fun i j => IndepFun (Y i) (Y j)) (hvar : ∀ i, variance (Y i) volume = s) :
    variance (fun ω => (1 / (n : ℝ)) * ∑ i ∈ Finset.range n, Y i ω) volume = s / n := by
  sorry
```
:::

## Cùng trao đổi

- Hãy nói với một người bạn vì sao sai số Monte Carlo không phụ thuộc vào số chiều, và vì sao điều này không làm Monte Carlo trở nên tốt trong một chiều. Dùng bảng của @sec:mcin-opening.
- Một đồng nghiệp báo cáo “$\theta = 0.4213$, độ tin cậy 95%” sau một lần chạy. Còn thiếu gì, và $0.95$ có nghĩa là gì?
- Bạn tin cái nào hơn: một khoảng từ @thm:mcin-clt-interval hay một bán kính từ @prop:mcin-median-of-means? Khi nào bạn sẽ báo cáo cả hai?
- *Dạy lại cho người khác.* Vẽ @fig:mcin-bumps lên bảng. Giải thích vì sao quy tắc chỉ thấy các số 0, và vì sao một lưới có số ô gấp đôi số nút để trống một nửa số ô.
- Dự án: Với phần tư hình tròn, chạy quy tắc đơn giản với $n_0 = 2, 5, 10, 30$ và $\varepsilon = 0.05$. Vẽ độ phủ theo $n_0$, và tìm $n_0$ nhỏ nhất cho độ phủ trên $0.93$.
