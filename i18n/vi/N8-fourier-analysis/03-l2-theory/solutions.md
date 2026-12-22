---
title: "Lời giải"
source: content/N8-fourier-analysis/03-l2-theory/solutions.md
source_hash: "6894195b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ltwo-examples
1. Các hệ số bằng $1$ tại $3$, bằng $2$ tại $-1$ và bằng $0$ ở mọi chỗ khác, nên năng lượng là $1 + 4 = 5$.
2. Mỗi chỉ số $n = 1$ và $n = -1$ có $|\hat f(n)|^2 = \frac{4}{\pi^2}$, và cặp này mang gấp đôi lượng đó.
3. Sóng vuông nhảy tại $0$ và $\pi$, nên nó không liên tục, và @prop:fser-derivative không áp dụng được. Đạo hàm của nó bằng $0$ hầu khắp nơi, có năng lượng $0$, trong khi $\sum n^2 |\hat f(n)|^2 = \sum_{n \text{ lẻ}} \frac{4}{\pi^2}$ phân kỳ.
:::

::: answer chk:ltwo-completeness
1. Theo @eq:ltwo-projection, $\lVert f - S_N f \rVert_2^2 = \sum_{|n| > N} |\hat f(n)|^2$, và tổng này mất dần số hạng khi $N$ tăng.
2. Các hệ số của $|\theta|$ là thực và chẵn theo $n$, còn các hệ số của $\operatorname{sign} \theta$ là $-\frac{2i}{\pi n}$ với $n$ lẻ, lẻ theo $n$. Các số hạng $n$ và $-n$ của $\sum \overline{\hat f(n)} \hat g(n)$ triệt tiêu nhau, và trung bình bằng $0$. Hàm dưới dấu tích phân là hàm lẻ, nên tích phân của nó bằng $0$.
3. Chứng minh dùng $\frac{1}{2\pi} \int |F_N| = 1$, điều suy ra từ $F_N \ge 0$. Các trung bình của $|D_N|$ là các hằng số Lebesgue, và chúng tiến ra vô cùng.
:::

::: answer chk:ltwo-riesz-fischer
1. Không. Đẳng thức Parseval sẽ cho $\lVert f \rVert_2^2 = \sum_n 1 = \infty$.
2. $\sum_{n \ne 0} \frac{1}{n^2} = \frac{\pi^2}{3}$ hữu hạn, nên @thm:ltwo-riesz-fischer cho $f$. Hàm $f(-\theta)$ có các hệ số $\hat f(-n) = \hat f(n)$, nên theo tính duy nhất $f(-\theta) = f(\theta)$ hầu khắp nơi, và $f$ chẵn. Hàm $\overline{f(-\theta)}$ có các hệ số $\overline{\hat f(n)} = \hat f(n)$, nên $f(\theta) = \overline{f(-\theta)}$ hầu khắp nơi. Cùng với tính chẵn, điều này cho $f(\theta) = \overline{f(\theta)}$, nên $f$ là hàm thực.
3. Các tổng riêng $\sum_{|n| \le N} c_n e_n$ tạo thành một dãy Cauchy trong $L^2(\mathbb{T})$. Tính đầy đủ cho một giới hạn, và giới hạn đó là hàm $f$.
:::

::: answer chk:ltwo-sobolev
1. $\lVert e_n \rVert_{H^s} = (1 + n^2)^{s/2}$. Vì $\lVert e_n \rVert_2 = 1$ và $\lVert e_n \rVert_{H^1} = (1 + n^2)^{1/2}$ không bị chặn, không hằng số $C$ nào thỏa mãn.
2. Sóng tam giác nằm trong $H^s$ với $s < \frac32$, nên mọi $s$ với $\frac12 < s < \frac32$ đều dùng được, chẳng hạn $s = 1$.
3. $\lVert \cos \rVert_2^2 = \lVert \cos' \rVert_2^2 = \lVert \cos'' \rVert_2^2 = \frac12$, nên @eq:ltwo-sobolev-norm cho $\frac12 (1 + 2 + 1) = 2$. Theo @def:ltwo-sobolev, $(1 + 1)^2 (\frac14 + \frac14) = 2$. Vậy $\lVert \cos \rVert_{H^2} = \sqrt 2$.
:::

::: answer chk:ltwo-absolute
1. $e_1$ có hệ số $1$ tại $1$, còn $1 + e_{-1}$ có hệ số $1$ tại $0$ và tại $-1$. Tích chập cho $1$ tại $n = 1$ và tại $n = 0$. Trực tiếp, $e_1 (1 + e_{-1}) = e_1 + 1$.
2. @thm:ltwo-bernstein với $\alpha = 1$ cho $\sum |\hat f(n)| < \infty$. Công thức cho $\sum |\hat f(n)| = \frac{\pi}{2} + \frac{4}{\pi} \cdot \frac{\pi^2}{8} = \pi$, chính là $f(\pi)$, vì $\hat f(n) (-1)^n = |\hat f(n)|$ với $n \ne 0$.
3. Sóng vuông có bước nhảy, nên nó không Hölder với bất kỳ cấp nào. Các hệ số của nó không khả tổng, vì $\sum_{n \text{ lẻ}} \frac{2}{\pi |n|} = \infty$.
:::

::: answer chk:ltwo-measures
1. $\hat\delta_\pi(n) = e^{-in\pi} = (-1)^n$. Dãy này xác định dương theo @thm:ltwo-herglotz, hoặc trực tiếp, vì dạng bằng $|\sum_j (-1)^j z_j|^2$.
2. Dạng là $\sum_{j,k} c_{j-k} z_j \overline{z_k} = 3 \cdot 1 + 4 \cdot (1 \cdot (-1)) = -1$: ba số hạng trên đường chéo và bốn số hạng với $|j - k| = 1$. Vậy $c$ không xác định dương, và nó không phải dãy hệ số của một độ đo dương.
3. $\delta_0$, theo tính duy nhất (@prop:ltwo-measure-unique).
:::

::: answer chk:ltwo-sums
1. $\zeta(6) = (-1)^{4} \frac{2^5 \pi^6}{6!} \cdot \frac{1}{42} = \frac{32 \pi^6}{720 \cdot 42} = \frac{\pi^6}{945}$.
2. Với $k = 1$, chuỗi $\sum \frac{1}{|n|}$ phân kỳ, và $g_1$ nhảy tại $0$. Các tổng riêng đối xứng của $g_1$ tại $0$ bằng $0$, vì các số hạng $\pm n$ triệt tiêu nhau. Đây là trung bình của $g_1(0+) = B_1(0) = -\frac12$ và $g_1(0-) = B_1(1) = \frac12$, như @thm:fejr-jordan dự đoán.
3. $B_2(\frac12) = -\frac{1}{12}$, và vế phải là $\frac{1}{2\pi^2} \sum_{n \ne 0} \frac{(-1)^n}{n^2} = \frac{1}{\pi^2} \sum_{n \ge 1} \frac{(-1)^n}{n^2}$. Vậy $\sum_{n \ge 1} \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}$.
:::

## Bài tập

::: solution exr:ltwo-energy-wave
$\cos \theta = \frac12 (e_1 + e_{-1})$ và $2 \sin 3\theta = -i e_3 + i e_{-3}$. Năng lượng là $\frac14 + \frac14 + 1 + 1 = \frac52$. Trực tiếp, $\frac{1}{2\pi} \int \cos^2 = \frac12$, $\frac{1}{2\pi} \int 4 \sin^2 3\theta = 2$, và số hạng chéo $\frac{1}{2\pi} \int 4 \cos \theta \sin 3\theta = 0$ theo tính trực giao.
:::

::: solution exr:ltwo-abs-sine
$\frac{1}{2\pi} \int \sin^2 = \frac12$. Trung bình mang $\frac{4}{\pi^2}$, và cặp $n = \pm 2m$ mang $\frac{8}{\pi^2 (4m^2 - 1)^2}$. Vậy $\frac12 = \frac{4}{\pi^2} + \frac{8}{\pi^2} \sum_{m \ge 1} \frac{1}{(4m^2 - 1)^2}$, và tổng bằng $\frac{\pi^2}{8} (\frac12 - \frac{4}{\pi^2}) = \frac{\pi^2 - 8}{16}$.
:::

::: solution exr:ltwo-sobolev-sine
$\hat{\sin}(\pm 1) = \mp \frac{i}{2}$, nên $\lVert \sin \rVert_{H^1}^2 = 2 \cdot 2 \cdot \frac14 = 1$. Với @eq:ltwo-sobolev-norm, $\lVert \sin \rVert_2^2 + \lVert \cos \rVert_2^2 = \frac12 + \frac12 = 1$.
:::

::: solution exr:ltwo-lean
Bổ đề được phát biểu cho mọi $T$ có một instance `Fact (0 < T)`, mà tệp cung cấp cho $T = 2\pi$. Độ đo `haarAddCircle` là một độ đo xác suất, nên tích phân đã là trung bình của $|f|^2$, và không xuất hiện thừa số $\frac{1}{2\pi}$ nào. Trên một khoảng, `tsum_sq_fourierCoeffOn` có thừa số $(b - a)^{-1}$.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open scoped Real
open MeasureTheory AddCircle

instance : Fact (0 < 2 * π) := ⟨Real.two_pi_pos⟩

example (f : Lp ℂ 2 (haarAddCircle (T := 2 * π))) :
    ∑' n : ℤ, ‖fourierCoeff f n‖ ^ 2 = ∫ t : AddCircle (2 * π), ‖f t‖ ^ 2 ∂haarAddCircle :=
  tsum_sq_fourierCoeff f

example : IsProbabilityMeasure (haarAddCircle (T := 2 * π)) := inferInstance

example (f : ℝ → ℂ) (hf : MemLp f 2 (volume.restrict (Set.Ioc (-π) π))) :
    ∑' n : ℤ, ‖fourierCoeffOn (by linarith [Real.pi_pos] : -π < π) f n‖ ^ 2
      = (π - -π)⁻¹ • ∫ x in -π..π, ‖f x‖ ^ 2 :=
  tsum_sq_fourierCoeffOn _ hf
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:ltwo-polarized
1. Áp dụng @eq:ltwo-parseval cho $i^k f + g$, có các hệ số $i^k \hat f(n) + \hat g(n)$. Với các số phức $a, b$, cùng đẳng thức $4 \overline{a} b = \sum_k i^k |i^k a + b|^2$ đúng. Lấy tổng theo $n$ ta được $4 \langle f, g \rangle = 4 \sum_n \overline{\hat f(n)} \hat g(n)$.
2. $fg \in L^1$ theo bất đẳng thức Cauchy-Schwarz. Đặt $u = \overline{f} e_n$. Khi đó $\hat u(m) = \overline{\hat f(n - m)}$, và $\widehat{fg}(n) = \langle u, g \rangle = \sum_m \hat f(n - m) \hat g(m)$ theo phần 1. Chuỗi hội tụ tuyệt đối theo bất đẳng thức Cauchy-Schwarz cho dãy.
:::

::: solution exr:ltwo-dirac-lebesgue
$|\hat\mu(n)|^2 = \iint e^{-in(\theta - \varphi)} \, d\mu(\theta) \, d\mu(\varphi)$ theo định lý Fubini. Lấy tổng theo $|n| \le N$ cho $D_N(\theta - \varphi)$ dưới dấu tích phân, vì $D_N$ chẵn. Các hàm $D_N(t)/(2N + 1)$ bị chặn bởi $1$, tiến tới $1$ tại $t \in 2\pi\mathbb{Z}$ và tới $0$ ở mọi chỗ khác, vì $|D_N(t)| \le 1/|\sin(t/2)|$. Độ đo $\mu \times \mu$ hữu hạn, nên định lý hội tụ bị trội cho giới hạn $(\mu \times \mu)(\{\theta = \varphi\})$. Theo Fubini, giới hạn này là $\int \mu(\{\varphi\}) \, d\mu(\varphi) = \sum_a \mu(\{a\})^2$, một tổng trên đếm được các nguyên tử. Nếu $\hat\mu(n) \to 0$ thì các trung bình tiến tới $0$, nên không có nguyên tử nào.
:::

::: solution exr:ltwo-sawtooth-sobolev
$\hat f(n) = \frac{(-1)^n i}{n}$ với $n \ne 0$ và $\hat f(0) = 0$. Vậy $\lVert f \rVert_{H^s}^2 = 2 \sum_{n \ge 1} (1 + n^2)^s n^{-2}$, có các số hạng cỡ $n^{2s - 2}$. Chuỗi hội tụ đúng khi $2s - 2 < -1$, tức $s < \frac12$. Trực tiếp, $\frac{1}{2\pi} \int_{-\pi}^{\pi} \theta^2 \, d\theta = \frac{\pi^2}{3}$, và theo Parseval $\lVert f \rVert_2^2 = 2 \zeta(2) = \frac{\pi^2}{3}$.
:::

::: solution exr:ltwo-poisson-positive
Theo phần 1 của @prop:fejr-poisson-good, $P_r$ có các hệ số $r^{|n|}$, với một chuỗi hội tụ tuyệt đối. Độ đo $d\mu = P_r(\theta) \, d\theta / 2\pi$ là dương, vì $P_r(\theta) = \frac{1 - r^2}{1 - 2r \cos \theta + r^2} > 0$, và $\hat\mu(n) = \hat P_r(n) = r^{|n|}$. Theo chiều dễ của @thm:ltwo-herglotz, dãy này xác định dương. Tổng khối lượng của nó là $\hat P_r(0) = 1 = c_0$.
:::

::: solution exr:ltwo-wiener-inverse
1. $(1 + q e^{i\theta})(1 + q e^{-i\theta}) = 1 + q^2 + 2q \cos \theta$, và $\frac{1 + q^2}{2q} = 2$ vì $q^2 - 4q + 1 = 0$. Vì $0 < q < 1$, ta có $\frac{1}{1 + q e^{\pm i\theta}} = \sum_{j \ge 0} (-q)^j e^{\pm ij\theta}$. Với $n \ge 0$, hệ số của $e^{in\theta}$ trong tích là $2q \sum_{k \ge 0} (-q)^{n+k} (-q)^k = \frac{2q}{1 - q^2} (-q)^n$. Vì $\frac{1}{q} = 2 + \sqrt 3$, ta có $\frac{2q}{1 - q^2} = \frac{2}{1/q - q} = \frac{1}{\sqrt 3}$. Trường hợp $n < 0$ suy ra theo tính đối xứng.
2. $\sum_n |\widehat{1/f}(n)| = \frac{1}{\sqrt 3} \frac{1 + q}{1 - q} = \frac{1}{\sqrt 3} \cdot \frac{3 - \sqrt 3}{\sqrt 3 - 1} = 1$. Tại $\theta = \pi$, các số hạng là $\widehat{1/f}(n) (-1)^n = |\widehat{1/f}(n)|$, và chuỗi hội tụ về $\frac{1}{2 + \cos \pi} = 1$.
:::

::: solution exr:ltwo-algebra
1. Theo @thm:fser-absolute-convergence, $f$ và $g$ bằng hầu khắp nơi các hàm liên tục, nên chúng nằm trong $L^2(\mathbb{T})$. Phần 2 của @exr:ltwo-polarized cho $\widehat{fg}(n) = \sum_m \hat f(m) \hat g(n - m)$. Lấy tổng các giá trị tuyệt đối theo $n$ và đổi thứ tự các tổng của các số hạng không âm, ta được $\sum_n |\widehat{fg}(n)| \le \sum_m |\hat f(m)| \sum_k |\hat g(k)|$.
2. $\sum_n |\hat f(n)| = \sum_k k^{-2} < \infty$. Nhưng $\lVert f \rVert_{H^s}^2 = \sum_k (1 + 4^k)^s k^{-4} \ge \sum_k 4^{ks} k^{-4} = \infty$ với $s > 0$.
:::

::: solution exr:ltwo-bernoulli-parseval
$\lVert g_k \rVert_2^2 = \int_0^1 B_k^2$, và $\sum_{n \ne 0} \frac{(k!)^2}{(2\pi n)^{2k}} = \frac{2 (k!)^2 \zeta(2k)}{(2\pi)^{2k}}$. Với $k = 1$, $\int_0^1 (x - \frac12)^2 \, dx = \frac{1}{12}$ và $\frac{2 \zeta(2)}{4\pi^2} = \frac{1}{12}$. Với $k = 2$, viết $B_2^2 = (x^2 - x)^2 + \frac13 (x^2 - x) + \frac{1}{36}$. Vì $\int_0^1 (x^2 - x)^2 \, dx = \frac{1}{30}$ và $\int_0^1 (x^2 - x) \, dx = -\frac16$, tích phân bằng $\frac{1}{30} - \frac{1}{18} + \frac{1}{36} = \frac{1}{180}$. Công thức cho $\frac{8 \zeta(4)}{16 \pi^4} = \frac{1}{180}$.
:::

::: solution exr:ltwo-basel-compute
Phép thử của gói cho $N (\frac{\pi^2}{6} - s_N) = 0.95166$, $0.99502$, $0.9995$ và $0.9999995$ với $N = 10, 100, 1000, 10^6$, gần với $1 - \frac{1}{2N}$. Về các cận, $\frac{1}{n^2}$ nằm giữa $\frac{1}{n(n+1)} = \frac1n - \frac{1}{n+1}$ và $\frac{1}{n(n-1)} = \frac{1}{n-1} - \frac1n$, và các tổng theo $n > N$ rút gọn liên tiếp thành $\frac{1}{N+1}$ và $\frac{1}{N}$. Một tổng float64 gần $1.64$ mang sai số khoảng $10^{-16}$ cho mỗi phép cộng. Cộng các số hạng lớn trước sẽ làm tròn mỗi số hạng nhỏ so với một tổng gần $1.64$, và $10^6$ lần làm tròn như vậy có thể đạt tới $10^{-10}$, một sai số tương đối $10^{-4}$ trên một phần đuôi cỡ $10^{-6}$. Cộng các số hạng nhỏ trước giữ cho chúng không bị mất so với một tổng đang chạy lớn.
:::

::: hint exr:ltwo-abel-proof
$A_r f = P_r * f$, và @cor:fejr-dirichlet-problem cho $A_r f \to f$ trong $L^2$. Với $r < 1$, các hệ số $r^{|n|} \hat f(n)$ khả tổng, nên năng lượng của $A_r f$ được tính từng số hạng từ chuỗi hội tụ đều. Các tổng $\sum r^{2|n|} |\hat f(n)|^2$ tăng tới $\sum |\hat f(n)|^2$.
:::

::: hint exr:ltwo-sobolev-holder
Với $A^2 = \lVert f \rVert_{H^s}^2$, phần thấp không vượt quá $h A (\sum_{|n| \le 1/h} n^2 (1 + n^2)^{-s})^{1/2}$, cỡ $h \cdot h^{s - 3/2}$ vì $2 - 2s > -1$. Phần cao không vượt quá $2A (\sum_{|n| > 1/h} n^{-2s})^{1/2}$, cỡ $h^{s - 1/2}$.
:::

::: hint exr:ltwo-zygmund
Cận trên khối trở thành $\sum_{n \in B_j} |\hat f(n)|^2 \le C' h^{1 + \alpha}$ với $h = \pi/2^{j+2}$. Bước Cauchy-Schwarz khi đó cho một tổng trên khối cỡ $2^{j/2} \cdot 2^{-j(1+\alpha)/2} = 2^{-j\alpha/2}$, một chuỗi hình học.
:::

::: hint exr:ltwo-herglotz-abel
Với $n = j - k \ge 0$, các cặp có $j - k = n$ đóng góp $\sum_{k \ge 0} r^{n + 2k} = \frac{r^n}{1 - r^2}$. Tính dương đến từ dạng với $z_j = r^j e^{ij\theta}$, $j \le N$, khi $N \to \infty$. Khi đó $\frac{1}{2\pi} \int f q_r$ xác định các phiếm hàm dương với $\Lambda_r e_{-n} = r^{|n|} c_n$, và phần còn lại của chứng minh không đổi.
:::

::: hint exr:ltwo-bernstein-modulus
Cận trên khối của chứng minh trở thành $\sum_{n \in B_j} |\hat f(n)|^2 \le \frac12 \omega_f(\pi / 2^{j+1})^2$, và $\omega_f(\pi \delta) \le 4 \omega_f(\delta)$.
:::

::: hint exr:ltwo-herglotz-harmonic
Với phần 2, khai triển $\frac{e^{i\theta} + z}{e^{i\theta} - z} = 1 + 2 \sum_{n \ge 1} z^n e^{-in\theta}$ và lấy tích phân theo $\mu$ từng số hạng. Với phần 3, một hàm điều hòa dương trên hình tròn là phần thực của một hàm chỉnh hình, và phần thực của nhân là nhân Poisson.
:::
