---
title: "Lời giải"
source: content/C6-signal-processing/04-filters/solutions.md
source_hash: "da1a6d46"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fltr-opening
1. $\omega = \frac{2\pi \cdot 1000}{44100} = 0.1425 = 0.0454\pi$.
2. Không nói gì. Độ lợi tại 200 Hz có thể là một số bất kỳ.
3. Độ lợi được bình phương. Vậy sai số trong dải chắn không quá $0.0001$, tức là 80 dB. Trong dải thông, độ lợi nằm giữa $(1 - \delta_p)^2$ và $(1 + \delta_p)^2$, nên sai số không quá $2\delta_p + \delta_p^2$.
:::

::: answer chk:fltr-ideal
1. $h[0] = \frac13$, $h[1] = \frac{\sqrt3}{2\pi} = 0.2757$, $h[2] = \frac{\sqrt3}{4\pi} = 0.1378$ và $h[3] = 0$.
2. Nó trả về đáp ứng xung của nó, với các hệ số $\frac12$ tại $0$ và $\frac{\sin(\pi n/2)}{\pi n}$ ở các chỗ khác. Năng lượng là $\frac{1}{2\pi} \int \lvert m \rvert^2 = \frac12$, một nửa năng lượng của $\delta$.
3. Bộ lọc lý tưởng không nhân quả. Một bộ lọc ổn định, không nhân quả và có một khe là bộ lọc với đáp ứng $\max(0, 1 - \frac{2\lvert \omega \rvert}{\pi})$. Đồ thị của nó gồm các đoạn thẳng và không có bước nhảy. Vậy các hệ số Fourier của nó không quá một hằng số nhân với $\frac{1}{n^2}$, và chúng thuộc $\ell^1$.
:::

::: answer chk:fltr-linear-phase
1. Nó phản đối xứng với $M = 1$, nên thuộc loại IV. Không điểm tại $\omega = 0$ là bắt buộc.
2. $M = 90$, vậy muộn 45 mẫu, tức là $5.6$ miligiây.
3. $(h * g)[M + N - n] = \sum_k h[M - k]\, g[N - (n - k)] = (h * g)[n]$. Với loại IV, cả hai thừa số đổi dấu, nên $h * h$ đối xứng. Nó có $2M + 1$ hệ số, nên thuộc loại I.
:::

::: answer chk:fltr-window
1. Cửa sổ bằng $1$ với $\lvert n \rvert \le K$ và bằng $0$ ở các chỗ khác. Biến đổi của nó là nhân Dirichlet, và công thức nói rằng một tổng riêng Fourier là tích chập với nhân này.
2. Dải chuyển tiếp hẹp lại còn khoảng một nửa. Độ suy giảm gần như không đổi, vì nó phụ thuộc vào $\beta$.
3. $\beta = 0.5842 \cdot 9^{0.4} + 0.07886 \cdot 9 = 2.117$. Với $\frac{22}{0.71785} = 30.6$ ta được $M = 31$, vậy cần 32 hệ số.
:::

::: answer chk:fltr-least-squares
1. Trung bình của hàm hộp, $a_0 = \frac{\omega_c}{\pi}$.
2. $Q_{00} = \frac{2\pi}{3}$ và $b_0 = \frac\pi3$, nên $a_0 = \frac12$. $Q_{11} = \frac\pi3 + \frac{\sqrt3}{4} = 1.4802$ và $b_1 = \sin \frac\pi3 = 0.8660$, nên $a_1 = 0.5851$.
3. $W = 100$ trên dải chắn và $W = 1$ trên dải thông. Với trọng số này, một sai số $0.001$ trong dải chắn được tính nặng bằng một sai số $0.01$ trong dải thông.
:::

::: answer chk:fltr-equiripple
1. Hằng số tốt nhất là $\frac32$, trung bình của giá trị nhỏ nhất và giá trị lớn nhất. Sai số $x - \frac32$ là $-\frac32$ tại $0$ và $\frac32$ tại $3$, và với $r = 1$, hai điểm là đủ.
2. Ở đây $r = K + 1 = 4$, và có $r + 1 = 5$ điểm với dấu luân phiên. Theo @prop:fltr-lower-bound, $E \ge 0.1$. Để có một cận trên, ta cần sai số lớn nhất trên toàn bộ $X$, không nhỏ hơn $0.3$.
3. Với ít điểm hơn thì không thể có $r + 1$ điểm luân phiên. Với đúng $r$ điểm, một đa thức đi qua mọi giá trị và sai số bằng $0$. Với ít hơn $r$ điểm, có vô số đa thức như vậy, và tính duy nhất không còn đúng.
:::

::: answer chk:fltr-wiener
1. Trung bình là $0$, và $c_x[k] = \frac12 \cos \omega_0 k$. Tín hiệu này không thuộc $\ell^1$, nên dãy không có mật độ theo nghĩa của ta. Toàn bộ công suất của nó nằm tại các tần số $\pm\omega_0$.
2. Bình phương của độ lợi là $\cos^2 \frac\omega2$. Vậy mật độ là $1$ tại $0$ và $0$ tại $\pi$.
3. $\hat h = \frac14$ tại mọi tần số. Bộ lọc nhân với $\frac14$, vì không tần số nào tốt hơn tần số khác.
:::

::: answer chk:fltr-lms
1. $h_{n+1} = h_n + \mu(3 - h_n)$, nên $h_n = 3 - 3(1 - \mu)^n$. Nó dần đến $3$ với $0 < \mu < 2$, và $\mu = 1$ đến nơi sau một bước.
2. Mọi phần tử của $R$ lớn gấp 4 lần. Chia $\mu$ cho $4$ để có cùng diễn biến.
3. Các hệ số không bao giờ thay đổi. Ma trận $R$ bằng $0$, nên nó không xác định dương, và $h^*$ không được xác định.
:::

## Lời giải

::: solution exr:fltr-read
1. $\omega_p = 0.3\pi$ và $\omega_s = 0.5\pi$. Các sai số xấp xỉ $\delta_p = 0.10$ và $\delta_s = 0.05$. Các giá trị tính được là $0.1014$ và $0.0507$, nên độ suy giảm là $25.9$ dB.
2. Có 7 điểm cực trị: 3 trong dải thông và 4 trong dải chắn, và dấu của sai số luân phiên. Với 11 hệ số, $K = 5$ và $r + 1 = 7$. Vậy theo @thm:fltr-alternation, đây là bộ lọc tốt nhất cho trọng số $1$ trên dải thông và $2$ trên dải chắn.
:::

::: solution exr:fltr-one-two-one
$A(\omega) = 2 + 2 \cos \omega = 4 \cos^2 \frac\omega2$. Bộ lọc thuộc loại I với $M = 2$. Độ lợi là $4$, $2$ và $0$. Loại của nó không bắt buộc không điểm tại $\pi$: các hệ số $(1, 4, 1)$ có độ lợi $2$ ở đó.
:::

::: solution exr:fltr-sixty-decibels
Độ lớn được chia cho $10^{60/20} = 1000$ và năng lượng được chia cho $10^6$. Với thừa số $50$, ta cần $20 \log_{10} 50 = 34.0$ dB.
:::

::: solution exr:fltr-high-pass
1. $\hat g(\omega) = \sum_n h[n]\, e^{i\pi n} e^{-in\omega} = \hat h(\omega - \pi)$.
2. Với $h$ thực, độ lợi của $g$ tại $\omega$ là độ lợi của $h$ tại $\pi - \omega$. Vậy dải thông là $[\pi - \omega_p, \pi]$ với sai số $\delta_p$, và dải chắn là $[0, \pi - \omega_s]$ với sai số $\delta_s$. Dải chuyển tiếp giữ nguyên độ rộng.
3. Ta có $g[M - n] = (-1)^{M-n} h[M - n] = (-1)^M (-1)^n h[n] = (-1)^M g[n]$. Vậy loại I cho loại I, và loại II cho loại IV. Không điểm bắt buộc của loại II tại $\pi$ chuyển về $0$, đúng như loại IV đòi hỏi.
:::

::: solution exr:fltr-type-two
Cho $M = 2K + 1$. Các số hạng $n$ và $M - n$ của @eq:fltr-symmetric bằng nhau, và $\frac M2 - n = k + \frac12$ với $n = K - k$. Vậy $A(\omega) = \sum_{k=0}^{K} 2h[K - k] \cos (k + \frac12)\omega$. Từ
$$ \cos (k + \tfrac12)\omega + \cos (k - \tfrac12)\omega = 2 \cos k\omega \cos \tfrac\omega2 $$
ta thấy mỗi $\cos (k + \frac12)\omega$ là $\cos \frac\omega2$ nhân với một đa thức theo $\cos \omega$: với $k = 0$, đa thức là $1$, và công thức cho trường hợp $k$ từ trường hợp $k - 1$. Tổng cũng có dạng này. Tại $\omega = \pi$, thừa số $\cos \frac\pi2$ bằng $0$.
:::

::: solution exr:fltr-window
Biến đổi của tín hiệu hữu hạn $w$ là một tổng hữu hạn, nên ta có thể đổi chỗ nó với tích phân:
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu) \sum_n w[n]\, e^{-in(\omega - \nu)}\, d\nu = \sum_n w[n]\, e^{-in\omega} \cdot \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu)\, e^{in\nu}\, d\nu . $$
Thừa số cuối là $h[n]$ theo công thức nghịch đảo trong $\ell^2$, và tổng là $\hat g(\omega)$. Ta đã dùng tính hữu hạn của $w$ khi đổi chỗ. Các tích phân tồn tại vì $\hat h \in L^2(-\pi, \pi)$ khả tích trên một khoảng bị chặn.
:::

::: solution exr:fltr-kaiser-eighty
$\beta = 0.1102 \cdot 71.3 = 7.857$ và $\frac{72}{2.285 \cdot 0.05\pi} = 200.6$, nên $M = 201$ và bộ lọc có 202 hệ số. Loại I cần $M$ chẵn, nên $M = 202$ và có 203 hệ số. Độ trễ là 101 mẫu, tức là $12.6$ miligiây.
:::

::: solution exr:fltr-two-taps
Các phương trình là $2h[0] + 0.9\, h[1] = 1$ và $0.9\, h[0] + 2h[1] = 0.9$. Định thức là $4 - 0.81 = 3.19$, nên $h[0] = \frac{2 - 0.81}{3.19} = 0.3730$ và $h[1] = \frac{1.8 - 0.9}{3.19} = 0.2821$. Theo @eq:fltr-error-tap, sai số là $h[0] = 0.3730$. Với một hệ số, $2h[0] = 1$ và sai số là $\frac12$.
:::

::: solution exr:fltr-predict
1. $g[k] = c_x[k + 2] = 0.81\, c_x[k]$ với $k \ge 0$. Vậy $h = (0.81, 0, \dots, 0)$ thỏa mãn các phương trình. Ma trận $(0.9^{\lvert j - k \rvert})$ xác định dương, vì mỗi $x[n]$ chứa số mới $\sqrt{0.19}\, w[n]$, không tương quan với mọi giá trị trước đó. Vậy một tổ hợp với các hệ số không cùng bằng $0$ không bao giờ có bình phương trung bình $0$. Sai số là $1 - 0.81^2 = 0.3439$.
2. Với $d[n] = x[n+1]$ ta có $g[k] = c_x[k+1] = 0.9\, c_x[k]$ với $0 \le k < L$. Với $d[n] = x[n]$, vế phải là $c_x[k]$. Ma trận vẫn như cũ, nên mọi hệ số được nhân với $0.9$.
3. Cho $h$ là các hệ số cho $x[n]$, nên $e = 1 - \sum_k h[k]\, c_x[k]$. Sai số của dự báo là $1 - \sum_k 0.9\, h[k] \cdot 0.9\, c_x[k] = 1 - 0.81(1 - e) = 0.19 + 0.81\, e$. Với $L = 2$, số này là $0.19 + 0.81 \cdot 0.37304 = 0.4922$.
:::

::: solution exr:fltr-two-intervals
Đặt $c = \cos \frac\pi4 = \frac{\sqrt2}{2}$. Theo biến $x = \cos \omega$, các dải là $[c, 1]$, nơi ta muốn $1$, và $[-1, -c]$, nơi ta muốn $0$. Hãy thử $p(x) = \frac12 + ax$. Các sai số tại $c$ và $1$ là $\frac12 - ac$ và $\frac12 - a$. Chúng ngược dấu và cùng độ lớn khi $a = \frac{1}{1 + c} = 2 - \sqrt2 = 0.5858$, với độ lớn $\frac32 - \sqrt2 = 0.0858$. Sai số là hàm afin trên mỗi khoảng. Nó có các dấu $+, -, +, -$ với độ lớn này tại $-1, -c, c, 1$, nên nó luân phiên tại 4 điểm. Với bậc $1$, ba điểm là đủ, và @thm:fltr-alternation nói rằng $p$ là tốt nhất. Các hệ số của bộ lọc là $(\frac a2, \frac12, \frac a2)$ với $\frac a2 = 0.2929$.

Bộ lọc lý tưởng bị cắt có $p(x) = \frac12 + \frac2\pi x$ với sai số $\frac2\pi - \frac12 = 0.137$ tại $x = 1$.
:::

::: solution exr:fltr-least-squares
1. Khai triển $W(A - D)^2 = WA^2 - 2WDA + WD^2$ với $A = \sum_k a_k \cos k\omega$, rồi lấy tích phân. Mọi tích phân đều tồn tại, vì $W$ và $D$ bị chặn.
2. $a^{\mathsf T} Q a = \int_0^\pi W A^2\, d\omega \ge 0$. Nếu số này bằng $0$ thì $WA^2 = 0$ hầu khắp nơi, nên $A = 0$ tại hầu hết các điểm của tập có $W > 0$. Tập này có độ đo dương, nên $A$ có vô hạn không điểm trong $[0, \pi]$. Nhưng $A(\omega) = p(\cos \omega)$ với một đa thức $p$, và $\cos$ là đơn ánh trên $[0, \pi]$. Vậy $p = 0$. Các đa thức $T_0, \dots, T_K$ độc lập tuyến tính, và do đó $a = 0$. Nếu $W \ne 0$ chỉ tại một điểm, mọi tích phân bằng $0$ và $Q = 0$.
3. $Q$ đối xứng và xác định dương, nên nó khả nghịch. Cho $Qa^* = b$. Khi đó
$$ J(a) = (a - a^*)^{\mathsf T} Q (a - a^*) - b^{\mathsf T} a^* + \int_0^\pi W D^2\, d\omega . $$
Số hạng đầu dương với $a \ne a^*$ và bằng $0$ với $a = a^*$.
:::

::: solution exr:fltr-lower-bound
Cho $m = \min_i \lvert e(x_i) \rvert > 0$, và giả sử $E < m$. Lấy đa thức tốt nhất $q$, với sai số $e_q = W(f - q)$ và $\lVert e_q \rVert = E < m$. Khi đó $e - e_q = W(q - p)$. Tại $x_i$ ta có $\lvert e_q(x_i) \rvert < \lvert e(x_i) \rvert$, nên $e(x_i) - e_q(x_i)$ có dấu của $e(x_i)$ và khác $0$. Vì $W > 0$, đa thức $q - p$ có dấu luân phiên tại $x_0 < \dots < x_r$. Theo định lý giá trị trung gian, nó có một không điểm trong mỗi khoảng trong $r$ khoảng $(x_{i-1}, x_i)$. Không điểm có thể nằm trong một khe của $X$, nhưng điều này không quan trọng, vì $q - p$ xác định trên toàn bộ $\mathbb{R}$. Một đa thức bậc không quá $r - 1$ với $r$ không điểm thì bằng $0$. Điều này mâu thuẫn với các giá trị khác không của nó tại các $x_i$. Vậy $m \le E$.
:::

::: solution exr:fltr-wiener-infinite
1. Các số $u[n]$ và $v[n]$ là giới hạn theo bình phương trung bình của các tổ hợp hữu hạn của các $x[k]$ và của các $w[k]$. Vậy $\mathbb{E}\, [u[n]\, \overline{v[n]}] = 0$, và bình phương trung bình của hiệu là $\mathbb{E}\, \lvert u[n] \rvert^2 + \mathbb{E}\, \lvert v[n] \rvert^2 = c_u[0] + c_v[0]$. Theo @eq:fltr-filtered-density, $S_u = \lvert 1 - \hat h \rvert^2 S_x$ và $S_v = \lvert \hat h \rvert^2 S_w$. Số $c[0]$ là trung bình của mật độ, nên sai số là
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \big( \lvert 1 - \hat h \rvert^2 S_x + \lvert \hat h \rvert^2 S_w \big)\, d\omega . $$
2. Đặt $S = S_x + S_w > 0$ và $q = \frac{S_x}{S}$, là số thực. Vế trái là $S \lvert \hat h \rvert^2 - 2 S_x \operatorname{Re} \hat h + S_x$. Vế phải là $S \lvert \hat h \rvert^2 - 2 S q \operatorname{Re} \hat h + S q^2 + S_x (1 - q)$. Ở đây $Sq = S_x$ và $Sq^2 = S_x q$, nên hai vế bằng nhau.
3. Hàm $S$ có các hệ số Fourier $c_x[-n] + c_w[-n]$, với tổng các độ lớn hữu hạn, và nó không bao giờ bằng $0$. Theo @thm:gelf-wiener, $\frac1S$ có một chuỗi cùng loại. Tích $S_x \cdot \frac1S$ là biến đổi của một tích chập của hai dãy trong $\ell^1$, nên nó là $\hat h_0$ với $h_0 \in \ell^1$. Với $h = h_0$, số hạng đầu của @eq:fltr-complete-square bằng $0$ và sai số là tích phân thứ hai của @eq:fltr-wiener-response. Với mọi $h \in \ell^1$ khác, hàm liên tục $S \lvert \hat h - \hat h_0 \rvert^2$ không bằng $0$ ở mọi nơi, nên tích phân của nó dương.
:::

::: solution exr:fltr-step-bound
1. $R = \begin{pmatrix} 1 & 0.9 \\ 0.9 & 1 \end{pmatrix}$ có trị riêng $1.9$ với vectơ riêng $(1, 1)$ và trị riêng $0.1$ với $(1, -1)$. Cận là $\mu < \frac{2}{1.9} = 1.053$.
2. Số lớn hơn trong $\lvert 1 - 1.9\mu \rvert$ và $\lvert 1 - 0.1\mu \rvert$ nhỏ nhất khi $1.9\mu - 1 = 1 - 0.1\mu$, tức là khi $\mu = 1$. Thừa số là $0.9$ ở mỗi bước. Từ $0.9^n \le \frac{1}{1000}$ ta được $n \ge 65.6$, vậy cần 66 bước.
3. Khi đó $R = I$, và sai số trung bình bằng $0$ sau một bước với $\mu = 1$. Theo @eq:fltr-lms-square, bước này không dùng được: với $L = 2$, bình phương trung bình cần $\mu < \frac12$. Lời cảnh báo này cũng áp dụng cho phần 2.
:::

::: hint exr:fltr-parks-mcclellan
Với loại II, viết $A(\omega) = \cos \frac\omega2 \cdot p(\cos \omega)$. Sai số có trọng số là $W(D - A) = W \cos \frac\omega2 \cdot \big( \frac{D}{\cos(\omega/2)} - p \big)$. Trên dải chắn $D = 0$, và phải bỏ khỏi lưới tần số $\pi$, nơi trọng số mới bằng $0$. Với 74 hệ số, đa thức $p$ có bậc $36$. So sánh độ suy giảm với $59.26$ dB của cửa sổ.
:::

::: hint exr:fltr-lms-square
1. $e[n] = v[n] - u_n^{\mathsf T} x_n$, và $u_n$ độc lập với $x_n$ và $v[n]$. Với @eq:fltr-lms-floor, giới hạn là $\sigma^2 \big( 1 + \frac{\mu L}{2 - (L+2)\mu} \big)$. Với $\mu$ nhỏ, phần thêm vào xấp xỉ $\frac{\mu L}{2}$ lần $\sigma^2$.
2. Viết $u_{n+1} u_{n+1}^{\mathsf T}$, lấy trung bình, và bỏ số hạng có $\mu^2$ và bốn thừa số $x$. Phương trình có nghiệm $C = \frac{\mu\sigma^2}{2} I$, nên sai số thêm vào là $\frac{\mu\sigma^2}{2} \operatorname{tr} R$. Vì $R$ xác định dương, nghiệm là duy nhất.
3. Chọn $\mu \operatorname{tr} R$ gần $0.1$ và lấy trung bình trên nhiều bước sau giai đoạn đầu.
:::

::: solution exr:fltr-exchange-run
Chương trình là `examples/C6/filters/exchange.go`. Các độ suy giảm là $33.44$, $58.01$ và $60.99$ dB, với 18, 34 và 36 cực trị luân phiên. Với 63 và 67 hệ số, số này nhiều hơn một so với số mà @thm:fltr-alternation đòi hỏi. Số bước phụ thuộc vào lưới và vào tập tham chiếu đầu tiên, và nó vào khoảng mười hoặc ít hơn. Trừ hệ số ở giữa, khi đếm từ giữa ra, cứ hai hệ số thì hệ số thứ hai bằng $0$, không kể sai số làm tròn. Với 33 hệ số, điều này làm cho hai hệ số ở hai đầu bằng $0$. @ex:fltr-equiripple giải thích điều này bằng tính đối xứng của các dải.
:::

::: solution exr:fltr-lean
```lean
import Mathlib

theorem fltr_geometric (x : ℝ) (h : |x| < 1) :
    HasSum (fun n : ℕ => x ^ n) (1 / (1 - x)) := by
  have s : Summable (fun n : ℕ => x ^ n) :=
    summable_geometric_of_abs_lt_one h
  have t : ∑' n : ℕ, x ^ n = 1 / (1 - x) := by
    rw [tsum_geometric_of_abs_lt_one h, one_div]
  exact t ▸ s.hasSum
```

Phát biểu `HasSum f s` nói rằng chuỗi hội tụ và tổng của nó là $s$. Mathlib viết tổng là $(1 - x)^{-1}$, và `one_div` đổi dạng này.
:::
