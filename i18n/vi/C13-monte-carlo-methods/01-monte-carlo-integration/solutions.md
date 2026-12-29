---
title: "Lời giải"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/solutions.md
source_hash: "2c25266e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcin-opening

1. Căn sai số bình phương trung bình là $4\sigma/\sqrt{n} = 4\sqrt{0.168548}/100 = 0.0164$. Để có $10^{-4}$, ta cần $n = 16 \cdot 0.168548/10^{-8} = 2.70 \cdot 10^8$ điểm.
2. $k^6 \le 10^6$ cho $k = 10$ điểm trên mỗi trục.
3. Hàm này là tích của các hàm bậc 1, mỗi hàm theo một biến. Công thức trung điểm một biến đúng chính xác trên bậc 1, và cả tích phân lẫn công thức dạng tích đều tách thành tích của các thừa số một biến.
:::

::: answer chk:mcin-crude

1. Với $\pi$ là phân phối đều trên $[0, 2]$, $\pi(f) = \frac{1}{2}\int_0^2 f(x) \, dx$. Vậy $f(x) = 2\sin^2(x^3)$.
2. Ước lượng hội tụ hầu chắc chắn khi $a < 1$, lúc đó $\pi(f) < \infty$. Phương sai hữu hạn khi $a < 1/2$.
3. $\sigma^2/n = 10^{-4}$ cho $n = 4/10^{-4} = 40\,000$.
:::

::: answer chk:mcin-clt

1. $2.31 \pm 1.96 \cdot 1.2/20 = 2.31 \pm 0.1176$, nên khoảng là $[2.1924, 2.4276]$.
2. Biến cố “$\theta$ nằm trong khoảng” bằng $\{(G_n, R_n) \in C\}$ kể cả khi $s_n = 0$. Biến $T_n$ chia cho $s_n$, nên một chứng minh dùng $T_n$ phải xét riêng trường hợp $s_n = 0$, và ở đó quy ước $T_n = 0$ không khớp với biến cố.
3. Ta cần $9.6881/\sqrt{n} \le 0.01$, nên $n \ge 938\,601$.
:::

::: answer chk:mcin-nonasymptotic

1. $n \ge 16 \ln(200)/(2 \cdot 0.01) = 4238.7$, nên $n = 4239$.
2. $B_j$ chỉ là hàm của các mẫu trong nhóm $j$. Các nhóm là những tập rời nhau gồm các mẫu độc lập, nên các hàm của những nhóm khác nhau thì độc lập.
3. $k = \lceil 8\ln(10^6) \rceil = \lceil 110.5 \rceil = 111$.
:::

::: answer chk:mcin-cost

1. Các phương sai nhân chi phí là $4 \cdot 1 = 4$ và $1 \cdot 3 = 3$. Chọn phương pháp 2.
2. $n = (1 - 10^{-3})/(10^{-3} \cdot 10^{-2}) = 99\,900$.
3. Khi không trúng lần nào, $\hat{\theta}_n = 0$ và $s_n = 0$, nên khoảng là điểm 0. Định lý là một phát biểu về giới hạn, và nó không nói gì khi $np$ nhỏ.
:::

::: answer chk:mcin-dimension

1. Một nút nằm trong phần trong của nhiều nhất một hình lập phương, nên nhiều nhất $n$ hình lập phương chứa nút. Vì $k^d \ge 2n$, ít nhất $k^d - n \ge k^d/2$ hình lập phương là trống.
2. $5^3 = 125 < 200 \le 216 = 6^3$, nên $k = 6$. Khi đó $\lvert J \rvert \ge 116$ và cận là $116/(8 \cdot 6^4) = 116/10368 = 0.011188$.
3. Có. Chứng minh chỉ dùng $Q(f) = 0$, điều này đúng với mọi trọng số.
:::

::: answer chk:mcin-sequential

1. $s_2 = 0$ khi và chỉ khi $Y_1 = Y_2$, biến cố này có xác suất $p^2 + (1 - p)^2$. Khi đó $z s_2 = 0 \le \varepsilon\sqrt{2}$, và quy tắc dừng tại $n = 2$.
2. Quy tắc chỉ dừng khi $z^2(s_n^2 + 1/n) \le n\varepsilon^2$. Vì $s_n^2 \ge 0$, điều này cho $z^2/n \le n\varepsilon^2$, nên $n \ge z/\varepsilon$.
3. Khoảng $C = 1.96^2 \cdot 4/10^{-4} = 153\,664$ mẫu.
:::

::: answer chk:mcin-randomized

1. Một hằng số $c$ có $\int c^2 = c^2 < \infty$ và $\operatorname{Var} c = c^2 - c^2 = 0 \le 1$.
2. Sai số tại $c$ là $c - nc/(n + 1) = c/(n + 1)$. Vì $c$ tùy ý, sai số trên $G_d$ là vô hạn. Điều này phù hợp với phần 2 của @prop:mcin-randomized-error, vì $\sum_i W_i \ne 1$.
3. Bước cuối của chuỗi bất đẳng thức Cauchy-Schwarz. Nó cần $m \le n \le N$, vì $g$ chỉ giảm trên $[1, N]$.
:::

::: answer chk:mcin-next

1. Tính độc lập của các mẫu.
2. Phương sai nhân chi phí, theo @prop:mcin-efficiency.
:::

## Bài tập

::: solution exr:mcin-exp-interval
Sai số chuẩn là $0.4776/10 = 0.04776$, và $1.96 \cdot 0.04776 = 0.0936$. Khoảng là $[1.6318, 1.8190]$. Nó chứa $e - 1 = 1.718282$.
:::

::: solution exr:mcin-quarter-variance
$Y^2 = Y$, nên $\operatorname{Var} Y = p - p^2 = p(1 - p)$. Theo @prop:mcin-consistency, $\operatorname{Var}\bar{Y}_n = p(1 - p)/n$, và thừa số 4 nhân phương sai lên 16 lần. Căn sai số bình phương trung bình bằng $10^{-4}$ khi $n = 16 \cdot 0.168548/10^{-8} = 2.70 \cdot 10^8$.
:::

::: solution exr:mcin-halve
Nửa độ rộng xấp xỉ $z\sigma/\sqrt{n}$. Giảm độ rộng đi một nửa cần $4n$ mẫu. Thêm một chữ số chia độ rộng cho 10 và cần $100n$ mẫu.
:::

::: solution exr:mcin-chebyshev-n
$n \ge \sigma^2/(\delta\varepsilon^2) = 1/(0.05 \cdot 10^{-4}) = 200\,000$. Định lý giới hạn trung tâm gợi ý $1.959964^2/10^{-4} = 38\,415$, ít hơn khoảng 5 lần, nhưng không có bảo đảm.
:::

::: solution exr:mcin-hoeffding-clt
Với $b_2 - b_1 = 1$, @eq:mcin-hoeffding đòi $n_H = \ln(2/\delta)/(2\varepsilon^2)$. Định lý giới hạn trung tâm đòi $n_C = z^2/(4\varepsilon^2)$. Tỉ số là $n_H/n_C = 2\ln(2/\delta)/z^2$. Chương trình cho các giá trị sau.

| $\delta$ | $z$ | $n_H$ | $n_C$ | tỉ số |
| --- | --- | --- | --- | --- |
| $0.05$ | $1.9600$ | $18\,445$ | $9604$ | $1.92$ |
| $10^{-6}$ | $4.8916$ | $72\,544$ | $59\,821$ | $1.21$ |

Theo định nghĩa của $z$, $\delta/2 = 1 - \Phi(z) \le \frac{1}{2}e^{-z^2/2}$. Vậy $z^2 \le 2\ln(1/\delta) < 2\ln(2/\delta)$, và tỉ số lớn hơn 1.
:::

::: solution exr:mcin-sample-variance
Theo đẳng thức trong chứng minh của @thm:mcin-clt-interval, $(n - 1)s_n^2 = \sum_i Y_i^2 - n\hat{\theta}_n^2$. Ở đây $\mathbb{E} Y_i^2 = \sigma^2 + \theta^2$ và $\mathbb{E}\hat{\theta}_n^2 = \operatorname{Var}\hat{\theta}_n + \theta^2 = \sigma^2/n + \theta^2$. Vậy $\mathbb{E}(n - 1)s_n^2 = n\sigma^2 + n\theta^2 - \sigma^2 - n\theta^2 = (n - 1)\sigma^2$. Ước lượng $\frac{n-1}{n}s_n^2$ có kỳ vọng $\sigma^2 - \sigma^2/n$, nên độ chệch của nó là $-\sigma^2/n$.
:::

::: solution exr:mcin-power-singularity
$\int_0^1 x^{-a} \, dx = 1/(1 - a)$ với $a < 1$, và $\int_0^1 x^{-2a} \, dx = \infty$ với $2a \ge 1$. Với $t \ge 1$, $f(X) > t$ nghĩa là $X < t^{-1/a}$, với xác suất $t^{-1/a}$. Vậy $\mathbb{P}(f(X) > n^a) = 1/n$, và theo tính độc lập

$$ \mathbb{P}\big(\max_{i \le n} f(X_i) > n^a\big) = 1 - (1 - 1/n)^n \to 1 - e^{-1} . $$

Vậy với xác suất gần $0.63$, có một giá trị vượt quá $n^a$, và riêng giá trị này đã làm trung bình dịch đi hơn $n^{a-1}$. Với $a = 3/4$, đây là $n^{-1/4}$, tốc độ trong bảng của @sec:mcin-crude.
:::

::: solution exr:mcin-mom-levels
@prop:mcin-median-of-means cho xác suất không quá $e^{-k/8} \le e^{-\ln(1/\delta)} = \delta$. Bán kính là $2\sigma/\sqrt{m} = 2\sigma\sqrt{k/n}$, và $k < 8\ln(1/\delta) + 1$. Với $n = 1000$ và $\delta = 10^{-3}$, $k = \lceil 55.26 \rceil = 56$ và $m = 17$, nên trung vị của các trung bình dùng $952$ mẫu và có bán kính $2/\sqrt{17} = 0.4851$.
:::

::: solution exr:mcin-hit-or-miss
Giá trị trúng-trượt là $Y = 1\{U_1^2 + U_2^2 \le 1\}$ với $\mathbb{E} Y = p$. Giá trị trung bình là $V = \sqrt{1 - U^2}$ với $\mathbb{E} V = \int_0^1 \sqrt{1 - x^2} \, dx = p$, diện tích dưới cung tròn. Khi đó $\operatorname{Var} Y = p(1 - p) = 0.168548$, và $\operatorname{Var} V = \int_0^1 (1 - x^2) \, dx - p^2 = 2/3 - p^2 = 0.049816$. Với công việc đếm bằng số các số đều, các phương sai nhân chi phí là $2 \cdot 0.168548 = 0.337096$ và $0.049816$. Ước lượng giá trị trung bình thắng với thừa số $6.77$: với cùng một sai số, nó cần ít hơn $6.77$ lần số các số đều.
:::

::: solution exr:mcin-relative-error
Theo @prop:mcin-consistency, $\mathbb{E}(\hat{\theta}_n - p)^2 = p(1 - p)/n$. Lấy căn bậc hai và chia cho $p$. Với phần thứ hai, bất đẳng thức Bernoulli cho $(1 - p)^n \ge 1 - np$, và $np \le 1/10$ cho ít nhất $0.9$. Với $p = 10^{-6}$ và $n = 10^5$, chương trình cho $(1 - p)^n = 0.904837$.
:::

::: solution exr:mcin-one-dimension
1. Khi $d = 1$, số $k$ nhỏ nhất thỏa $k \ge 2n$ là $k = 2n$. Ít nhất $k - n = n$ ô là trống, và mỗi hàm lều có tích phân $1/(4k^2)$. Vậy $\int f \ge n/(4 \cdot 4n^2) = 1/(16n)$.
2. Khoảng cách tới một tập có hằng số Lipschitz 1, nên $g \in F_1$, và $g = 0$ tại các nút. Sắp xếp các nút, và cắt $[0, 1]$ tại các nút và tại các trung điểm giữa hai nút kề nhau. Ta được $2n$ đoạn có độ dài $\ell_1, \dots, \ell_{2n}$ với tổng bằng 1, một số đoạn có thể có độ dài 0. Trên mỗi đoạn, $g$ là khoảng cách tới một đầu mút, nên đoạn đó đóng góp $\ell_j^2/2$. Theo Cauchy-Schwarz, $\sum_j \ell_j^2 \ge 1/(2n)$, nên $\int g \ge 1/(4n)$. Quy tắc cho $Q(g) = 0$, nên sai số của nó tại $g$ ít nhất bằng $1/(4n)$.
3. Trên ô $[(i - 1)/n, i/n]$ có tâm $c_i$, $\lvert \int f - f(c_i)/n \rvert \le \int \lvert x - c_i \rvert \, dx = 1/(4n^2)$. Tổng trên $n$ ô không quá $1/(4n)$.
:::

::: solution exr:mcin-t3-coverage
Với các hạt giống $(91, r)$, chương trình tìm được độ phủ $0.9297$ tại $n = 10$ và $0.9500$ tại $n = 100$, mỗi trường hợp từ $10^5$ lần chạy, và $0.9496$ tại $n = 1000$ từ $2 \cdot 10^4$ lần chạy. Phân phối $t_3$ có phương sai 3, nên @thm:mcin-clt-interval áp dụng được. Mômen tuyệt đối bậc ba của nó vô hạn, nên @prop:mcin-berry-esseen không áp dụng được. Các con số cho thấy độ phủ vẫn có thể gần $0.95$ từ $n = 100$ trở đi: cận của @prop:mcin-berry-esseen là điều kiện đủ, không phải điều kiện cần.
:::

::: solution exr:mcin-midpoint-lipschitz
Cho $D$ là một hình lập phương nhỏ cạnh $1/k$ có tâm $c$. Với $f \in F_d$, $\lvert \int_D f - k^{-d} f(c) \rvert \le \int_D \lVert x - c \rVert_\infty \, dx \le k^{-d}/(2k)$. Tổng trên $k^d$ hình lập phương cho $1/(2k)$. Với lớp $F_d'$, $\int_D \sum_j \lvert x_j - c_j \rvert \, dx = d \cdot k^{-d} \cdot \frac{1}{4k}$, vì trung bình của $\lvert t - c_j \rvert$ trên một khoảng độ dài $1/k$ có tâm $c_j$ là $1/(4k)$. Lấy tổng ta được $d/(4k)$.
:::

::: solution exr:mcin-stratified-one
Các trọng số $1/n$ có tổng bằng 1, nên $Q$ đúng chính xác trên các hằng số. $\mathbb{E} f(X_i) = n\int_{(i-1)/n}^{i/n} f$, nên $\mathbb{E} Q(f) = \int_0^1 f$. Các $X_i$ độc lập, nên $\operatorname{Var} Q(f) = n^{-2}\sum_i \operatorname{Var} f(X_i)$. Gọi $c_i$ là tâm của ô $i$. Khi đó $\operatorname{Var} f(X_i) \le \mathbb{E}(f(X_i) - f(c_i))^2 \le \mathbb{E}(X_i - c_i)^2 = 1/(12n^2)$. Vậy $\operatorname{Var} Q(f) \le n \cdot 1/(12n^2)/n^2 = 1/(12n^3)$, và căn sai số bình phương trung bình không quá $n^{-3/2}/\sqrt{12}$.
:::

::: solution exr:mcin-randomized-lower
*Kế hoạch.* Ta lấy trung bình sai số theo các bộ dấu ngẫu nhiên của các hàm lều. Mọi bộ dấu đều cho một hàm trong $F_d$, và các hình lập phương trống cho một cận dưới với mỗi kết quả của quy tắc.

Gọi $k$ là số nguyên nhỏ nhất thỏa $k^d \ge 2n$, và gọi $b_c$ là hàm lều của @thm:mcin-bakhvalov-lower trên mỗi hình lập phương trong $k^d$ hình lập phương, với tích phân $I = 1/(2(d + 1)k^{d+1})$. Với các dấu $\epsilon_c$, đặt $f_\epsilon = \sum_c \epsilon_c b_c$.

*$f_\epsilon \in F_d$.* Cho $x \in D$ và $y \in D'$. Nếu $D = D'$, bất đẳng thức đúng vì $\pm b_c$ có hằng số Lipschitz 1. Nếu không, đoạn thẳng từ $x$ tới $y$ rời $D$ tại một điểm $u$ và đi vào $D'$ tại một điểm $v$, theo thứ tự $x, u, v, y$. Các hàm lều bằng 0 trên biên, nên $\lvert f_\epsilon(x) - f_\epsilon(y) \rvert \le b_D(x) + b_{D'}(y) \le \lVert x - u \rVert_\infty + \lVert v - y \rVert_\infty \le \lVert x - y \rVert_\infty$.

*Trung bình.* Sai số tại $f_\epsilon$ là $\sum_c \epsilon_c (I - Q(b_c))$. Lấy trung bình theo các dấu đều độc lập, như trong @prop:mcin-randomized-error:

$$ e_{\mathrm{ran}}(Q, F_d)^2 \ge \mathbb{E} \sum_c (I - Q(b_c))^2 \ge \mathbb{E} \sum_{c \text{ trống}} I^2 \ge n I^2 , $$

vì $Q(b_c) = 0$ trên mỗi hình lập phương trống, và với mọi kết quả có ít nhất $k^d - n \ge n$ hình lập phương trống.

*Chặn $k$.* Như trong @thm:mcin-bakhvalov-lower, $k < 2(2n)^{1/d}$. Vậy $k^{2d+2} < 2^{2d+2}(2n)^{2 + 2/d}$, và

$$ n I^2 = \frac{n}{4(d + 1)^2 k^{2d+2}} > \frac{n^{-1-2/d}}{(d + 1)^2 \, 2^{2d + 6 + 2/d}} . $$

Lấy căn bậc hai.
:::

::: solution exr:mcin-lean-variance
Đưa thừa số ra ngoài bằng `variance_const_mul`, viết hàm thành tổng của các hàm, rồi áp dụng `IndepFun.variance_sum`. Mã đã được biên dịch bằng Lean 4 và Mathlib.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)]
    (n : ℕ) (hn : 0 < n) (Y : ℕ → Ω → ℝ) (s : ℝ) (hL : ∀ i, MemLp (Y i) 2)
    (hind : Pairwise fun i j => IndepFun (Y i) (Y j)) (hvar : ∀ i, variance (Y i) volume = s) :
    variance (fun ω => (1 / (n : ℝ)) * ∑ i ∈ Finset.range n, Y i ω) volume = s / n := by
  rw [variance_const_mul]
  have h : (fun ω => ∑ i ∈ Finset.range n, Y i ω) = ∑ i ∈ Finset.range n, Y i := by
    funext ω
    simp [Finset.sum_apply]
  rw [h, IndepFun.variance_sum (fun i _ => hL i) (fun i _ j _ hij => hind hij)]
  simp only [hvar, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  field_simp
```
:::
