---
title: "Lời giải"
source: content/N8-fourier-analysis/01-fourier-series/solutions.md
source_hash: "0ea7931d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fser-examples
1. $2 \cos \theta = e^{i\theta} + e^{-i\theta}$ và $\sin 2\theta = (e^{2i\theta} - e^{-2i\theta})/(2i)$. Vậy $c_0 = 3$, $c_1 = c_{-1} = 1$, $c_2 = -1/(2i) = i/2$, $c_{-2} = -i/2$, và $c_n = 0$ với $|n| > 2$.
2. Mọi số hạng $\sin n\pi$ đều bằng $0$, nên tổng bằng $0$. Sóng răng cưa tuần hoàn nhảy từ $\pi$ xuống $-\pi$ tại $\theta = \pi$, và chuỗi lấy trung bình của hai phía. Giá trị $\pi$ thuộc về đoạn đóng $[-\pi, \pi]$, không thuộc về hàm trên đường tròn.
3. Theo @eq:fser-orthogonality, trung bình của $u$ là hệ số $c_0 e^{0} = c_0$, không phụ thuộc vào $t$. Theo ngôn ngữ của phương trình: $\frac{d}{dt} \int u \, d\theta = \int u_{\theta\theta} \, d\theta = u_\theta(\pi, t) - u_\theta(-\pi, t) = 0$ do tính tuần hoàn.
:::

::: answer chk:fser-circle
1. $\theta^2$ và $|\sin \theta|$ có giá trị bằng nhau tại $\pm\pi$, nên chúng mở rộng được. $e^\theta$ có $e^{-\pi} \ne e^{\pi}$. $\cos(\theta/2)$ có giá trị $0$ ở cả hai đầu, nên nó mở rộng thành một hàm liên tục, với một góc tại $\pi$.
2. Sóng vuông có $|f| = 1$ hầu khắp nơi, nên cả ba chuẩn đều bằng $1$. Với $|\theta|$: $\lVert f \rVert_1 = \frac{1}{2\pi} \cdot \pi^2 = \frac{\pi}{2}$, $\lVert f \rVert_2^2 = \frac{1}{2\pi} \cdot \frac{2\pi^3}{3} = \frac{\pi^2}{3}$, nên $\lVert f \rVert_2 = \pi/\sqrt3$, và $\lVert f \rVert_\infty = \pi$.
3. $f(\cdot - a)$ và $f$ khác nhau trên hai cung có độ dài $a$, gần $0$ và gần $\pi$, và ở đó $|f(\theta - a) - f(\theta)| = 2$. Vậy $\lVert f(\cdot - a) - f \rVert_1 = \frac{1}{2\pi} \cdot 2a \cdot 2 = 2a/\pi$, dần tới $0$.
:::

::: answer chk:fser-coefficients
1. $\cos \theta = (e_1 + e_{-1})/2$, nên theo quy tắc điều biến, $\hat g(n) = \frac12 \big( \hat f(n - 1) + \hat f(n + 1) \big)$.
2. $\hat f(0) = \frac{1}{2\pi} \int_0^{2\pi} \theta \, d\theta = \pi$. Với $n \ne 0$, tích phân từng phần cho $\int_0^{2\pi} \theta e^{-i n \theta} \, d\theta = 2\pi / (-i n)$, nên $\hat f(n) = i/n$. Sóng răng cưa của A2 là $(\pi - f)/2$, với các hệ số $0$ và $-i/(2n)$, như trong @ex:cip-sawtooth.
3. $\theta^2$ là hàm thực, nên $\hat f(-n) = \overline{\hat f(n)}$, và là hàm chẵn, nên theo quy tắc phản xạ, $\hat f(-n) = \hat f(n)$. Gộp lại, các hệ số là số thực, và $\hat f(-n) = \hat f(n)$. Chúng bằng $2(-1)^n/n^2$ với $n \ne 0$.
:::

::: answer chk:fser-decay
1. $f(\pm\pi) = 0$ và $f'(\theta) = \pi^2 - 3\theta^2$ có $f'(\pm\pi) = -2\pi^2$, nên $f$ thuộc lớp $C^1$ trên $\mathbb{T}$. $f'$ liên tục trên $\mathbb{T}$ và thuộc lớp $C^1$ từng khúc, với $f'' = -6\theta$, bằng $-6$ nhân với sóng răng cưa. Theo @prop:fser-decay với $k = 2$, $\hat f(n) = \widehat{f''}(n) / (i n)^2 = -6 (-1)^n i / (n \cdot (-n^2)) = 6 (-1)^n i / n^3$.
2. Không. Với $f \in C^2(\mathbb{T})$, @prop:fser-decay với $k = 2$ cho $\sum n^4 |\hat f(n)|^2 < \infty$. Nhưng $n^4 / (1 + n^2)^2 \to 1$, nên tổng này phân kỳ với $1/(1 + n^2)$. Riêng cận @eq:fser-decay thì không quyết định được điều này.
3. $|\theta|$ giảm từ $\pi$ xuống $0$ rồi tăng lên $\pi$, nên $V = 2\pi$ và cận là $2/|n|$. Các hệ số thật có độ lớn $2/(\pi n^2)$ với $n$ lẻ và bằng $0$ với $n \ne 0$ chẵn. Cận có cấp sai, vì sóng tam giác không có bước nhảy.
:::

::: answer chk:fser-riemann-lebesgue
1. $\hat f(0) = \frac14$, và với $n \ne 0$, $\hat f(n) = \frac{1}{2\pi} \int_0^{\pi/2} e^{-i n \theta} \, d\theta = \frac{1 - e^{-i n \pi/2}}{2\pi i n}$. Độ lớn của nó không vượt quá $1/(\pi |n|)$, dần tới $0$.
2. Có: $\int_{-\pi}^{\pi} |\theta|^{-1/2} \, d\theta = 4\sqrt\pi$, nên $\lVert f \rVert_1 = 2/\sqrt\pi$. Bổ đề cho $\hat f(n) \to 0$, dù $f$ không bị chặn và cận @eq:fser-decay không áp dụng được.
3. Không. Bổ đề cho $\hat f(n) \to 0$ với mọi $f \in L^1(\mathbb{T})$.
:::

::: answer chk:fser-convolution
1. $e_m * f = \hat f(m) e_m$. Sóng vuông có $\hat f(2) = 0$ và $\hat f(1) = 2/(\pi i)$, nên $e_2 * f = 0$ và $e_1 * f = \frac{2}{\pi i} e_1$.
2. $S_M f$ là đa thức lượng giác có các hệ số $\hat f(n)$ với $|n| \le M$ và $0$ trong trường hợp còn lại, theo @eq:fser-orthogonality. $S_N$ giữ lại các hệ số với $|n| \le N$. Phần còn lại là $\hat f(n)$ với $|n| \le \min(N, M)$, tức là $S_{\min(N, M)} f$.
3. $\widehat{f * f}(n) = \hat f(n)^2$, bằng $(2/(\pi i n))^2 = -4/(\pi^2 n^2)$ với $n$ lẻ và bằng $0$ với $n$ chẵn, kể cả $n = 0$. Sóng tam giác có $\pi/2$ tại $0$ và $-2/(\pi n^2)$ tại các $n$ lẻ. Vậy $f * f$ và $\frac{2}{\pi} |\theta| - 1$ có cùng các hệ số. Cả hai đều liên tục (với $f * f$ là theo phần 4 của @thm:fser-convolution), nên theo @thm:fser-uniqueness, $f * f = \frac{2}{\pi} |\theta| - 1$ tại mọi điểm. Tại $\theta = 0$ cả hai vế đều bằng $-1$.
:::

::: answer chk:fser-partial-sums
1. Tại $x = \pi$, $\sum (-1)^k / k^2 = -\pi^2/12$. Vậy $\sum (-1)^{k+1} / k^2 = \pi^2/12$.
2. Từ giá trị: $|\hat f(n)| = 2/(\pi |n|)$ với $n$ lẻ, và $\sum_{k \text{ odd}} 1/k$ phân kỳ. Từ bước nhảy: nếu các hệ số khả tổng thì @thm:fser-absolute-convergence sẽ làm $f$ bằng hầu khắp nơi một hàm liên tục. Một hàm bằng $-1$ trên $(-\pi, 0)$ và bằng $1$ trên $(0, \pi)$ thì không như vậy.
3. $\theta^2$ có $2(-1)^n/n^2$, khả tổng. $|\sin \theta|$ có $-2/(\pi(n^2 - 1))$ tại các $n$ chẵn, khả tổng (@exr:fser-abs-sine). Sóng răng cưa có $(-1)^n i/n$, không khả tổng, và nó có một bước nhảy.
:::

## Bài tập

::: solution exr:fser-de-moivre
$\cos \theta = (e^{i\theta} + e^{-i\theta})/2$ và $\sin \theta = (e^{i\theta} - e^{-i\theta})/(2i)$. Khi đó $\cos^2 \theta = \frac14 e^{2i\theta} + \frac12 + \frac14 e^{-2i\theta}$, với các hệ số $\frac14$ tại $\pm 2$ và $\frac12$ tại $0$. Lấy lập phương,
$$ \sin^3 \theta = \frac{e^{3i\theta} - 3 e^{i\theta} + 3 e^{-i\theta} - e^{-3i\theta}}{(2i)^3} , $$
và $1/(2i)^3 = i/8$. Các hệ số là $c_3 = i/8$, $c_1 = -3i/8$, $c_{-1} = 3i/8$ và $c_{-3} = -i/8$. Hàm $\frac34 \sin \theta - \frac14 \sin 3\theta$ có $\frac34 \cdot \frac{1}{2i} = -\frac{3i}{8}$ tại $1$ và $-\frac14 \cdot \frac{1}{2i} = \frac{i}{8}$ tại $3$, và các số liên hợp tại $-1$ và $-3$. Hai đa thức lượng giác có cùng các hệ số, nên chúng bằng nhau.
:::

::: solution exr:fser-pulse
1. $\hat f(0) = \frac{1}{2\pi} \cdot 2a = a/\pi$. Với $n \ne 0$,
$$ \hat f(n) = \frac{1}{2\pi} \int_{-a}^{a} e^{-i n \theta} \, d\theta = \frac{1}{2\pi} \cdot \frac{e^{-i n a} - e^{i n a}}{-i n} = \frac{\sin n a}{\pi n} . $$
2. $\mathbf{1}_{[0, \pi]}(\theta) = p(\theta - \pi/2)$, trong đó $p$ là xung với $a = \pi/2$. Theo quy tắc tịnh tiến, các hệ số của nó là $\frac12$ tại $0$ và $e^{-i n \pi/2} \sin(n\pi/2)/(\pi n)$ với $n \ne 0$. Sóng vuông $2 \cdot \mathbf{1}_{[0, \pi]} - 1$ có $2 \cdot \frac12 - 1 = 0$ tại $0$, và $2 e^{-i n \pi/2} \sin(n\pi/2)/(\pi n)$ với $n \ne 0$. Giá trị này bằng $0$ với $n$ chẵn. Với $n = 2m + 1$ lẻ, $e^{-i n \pi/2} = (-i)^n = (-1)^m (-i)$ và $\sin(n\pi/2) = (-1)^m$, nên tích bằng $-i$. Hệ số là $-2i/(\pi n) = 2/(\pi i n)$, như trong @ex:fser-three-waves.
:::

::: solution exr:fser-exponential
1. Vì $e^{\pm i n \pi} = (-1)^n$,
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{(a - i n)\theta} \, d\theta = \frac{1}{2\pi} \cdot \frac{(-1)^n (e^{a\pi} - e^{-a\pi})}{a - i n} = \frac{(-1)^n \sinh(a\pi)}{\pi (a - i n)} . $$
2. $f$ thuộc lớp $C^1$ trên $[-\pi, \pi]$ với một bước nhảy tại $t_1 = \pi$, $J = f(-\pi^+) - f(\pi^-) = e^{-a\pi} - e^{a\pi} = -2 \sinh(a\pi)$. Vì $f' = a f$, tích phân trong @eq:fser-jumps bằng $2\pi a \hat f(n)$. Vậy với $n \ne 0$
$$ 2\pi \hat f(n) = \frac{1}{i n} \big( -2 \sinh(a\pi) (-1)^n + 2\pi a \hat f(n) \big) . $$
Nhân với $i n$ rồi gom lại: $2\pi \hat f(n) (i n - a) = -2 (-1)^n \sinh(a\pi)$, đó chính là phần 1. Với $n = 0$, phần 1 là một tích phân trực tiếp.
3. Trong phần 2, số hạng tích phân $2\pi a \hat f(n)$ dần tới $0$, nên $|n \hat f(n)| \to |J|/(2\pi) = \sinh(|a|\pi)/\pi \ne 0$. Bước nhảy buộc các hệ số có cấp $1/|n|$. Phần 1 cũng cho thấy điều đó: $|\hat f(n)| = \sinh(|a|\pi) / (\pi \sqrt{a^2 + n^2})$.
:::

::: solution exr:fser-trig-poly
1. Theo @eq:fser-orthogonality, $\hat P(n) = \sum_{|m| \le N} c_m \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i m \theta} e^{-i n \theta} \, d\theta$, bằng $c_n$ nếu $|n| \le N$ và bằng $0$ trong trường hợp còn lại. Với $M \ge N$, $S_M P = \sum_{|n| \le M} \hat P(n) e_n = \sum_{|n| \le N} c_n e_n = P$.
2. $\overline{P} = \sum \overline{c_n} e_{-n} = \sum \overline{c_{-n}} e_n$. Theo phần 1, hai đa thức lượng giác bằng nhau khi và chỉ khi các hệ số của chúng trùng nhau. Vậy $P = \overline{P}$ khi và chỉ khi $c_n = \overline{c_{-n}}$ với mọi $n$.
:::

::: solution exr:fser-lean
`fourierCoeff_fourier` phát biểu khẳng định thứ nhất cho mọi chu kỳ $T > 0$ đi kèm một instance `Fact (0 < T)`. Với lệnh import này, Lean không tìm thấy instance nào như vậy cho $T = 2\pi$, nên tệp tự cung cấp nó từ `Real.two_pi_pos`. Khẳng định thứ hai tính `Pi.single n 1` tại $m \ne n$ bằng `Pi.single_eq_of_ne`.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open scoped Real

instance : Fact (0 < 2 * π) := ⟨Real.two_pi_pos⟩

example (n : ℤ) :
    fourierCoeff (T := 2 * π) (fourier n) = Pi.single n 1 :=
  fourierCoeff_fourier n

example (n m : ℤ) (h : m ≠ n) :
    fourierCoeff (T := 2 * π) (fourier n) m = 0 := by
  rw [fourierCoeff_fourier]
  exact Pi.single_eq_of_ne h 1
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:fser-translate-modulate
1. $f(\theta + a) = f(\theta - (-a))$, nên các hệ số của nó là $e^{i n a} \hat f(n)$.
2. Theo phần 1, $g(\theta) = f(\theta + \pi)$ có $\hat g(n) = (-1)^n \hat f(n)$. Nếu $g = -f$ hầu khắp nơi thì $(-1)^n \hat f(n) = -\hat f(n)$, nên $\hat f(n) = 0$ với $n$ chẵn. Ngược lại, nếu $\hat f(n) = 0$ với $n$ chẵn thì $\hat g(n) = -\hat f(n)$ với mọi $n$, và $g = -f$ hầu khắp nơi theo @thm:fser-uniqueness. Với sóng vuông, $\operatorname{sign}(\theta + \pi) = 1 = -\operatorname{sign} \theta$ khi $\theta \in (-\pi, 0)$, và tương tự trên $(0, \pi)$. Các hệ số chẵn của nó bằng $0$.
3. $\cos k\theta = (e_k + e_{-k})/2$ và $\sin k\theta = (e_k - e_{-k})/(2i)$. Theo quy tắc điều biến, $f \cos k\theta$ có $\frac12 \big( \hat f(n - k) + \hat f(n + k) \big)$ và $f \sin k\theta$ có $\frac{1}{2i} \big( \hat f(n - k) - \hat f(n + k) \big)$.
:::

::: solution exr:fser-real-even
Nếu $f$ thực hầu khắp nơi thì $f = \overline{f}$, và quy tắc liên hợp cho $\hat f(n) = \overline{\hat f(-n)}$. Ngược lại, nếu $\hat f(-n) = \overline{\hat f(n)}$ với mọi $n$ thì $\overline{f}$ có các hệ số $\overline{\hat f(-n)} = \hat f(n)$. Vậy $f - \overline{f}$ có mọi hệ số bằng $0$, và $f = \overline{f}$ hầu khắp nơi theo @thm:fser-uniqueness.

Nếu $f$ chẵn thì quy tắc phản xạ cho $\hat f(n) = \hat f(-n)$. Ngược lại, nếu $\hat f(-n) = \hat f(n)$ thì $g(\theta) = f(-\theta)$ có $\hat g(n) = \hat f(-n) = \hat f(n)$, và $g = f$ hầu khắp nơi theo @thm:fser-uniqueness. Trong cả hai phát biểu, chiều “nếu” cần đến tính duy nhất; chiều “chỉ nếu” là một phép đổi biến.
:::

::: solution exr:fser-abs-sine
1. $f$ chẵn, nên $\hat f(n) = \frac{1}{\pi} \int_0^\pi \sin\theta \cos n\theta \, d\theta$, và $\sin \theta \cos n\theta = \frac12 \big( \sin(1 + n)\theta + \sin(1 - n)\theta \big)$. Với $k \ne 0$, $\int_0^\pi \sin k\theta \, d\theta = (1 - (-1)^k)/k$. Với $n$ chẵn, cả hai số $1 \pm n$ đều lẻ, và
$$ \hat f(n) = \frac{1}{\pi} \Big( \frac{1}{1 + n} + \frac{1}{1 - n} \Big) = \frac{2}{\pi (1 - n^2)} = -\frac{2}{\pi (n^2 - 1)} . $$
Tại $n = 0$ giá trị này là $2/\pi$. Với $n$ lẻ, cả hai số $1 \pm n$ đều chẵn, và mỗi tích phân bằng $0$; với $n = \pm 1$, một trong hai tích phân là $\int_0^\pi \sin 0 = 0$.
2. $f$ liên tục trên $\mathbb{T}$, và $\sum_{n \text{ even}} 2/(\pi |n^2 - 1|) < \infty$. Theo @thm:fser-absolute-convergence, $S_N f \to f$ đều. Các số hạng tại $n = \pm 2m$ gộp lại thành $2 \hat f(2m) \cos 2m\theta = -\frac{4}{\pi} \frac{\cos 2m\theta}{4m^2 - 1}$.
3. Tại $\theta = 0$: $0 = \frac{2}{\pi} - \frac{4}{\pi} \sum_{m \ge 1} \frac{1}{4m^2 - 1}$, nên tổng bằng $\frac12$. Bằng cách rút gọn liên tiếp, $\frac{1}{4m^2 - 1} = \frac12 \big( \frac{1}{2m - 1} - \frac{1}{2m + 1} \big)$, và các tổng riêng $\frac12 \big( 1 - \frac{1}{2M + 1} \big)$ dần tới $\frac12$.
:::

::: solution exr:fser-sawtooth-leibniz
1. Các hệ số $(-1)^n i/n$ có $\sum 1/|n| = \infty$. Thực ra không định lý nào có thể cho sự hội tụ đều: các tổng riêng liên tục, còn sóng răng cưa trên $\mathbb{T}$ có một bước nhảy tại $\pi$.
2. Tại $\theta = \pi/2$, số hạng $\sin(n\pi/2)$ bằng $0$ với $n$ chẵn và bằng $(-1)^m$ với $n = 2m + 1$, khi đó $(-1)^{n+1} = 1$. Vậy các tổng riêng của $2 \sum (-1)^{n+1} \sin(n\pi/2)/n$ gấp đôi các tổng riêng của $1 - \frac13 + \frac15 - \dots$, và chúng dần tới $\pi/2$. Chuỗi Leibniz có tổng $\pi/4$.
:::

::: solution exr:fser-sine-cubes
1. Chuỗi @eq:fser-cosine-series hội tụ đều trên $[0, 2\pi]$ theo tiêu chuẩn M với $\sum 1/k^2$. Theo @thm:uniform-limit-integral, ta có thể lấy tích phân từng số hạng trên $[0, x]$, và $\int_0^x \cos k t \, dt = \sin(k x)/k$. Tích phân của vế phải là $\frac{\pi^2 x}{6} - \frac{\pi x^2}{4} + \frac{x^3}{12}$.
2. Tại $x = \pi$ vế trái bằng $0$, và vế phải là $\pi^3 \big( \frac16 - \frac14 + \frac{1}{12} \big) = 0$.
3. Tại $x = \pi/2$, $\sin(k\pi/2)$ bằng $0$ với $k$ chẵn và bằng $(-1)^m$ với $k = 2m + 1$. Vế phải là $\frac{\pi^3}{12} - \frac{\pi^3}{16} + \frac{\pi^3}{96} = \frac{(8 - 6 + 1)\pi^3}{96} = \frac{\pi^3}{32} \approx 0.9689$.
:::

::: solution exr:fser-poisson-convolution
Theo phần 2 của @thm:fser-convolution và @prop:fser-poisson-coefficients, $\widehat{P_r * P_s}(n) = r^{|n|} s^{|n|} = (rs)^{|n|} = \hat P_{rs}(n)$. Vậy $P_r * P_s = P_{rs}$ hầu khắp nơi theo @thm:fser-uniqueness. Cả hai vế đều liên tục: $P_{rs}$ nhờ dạng đóng của nó, và $P_r * P_s$ nhờ phần 4, vì $P_s$ bị chặn. Hai hàm liên tục khác nhau tại một điểm thì khác nhau trên một cung mở, mà cung này có độ đo dương. Vậy chúng trùng nhau tại mọi điểm.

Với $g \in L^1(\mathbb{T})$, cả $P_s * (P_r * g)$ và $P_{rs} * g$ đều có các hệ số $s^{|n|} r^{|n|} \hat g(n) = (rs)^{|n|} \hat g(n)$. Theo @thm:fser-uniqueness, chúng bằng nhau hầu khắp nơi, và bằng nhau tại mọi điểm vì cả hai đều liên tục theo phần 4 (cùng với phần 3, cho phép đặt thừa số bị chặn ở vị trí thứ hai).
:::

::: solution exr:fser-dft-square
1. Với $\theta_j = 2\pi j/M$, các mẫu bằng $0$ tại $j = 0$ và $j = M/2$, bằng $1$ khi $1 \le j < M/2$, và bằng $-1$ khi $M/2 < j < M$. Đặt $z = e^{-2\pi i n/M}$, để $z^{M/2} = (-1)^n$. Dịch khoảng thứ hai đi $M/2$,
$$ c_n = \frac{1}{M} \big( 1 - (-1)^n \big) \sum_{j = 1}^{M/2 - 1} z^j . $$
Giá trị này bằng $0$ với $n$ chẵn. Với $n$ lẻ, $z \ne 1$ và $z^{M/2} = -1$, nên tổng cấp số nhân là $(z - z^{M/2})/(1 - z) = (1 + z)/(1 - z)$. Với $z = e^{-i\alpha}$ và $\alpha = 2\pi n/M$,
$$ \frac{1 + z}{1 - z} = \frac{e^{i\alpha/2} + e^{-i\alpha/2}}{e^{i\alpha/2} - e^{-i\alpha/2}} = -i \cot \frac{\alpha}{2} , $$
nên $c_n = -\frac{2i}{M} \cot \frac{\pi n}{M}$. Sóng vuông có $\hat f(n) = 2/(\pi i n) = -2i/(\pi n)$.
2. Với $x = \pi n/M$, $\frac{2}{M} \cot x = \frac{2}{\pi n} - \frac{2\pi n}{3 M^2} + O(n^3/M^4)$. Vậy $c_n - \hat f(n) = \frac{2\pi i n}{3 M^2} + O(n^3/M^4)$, có độ lớn khoảng $2\pi |n| / (3 M^2)$.
3. Phép kiểm thử tìm được sai số lớn nhất $9.8 \cdot 10^{-5}$ tại $n = \pm 49$, số lẻ lớn nhất có $|n| \le 50$. Phần 2 cho $2\pi \cdot 49 / (3 \cdot 1024^2) \approx 9.79 \cdot 10^{-5}$. Sai số tăng tuyến tính theo $n$, đó là độ lệch của công thức hình thang tại một bước nhảy.
:::

::: solution exr:fser-riemann-lebesgue-translation
1. Theo quy tắc tịnh tiến, $g(\theta) = f(\theta - \pi/n)$ có $\hat g(n) = e^{-i n \pi/n} \hat f(n) = -\hat f(n)$. Vậy $\hat f(n) - \hat g(n) = 2 \hat f(n)$, và vế trái là hệ số của $f - g$ tại $n$, tức là tích phân đã cho.
2. Áp dụng @eq:fser-coefficient-bound cho $f - g$, ta được $2 |\hat f(n)| \le \lVert f - f(\cdot - \pi/n) \rVert_1$. Khi $|n| \to \infty$, $\pi/n \to 0$, và @lem:fser-translation với $p = 1$ làm vế phải dần tới $0$.
3. $|f(\theta) - f(\theta - \pi/n)| \le C (\pi/|n|)^\alpha$ với mọi $\theta$. Vậy $\lVert f - f(\cdot - \pi/n) \rVert_1 \le C (\pi/|n|)^\alpha$, và phần 2 cho $|\hat f(n)| \le \frac{C}{2} (\pi/|n|)^\alpha$.
:::

::: solution exr:fser-convolution-proof
1. Cố định $\theta$ tại đó @eq:fser-convolution hội tụ tuyệt đối, và đặt $\psi = \theta - \varphi$. Miền mới $[\theta - \pi, \theta + \pi]$ có độ dài $2\pi$, nên theo @eq:fser-shift
$$ (f * g)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\psi) \, g(\theta - \psi) \, d\psi = (g * f)(\theta) . $$
2. Theo định lý Tonelli và @eq:fser-shift,
$$ \frac{1}{(2\pi)^3} \int \int \int |f(\theta - \varphi - \psi)| \, |g(\psi)| \, |k(\varphi)| \, d\psi \, d\varphi \, d\theta = \lVert f \rVert_1 \lVert g \rVert_1 \lVert k \rVert_1 < \infty . $$
Vậy với hầu hết mọi $\theta$, hàm $(\psi, \varphi) \mapsto f(\theta - \varphi - \psi) g(\psi) k(\varphi)$ khả tích. Với các $\theta$ như vậy, phần 1 của định lý cho $f * g \in L^1(\mathbb{T})$, và
$$ \big( (f * g) * k \big)(\theta) = \frac{1}{(2\pi)^2} \int \int f(\theta - \varphi - \psi) g(\psi) k(\varphi) \, d\psi \, d\varphi . $$
Trong tích phân bên trong, đặt $\chi = \psi + \varphi$ và dùng @eq:fser-shift. Sau đó định lý Fubini đổi thứ tự tích phân:
$$ \frac{1}{(2\pi)^2} \int f(\theta - \chi) \int g(\chi - \varphi) k(\varphi) \, d\varphi \, d\chi = \frac{1}{2\pi} \int f(\theta - \chi) (g * k)(\chi) \, d\chi = \big( f * (g * k) \big)(\theta) . $$
3. Với mọi $\theta$, $|f(\theta - \varphi) g(\varphi)| \le \lVert g \rVert_\infty |f(\theta - \varphi)|$ với hầu hết mọi $\varphi$, và $\frac{1}{2\pi} \int |f(\theta - \varphi)| \, d\varphi = \lVert f \rVert_1$ theo @eq:fser-shift. Vậy tích phân hội tụ, và $|(f * g)(\theta)| \le \lVert f \rVert_1 \lVert g \rVert_\infty$. Tiếp theo,
$$ |(f * g)(\theta) - (f * g)(\theta')| \le \frac{\lVert g \rVert_\infty}{2\pi} \int_{-\pi}^{\pi} |f(\theta - \varphi) - f(\theta' - \varphi)| \, d\varphi . $$
Với $u = \theta' - \varphi$, hàm dưới dấu tích phân là $|f(u + (\theta - \theta')) - f(u)|$, nên vế phải bằng $\lVert f(\cdot + (\theta - \theta')) - f \rVert_1 \lVert g \rVert_\infty$. Khi $\theta' \to \theta$, nó dần tới $0$ theo @lem:fser-translation.
4. Với $p = 1$ đây là phần 1, và với $p = \infty$ đây là phần 3. Cho $1 < p < \infty$, và cho $\mu$ là độ đo $|f(\varphi)| \, d\varphi / 2\pi$, có khối lượng $\lVert f \rVert_1$. Theo phần 3 của định lý, $|(f * g)(\theta)| \le \int |g(\theta - \varphi)| \, d\mu(\varphi)$, và theo bất đẳng thức Hölder với $1$ và $|g(\theta - \cdot)|$,
$$ |(f * g)(\theta)|^p \le \lVert f \rVert_1^{p - 1} \int |g(\theta - \varphi)|^p \, d\mu(\varphi) . $$
Lấy tích phân theo $\theta$ với $d\theta/2\pi$, rồi dùng định lý Tonelli và @eq:fser-shift: $\lVert f * g \rVert_p^p \le \lVert f \rVert_1^{p - 1} \lVert g \rVert_p^p \lVert f \rVert_1$.
:::

::: solution exr:fser-bv-proof
1. Như trong chứng minh, $R = \sum_{k = 1}^{K} f_k (E_k - E_{k-1})$ với $E_0 = E_K$. Khi đó
$$ R = \sum_{k = 1}^{K} f_k E_k - \sum_{k = 0}^{K - 1} f_{k+1} E_k = \sum_{k = 1}^{K} f_k E_k - \sum_{k = 1}^{K} f_{k+1} E_k , $$
vì số hạng $f_1 E_0$ bằng $f_{K+1} E_K$. Vậy $|R| \le \frac{1}{|n|} \sum_{k = 1}^{K} |f_k - f_{k+1}|$. Số hạng cuối là $|f(\pi) - f(\theta_1)| = |f(-\pi) - f(\theta_1)|$, nên tổng chạy trên phân hoạch $-\pi < \theta_1 < \dots < \theta_K = \pi$ và không vượt quá $W$. Ước lượng tổng Riemann của chứng minh không đổi, và $2\pi |\hat f(n)| \le W/|n|$.
2. Với $f(0) = f(\pm\pi) = 0$, biến phân bằng $1 + 2 + 1 = 4$: từ $0$ xuống $-1$ tại $-\pi$, từ $-1$ lên $1$ qua $0$, và từ $1$ về $0$ tại $\pi$. Vậy $W/(2\pi |n|) = 2/(\pi |n|)$, đúng bằng $|\hat f(n)|$ với $n$ lẻ.
3. Cho $\tilde g = g$ trên $[-\pi, \pi)$ và $\tilde g(\pi) = g(-\pi)$. Hàm này có cùng các hệ số như $g$. Trong một tổng biến phân của $\tilde g$ trên một phân hoạch của $[-\pi, \pi]$, chỉ số hạng cuối thay đổi, và thay đổi không quá $|g(\pi) - g(-\pi)| \le V$. Vậy $\tilde g$ có biến phân $W \le 2V$, và phần 1 cho $|\hat g(n)| \le 2V/(2\pi |n|) = V/(\pi |n|)$.
:::

::: solution exr:fser-odd-fourth
1. Với $u = x - \pi$, $g = \frac{u^2}{4} - \frac{\pi^2}{12}$ khi $|u| \le \pi$. Khi đó
$$ \int_{-\pi}^{\pi} \Big( \frac{u^4}{16} - \frac{\pi^2 u^2}{24} + \frac{\pi^4}{144} \Big) du = 2\pi^5 \Big( \frac{1}{80} - \frac{1}{72} + \frac{1}{144} \Big) = \frac{2\pi^5}{180} , $$
nên $\lVert g \rVert_2^2 = \pi^4/180$. Các hệ số bằng $0$ tại $0$ và bằng $1/(2n^2)$ tại các chỗ khác, và @thm:hilb-parseval cho $\pi^4/180 = \sum_{n \ne 0} \frac{1}{4 n^4} = \frac12 \sum_{n \ge 1} \frac{1}{n^4}$. Vậy $\sum 1/n^4 = \pi^4/90$, giá trị của @exr:hilb-basel-four.
2. Các số hạng chẵn cho $\sum 1/(2m)^4 = \frac{1}{16} \cdot \frac{\pi^4}{90}$, nên các số hạng lẻ cho $\frac{15}{16} \cdot \frac{\pi^4}{90} = \frac{\pi^4}{96}$.
3. $\lVert |\theta| \rVert_2^2 = \pi^2/3$ (@chk:fser-circle). Các hệ số là $\pi/2$ tại $0$ và $-2/(\pi k^2)$ tại các $k$ lẻ. Đẳng thức Parseval cho $\frac{\pi^2}{3} = \frac{\pi^2}{4} + 2 \sum_{k \text{ odd}, k > 0} \frac{4}{\pi^2 k^4}$, nên $\sum_{k \text{ odd}} 1/k^4 = \frac{\pi^2}{12} \cdot \frac{\pi^2}{8} = \frac{\pi^4}{96}$.
:::

::: solution exr:fser-heat-ring
1. Một đạo hàm cấp $j$ theo $\theta$ và cấp $l$ theo $t$ nhân số hạng thứ $n$ với $(i n)^j (-n^2)^l$. Khi $t \ge t_0$, độ lớn của nó không vượt quá $\lVert f \rVert_1 |n|^{j + 2l} e^{-n^2 t_0}$, theo @eq:fser-coefficient-bound. Các cận này khả tổng, vì $|n|^{m} e^{-n^2 t_0} \le C_m e^{-|n| t_0}$ với một hằng số $C_m$ nào đó. Theo tiêu chuẩn M, mọi chuỗi này hội tụ đều, và theo @thm:uniform-limit-derivative, áp dụng cho phần thực và phần ảo, chúng là các đạo hàm của $u$. Mỗi số hạng là một nghiệm của @eq:fser-heat, nên $u$ cũng vậy.
2. $|u(\theta, t) - \hat f(0)| \le \sum_{n \ne 0} \lVert f \rVert_1 e^{-n^2 t} \le 2 \lVert f \rVert_1 \sum_{n \ge 1} e^{-n t} = 2 \lVert f \rVert_1 \frac{e^{-t}}{1 - e^{-t}}$, vì $n^2 \ge n$. Biểu thức này dần tới $0$ khi $t \to \infty$.
3. Theo @eq:fser-three-waves, $\operatorname{sign}(y + \frac{\pi}{2}) \sim \frac{4}{\pi} \sum_{k \text{ odd}} \frac{\sin(k y + k\pi/2)}{k}$. Với $k = 2m + 1$ lẻ, $\sin(k y + k\pi/2) = (-1)^m \cos k y$. Vậy vế trái của Fourier bằng $\frac{\pi}{4}$ nhân với chuỗi của $h(y) = \operatorname{sign}(y + \frac{\pi}{2})$, được mở rộng với chu kỳ $2\pi$. Trên $[-\pi, \pi]$, $h = 1$ khi $|y| < \frac{\pi}{2}$ và $h = -1$ khi $\frac{\pi}{2} < |y| \le \pi$. Chuỗi biểu diễn $\frac{\pi}{4}$ trên $|y| < \frac{\pi}{2}$ và $-\frac{\pi}{4}$ trên $\frac{\pi}{2} < |y| \le \pi$, và nó bằng $0$ tại $y = \pm\frac{\pi}{2}$.
:::

::: solution exr:fser-riemann-lemma
1. $I_j$ có độ dài $2\pi/n$, đúng một chu kỳ của $\cos n\theta$, nên $\int_{I_j} \cos n\theta \, d\theta = 0$. Khi đó
$$ \Big| \int_{I_j} f(\theta) \cos n\theta \, d\theta \Big| = \Big| \int_{I_j} \big( f(\theta) - m_j \big) \cos n\theta \, d\theta \Big| \le \int_{I_j} (f - m_j) \le (M_j - m_j) \frac{2\pi}{n} . $$
Lấy tổng theo $j$.
2. Cho $\varepsilon > 0$, $B = \sup |f|$, và theo @thm:riemann-criterion, cho $P$ là một phân hoạch có $k$ điểm với $U(f, P) - L(f, P) < \varepsilon$. Các khoảng $I_j$ không chứa điểm nào của $P$ ở phần trong thì nằm trong các khoảng của $P$. Trên một $I_j$ như vậy, dao độ $M_j - m_j$ không vượt quá dao độ trên khoảng của $P$ chứa nó. Vậy các $I_j$ này đóng góp không quá $\varepsilon$ vào tổng của phần 1. Có nhiều nhất $k$ khoảng $I_j$ chứa một điểm của $P$ ở phần trong, và chúng đóng góp không quá $k \cdot 2B \cdot 2\pi/n$. Vậy tổng nhỏ hơn $2\varepsilon$ khi $n$ lớn. Lập luận tương tự áp dụng cho $\sin n\theta$, mà tích phân trên $I_j$ cũng bằng $0$.
3. $|\theta|^{-1/2}$ không bị chặn gần $0$, nên $M_j = \infty$ trên khoảng tại $0$, và cận của phần 1 là vô hạn. Hàm này không khả tích Riemann, chỉ khả tích suy rộng. Chứng minh của @thm:fser-riemann-lebesgue chỉ cần $f \in L^1(\mathbb{T})$: nó xấp xỉ $f$ trong $L^1$ bằng các hàm bậc thang, và $|\hat f(n) - \hat g(n)| \le \lVert f - g \rVert_1$ kiểm soát phần còn lại.
:::
