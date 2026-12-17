---
title: "Lời giải"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/solutions.md
source_hash: "72ae35db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:strm-problems
1. Nhân với $e^{2t}$. Vì $(e^{2t} y')' = e^{2t} (y'' + 2 y')$, phương trình là $(e^{2t} y')' + \lambda e^{2t} y = 0$, với $p = w = e^{2t}$ và $q = 0$.
2. Điều kiện $y'(a) = 0$ là $\cos\alpha \, y(a) - \sin\alpha \, p(a) y'(a) = 0$ với $\alpha = \frac{\pi}{2}$. Điều kiện $y(b) = 0$ có $\beta = \pi$.
3. Trên $[0, 1]$ nó là kỳ dị, vì $p(t) = t$ triệt tiêu tại $0$. Trên $[1, 2]$ nó là chính quy: $p = t$ thuộc lớp $C^1$ và dương, $q = 0$ và $w = 1$.
:::

::: answer chk:strm-self-adjoint
1. $\langle 1, t \rangle_w = \int_{-1}^1 t (1 + t^2) \, dt = 0$, vì hàm dưới dấu tích phân là hàm lẻ.
2. Với $y = t$, $L y = -(t^2)' = -2t$, và với $z = 1$, $L z = 0$. Vậy $z L y - y L z = -2t$, và $-\big( p (y' z - y z') \big)' = -(t^2)' = -2t$.
3. Không. Theo @prop:strm-simple, mọi hàm riêng của một trị riêng là bội của một hàm, và $\sin t$ và $\cos t$ độc lập tuyến tính.
:::

::: answer chk:strm-sturm
1. Cho $[s, s + \pi]$ là một khoảng như vậy. Hàm $\sin(t - s)$ là nghiệm của $y'' + y = 0$ và có các không điểm liên tiếp $s$ và $s + \pi$. Vì $2 + \sin t \ge 1$ và hai hệ số không bằng nhau trên khoảng đó, @thm:strm-comparison cho một không điểm của mọi nghiệm trong $(s, s + \pi)$.
2. Không. Trên $[0, 1]$ hệ số thỏa $e^t \le e$, nên theo @ex:strm-spacing các không điểm liên tiếp cách nhau ít nhất $\pi / \sqrt{e} = 1.91$.
3. Có. Đó là phương trình Euler của @ex:strm-kneser với $c = 1 > \frac14$, với các nghiệm $\sqrt{t} \cos\big( \frac{\sqrt3}{2} \ln t - \varphi \big)$.
:::

::: answer chk:strm-pruefer
1. Với $y = \sin t$, $p y' = \cos t$, nên $\rho = 1$ và $\theta = t$. Khi đó $\theta' = 1 = \cos^2 t + \sin^2 t$, chính là @eq:strm-pruefer với $p = 1$ và $Q = 1$.
2. $y'(a) = 0$ có nghĩa là $\cos\theta(a) = 0$, nên $\theta(a) = \frac{\pi}{2}$.
3. Với $\lambda = 1$, $y = \sin t$ và $\theta = t$, nên $\theta(\pi, 1) = \pi$. Với $\lambda = 4$, $y = \frac12 \sin 2t$ có các không điểm $\frac{\pi}{2}$ và $\pi$, tại đó góc đi qua $\pi$ và đạt tới $2\pi$. Vậy $\theta(\pi, 4) = 2\pi$.
:::

::: answer chk:strm-oscillation
1. Bốn, theo @thm:strm-oscillation.
2. $\ell = \int_0^1 (1 + t) \, dt = \frac32$, và $\lambda_{10} \approx (10 \pi / 1.5)^2 = 438.6$.
3. Trị riêng $\lambda_3$, vì hàm riêng thứ $k$ có $k - 1$ không điểm.
:::

::: answer chk:strm-expansion
1. Phương trình $L y + c w y = \mu w y$ là $L y = (\mu - c) w y$. Vậy $y$ là một hàm riêng của bài toán mới ứng với $\mu$ đúng khi nó là một hàm riêng của bài toán cũ ứng với $\mu - c$, với cùng các điều kiện.
2. $f = \frac{1}{\sqrt2} \varphi_1 + \frac{3}{\sqrt2} \varphi_2$, nên $c_1 = \frac{1}{\sqrt2}$, $c_2 = \frac{3}{\sqrt2}$ và $c_k = 0$ với $k \ge 3$.
3. Các số $1/\lambda_k$, $k \ge 1$, theo phần 1 của @prop:strm-green-compact. Số $0$ không phải là một trị riêng của $K$, vì $K f = 0$ chỉ khi $f = 0$.
:::

::: answer chk:strm-rayleigh
1. $R[\sin \pi t] = \int_0^1 \pi^2 \cos^2 \pi t \, dt / \int_0^1 \sin^2 \pi t \, dt = \pi^2$.
2. Nó liên tục, thuộc lớp $C^1$ trên $[0, \frac12]$ và trên $[\frac12, 1]$, và triệt tiêu tại $0$ và $1$. Đạo hàm của nó là $\pm 1$, nên tử số bằng $1$, và mẫu số là $2 \int_0^{1/2} t^2 \, dt = \frac{1}{12}$. Vậy $R = 12$.
3. Từ $1 \le w \le 2$, $\frac12 \int y'^2 / \int y^2 \le R[y] \le \int y'^2 / \int y^2$. Lấy cực tiểu theo $y$ cho $\frac{\pi^2}{2} \le \lambda_1 \le \pi^2$.
:::

## Bài tập

::: solution exr:strm-forms
1. $(\sqrt{1 - t^2} \, y')' = \sqrt{1 - t^2} \, y'' - \frac{t}{\sqrt{1 - t^2}} y'$. Vậy chia cho $\sqrt{1 - t^2}$ cho $(\sqrt{1 - t^2} \, y')' + \frac{\lambda}{\sqrt{1 - t^2}} y = 0$, với $p = \sqrt{1 - t^2}$, $q = 0$ và $w = (1 - t^2)^{-1/2}$.
2. Nhân với $e^{-t^2}$ cho $(e^{-t^2} y')' + \lambda e^{-t^2} y = 0$, với $p = w = e^{-t^2}$ và $q = 0$.
3. Nhân với $e^{-t}$ cho $(t e^{-t} y')' + \lambda e^{-t} y = 0$, với $p = t e^{-t}$, $w = e^{-t}$ và $q = 0$.
4. Trên $[-\frac12, \frac12]$, các bài toán Chebyshev và Hermite là chính quy, còn bài toán Laguerre thì không, vì $p = t e^{-t} \le 0$ khi $t \le 0$. Trên $[1, 2]$, các bài toán Hermite và Laguerre là chính quy, còn hệ số $\sqrt{1 - t^2}$ của Chebyshev không xác định. Trên toàn bộ các khoảng, cả ba đều kỳ dị: Chebyshev có $p(\pm 1) = 0$ và $w$ không bị chặn, Hermite có khoảng không bị chặn, và Laguerre có $p(0) = 0$ và khoảng không bị chặn.
:::

::: solution exr:strm-mixed
1. $y(0) = 0$ cho $\alpha = 0$, và $y'(1) = 0$ cho $\beta = \frac{\pi}{2}$.
2. Với $\lambda = 0$, các nghiệm với $y(0) = 0$ là $c t$, và $y'(1) = c = 0$. Với $\lambda = -\nu^2 < 0$, chúng là $c \sinh \nu t$ với $y'(1) = c \nu \cosh \nu \ne 0$ khi $c \ne 0$. Với $\lambda = \mu^2 > 0$, chúng là $c \sin \mu t$, và $y'(1) = c \mu \cos \mu = 0$ đòi hỏi $\mu = (k - \frac12)\pi$. Vậy $\lambda_k = \big( (k - \frac12)\pi \big)^2$ với các hàm riêng $\sin\big( (k - \frac12)\pi t \big)$. Các không điểm của chúng trong $(0, 1)$ là $t = j / (k - \frac12)$ với $1 \le j < k - \frac12$, tức là $j = 1, \dots, k - 1$.
3. Nghiệm là $y = \sin(\mu t) / \mu$ với $y' = \cos \mu t$, nên $\tan\theta = \tan(\mu t) / \mu$ và $\theta$ đi qua $j \pi$ tại $t = j\pi / \mu$. Tại $\mu = (k - \frac12)\pi$ ta có $y'(1) = 0$ và $y(1) \ne 0$, và góc đã đi qua các mức $\pi, \dots, (k - 1)\pi$. Vậy $\theta(1) = \frac{\pi}{2} + (k - 1)\pi = \beta + (k - 1)\pi$.
:::

::: solution exr:strm-sine-zeros
1. $\sin 3t$ và $\cos 3t$ là các nghiệm độc lập tuyến tính của $y'' + 9 y = 0$, nên @thm:strm-separation áp dụng được.
2. Các hệ số $9 \le 10$ không bằng nhau, nên trường hợp ngoại lệ của @thm:strm-comparison không xảy ra, và mọi nghiệm của $y'' + 10 y = 0$ có một không điểm nằm giữa các không điểm liên tiếp $\frac{j\pi}{3}$ và $\frac{(j+1)\pi}{3}$ của $\sin 3t$.
3. Các nghiệm là $A \sin(\sqrt8 \, t - \varphi)$, với các không điểm liên tiếp cách nhau $\pi / \sqrt8 = 1.11 > 1$.
:::

::: solution exr:strm-rayleigh-parabola
1. $\int_0^1 (1 - 2t)^2 \, dt = \frac13$ và $\int_0^1 t^2 (1 - t)^2 \, dt = \frac{1}{30}$, nên $R = 10$, cao hơn $\pi^2 = 9.8696$ khoảng $1.3$ phần trăm.
2. $R = 12$, như trong lời giải của @chk:strm-rayleigh.
3. Với $y = t - t^3$, $\int_0^1 (1 - 3t^2)^2 \, dt = \frac45$ và $\int_0^1 (t - t^3)^2 \, dt = \frac{8}{105}$, nên $R = 10.5$. Theo đẳng thức Parseval, như trong chứng minh phần 2 của @thm:strm-rayleigh, $R[y] - \lambda_1$ là trung bình có trọng của các khoảng cách $\lambda_k - \lambda_1$ với các trọng $c_k^2 / \sum_j c_j^2$. Hàm $t (1 - t)$ đối xứng qua $\frac12$, nên các hệ số của nó ứng với các mode chẵn $\sin 2j\pi t$ bằng $0$. Thừa số $1 + t$ phá vỡ tính đối xứng và cho một hệ số ứng với $\sin 2\pi t$, mà khoảng cách $\lambda_2 - \lambda_1 = 3\pi^2$ của nó lớn.
:::

::: solution exr:strm-lagrange
1. $L t = -1 + t^2$ và $L t^2 = -(2t + 2t^2)' + t^3 = -2 - 4t + t^3$. Khi đó $z L y - y L z = t^4 - t^2 + 2t + 4t^2 - t^4 = 3t^2 + 2t$, với tích phân bằng $2$. Vế phải là $\big[ (1 + t)(t \cdot 2t - 1 \cdot t^2) \big]_0^1 = \big[ (1 + t) t^2 \big]_0^1 = 2$.
2. Tại $0$ cả hai hàm đều triệt tiêu. Tại $1$, $y' = -y$ và $z' = -z$, nên $y z' - y' z = -y z + y z = 0$.
3. $y = t$ và $z = 1$ có $y(0) = 0$ và $z'(0) = 0$, và $p (y z' - y' z) = -1$ tại $0$. Mệnh đề đòi hỏi cả hai hàm thỏa cùng một điều kiện tại mỗi đầu mút.
:::

::: solution exr:strm-expansion-one
1. $\langle 1, \varphi_k \rangle = \sqrt2 \int_0^1 \sin\big( (k - \frac12)\pi t \big) \, dt = \frac{\sqrt2}{(k - \frac12)\pi} \big( 1 - \cos (k - \frac12)\pi \big) = \frac{\sqrt2}{(k - \frac12)\pi}$. Theo phần 2 của @thm:strm-expansion, chuỗi $\sum_k \langle 1, \varphi_k \rangle \varphi_k$ hội tụ tới $1$ theo chuẩn, và $\langle 1, \varphi_k \rangle \varphi_k = \frac{2}{(k - \frac12)\pi} \sin\big( (k - \frac12)\pi t \big)$.
2. Đẳng thức Parseval cho $\sum_k \frac{2}{(k - \frac12)^2 \pi^2} = \| 1 \|^2 = 1$, nên $\sum_k \frac{8}{(2k - 1)^2} = \pi^2$.
3. Mọi tổng riêng đều triệt tiêu tại $0$. Giả sử chuỗi hội tụ đều trên $[0, 1]$. Khi đó tổng của nó liên tục, với cùng các hệ số như $1$, do đó bằng $1$ theo phần 1 của định lý, và giá trị của nó tại $0$ sẽ bằng $1$. Vậy sự hội tụ không đều gần $0$.
:::

::: solution exr:strm-airy-zeros
1. Trên $[0, 10]$ ta có $1 \le 1 + t \le 11$, và @ex:strm-spacing cho $\frac{\pi}{\sqrt{11}} = 0.947 \le t_2 - t_1 \le \pi$.
2. Vì $1 + t \ge 1$, phép so sánh với $\sin(t - s)$ trong @thm:strm-comparison cho một không điểm trong mỗi khoảng mở $(s, s + \pi)$. Ba khoảng rời nhau $(0, \pi)$, $(\pi, 2\pi)$ và $(2\pi, 3\pi)$ nằm trong $[0, 10]$, nên có ít nhất $3$ không điểm. Mười hai không điểm sẽ trải trên một đoạn dài ít nhất $11 \cdot 0.947 > 10$, nên có nhiều nhất $11$ không điểm.
3. Trên $[0, 5]$ ta có $1 \le 1 + t \le 6$. Các khoảng cách ít nhất là $\pi / \sqrt6 = 1.28$, nên có nhiều nhất $4$ không điểm, và $(0, \pi)$ cho ít nhất $1$. Trên $[5, 10]$ ta có $6 \le 1 + t \le 11$. Mỗi khoảng mở có độ dài $\pi / \sqrt6 = 1.28$ chứa một không điểm, và ba khoảng rời nhau như vậy nằm vừa trong $[5, 10]$, nên có ít nhất $3$ không điểm. Các khoảng cách ít nhất là $0.947$, nên có nhiều nhất $6$. Gộp lại, có từ $4$ tới $10$ không điểm trong $[0, 10]$.
4. $\frac{1}{\pi} \int_0^{10} \sqrt{1 + t} \, dt = \frac{2}{3\pi} \big( 11^{3/2} - 1 \big) = 7.53$. Điều này khớp với $7$ không điểm của $u$ trong hình.
:::

::: solution exr:strm-pruefer-explicit
1. $y = \sin(\mu t)/\mu$ và $y' = \cos \mu t$, nên $\tan\theta = y / y' = \tan(\mu t)/\mu$. Góc đi qua $j\pi$ đúng tại các không điểm $j\pi / \mu$ của $y$. Nếu $\theta(1) = k\pi$ thì $y(1) = 0$, nên $\mu = j\pi$ với một $j$ nào đó, và góc đã đi qua $\pi, \dots, (j - 1)\pi$ trước $t = 1$, nên $j = k$.
2. $y = \sinh(\nu t)/\nu$ và $y' = \cosh \nu t > 0$, nên $\theta \in (0, \frac{\pi}{2})$ với $\tan\theta = \tanh(\nu t)/\nu$. Tại $t = 1$ giá trị này nhiều nhất là $1/\nu$, nên $\theta(1) \to 0$.
3. $\cot\theta(1) = y'(1)/y(1)$ bằng $\nu \coth \nu$ khi $\lambda = -\nu^2$, bằng $1$ khi $\lambda = 0$, và bằng $\mu \cot \mu$ khi $\lambda = \mu^2$. Biểu thức thứ nhất giảm khi $\lambda$ tăng tới $0$, vì $\nu \coth \nu$ tăng theo $\nu$. Biểu thức cuối có đạo hàm theo $\mu$ là $(\sin \mu \cos \mu - \mu)/\sin^2 \mu < 0$. Vì $\cot$ giảm trên mỗi khoảng $(j\pi, (j + 1)\pi)$ và $\theta(1)$ liên tục, $\theta(1)$ tăng giữa các giá trị $\mu = k\pi$. Tại $\mu = k\pi$, giá trị $\mu \cot\mu$ nhảy từ $-\infty$ lên $+\infty$, nên $\theta(1)$ đi qua $k\pi$ từ dưới lên, và nó cũng tăng tại đó.
:::

::: solution exr:strm-periodic
1. Số hạng biên là $p (y z' - y' z)$ tại $2\pi$ trừ đi giá trị của nó tại $0$. Với $p = 1$ và các giá trị bằng nhau của $y, y', z, z'$ tại hai đầu mút, nó bằng $0$. Khi đó chứng minh của @thm:strm-real-orthogonal áp dụng được mà không cần thay đổi gì.
2. Cả hai đều tuần hoàn chu kỳ $2\pi$ và là nghiệm của $-y'' = y$. Chứng minh của @prop:strm-simple dùng việc cả hai hàm riêng thỏa cùng một điều kiện tách tại $a$, điều buộc định thức Wronski của chúng triệt tiêu tại đó. Các điều kiện tuần hoàn không cho điều kiện nào chỉ liên quan tới đầu mút $a$, và định thức Wronski của $\cos t$ và $\sin t$ bằng $1$.
3. Các hàm riêng $A \sin(n t + \varphi)$ có $2n$ không điểm trong $[0, 2\pi)$: $2n - 1$ không điểm trong $(0, 2\pi)$ khi có một không điểm tại $0$, và $2n$ trong trường hợp còn lại. Số không điểm không phải là $k - 1$ với trị riêng thứ $k$, và thậm chí nó không được xác định bởi trị riêng.
:::

::: solution exr:strm-lower-bound
1. Cho $L y = \lambda w y$ với $y \ne 0$ thực. Tích phân từng phần cho $\lambda \int w y^2 = \int (p y'^2 + q y^2) + \cot\alpha \, y(a)^2 - \cot\beta \, y(b)^2$, trong đó một số hạng được bỏ đi khi $\alpha = 0$ hoặc $\beta = \pi$. Với các góc đã cho, $\cot\alpha \ge 0$ và $\cot\beta \le 0$, nên $\lambda \int w y^2 \ge \int q y^2 \ge \min(q/w) \int w y^2$.
2. Nếu $q \ge 0$ thì $\lambda \ge 0$, và $\lambda = 0$ đòi hỏi $\int p y'^2 = 0$, nên $y$ là một hằng số $c \ne 0$, và khi đó $q = 0$ và cả hai số hạng biên đều triệt tiêu, nên $\cot\alpha = \cot\beta = 0$: bài toán Neumann với $q = 0$.
3. Điều kiện $y'(1) = 2 y(1)$ có $\cot\beta = 2$, nên $\beta < \frac{\pi}{2}$. Với $\lambda = -\nu^2$, nghiệm $\sinh \nu t$ thỏa điều kiện khi $\nu \cosh\nu = 2 \sinh \nu$, tức là $\tanh \nu = \frac{\nu}{2}$. Phương pháp Newton cho $\nu = 1.9150$, nên $\lambda = -3.6673$ là một trị riêng.
:::

::: solution exr:strm-compute
1. Năm trị riêng đầu tiên là $6.637406$, $35.709789$, $93.272832$, $179.570578$ và $294.623875$.
2. Các hàm riêng có $0$, $1$, $2$, $3$ và $4$ không điểm trong $(0, 1)$, như @thm:strm-oscillation khẳng định.
3. Các độ lệch là $-0.3206$, $-0.4242$, $-0.4533$, $-0.4664$ và $-0.4738$, đang tiến về $-\frac12$ như trong @fig:strm-weyl.
4. Với $\lambda_5$, các sai số với $n = 250, 500, 1000$ bước là $0.368$, $0.0369$ và $0.00235$. Các tỉ số $10.0$ và $15.7$ tiến tới $16 = 2^4$, thừa số của một phương pháp cấp $4$. Tỉ số thứ nhất xa $16$ hơn, vì với $n = 250$ sai số chưa đạt tới dạng tiệm cận $C n^{-4}$ của nó.
:::

::: solution exr:strm-lean
Đạo hàm của $t \mapsto n \pi t$ là $n\pi$, từ `hasDerivAt_id` và `HasDerivAt.const_mul`. Quy tắc dây chuyền ở dạng `HasDerivAt.sin` và `HasDerivAt.cos` cho hai đạo hàm, và `ring` khớp các dạng. Các giá trị tại $0$ và $1$ suy ra từ `Real.sin_zero` và `Real.sin_nat_mul_pi`, mà `simp` tìm được. Tệp đã được kiểm tra với Mathlib.

```lean
open Real

theorem sin_mode_deriv (n t : ℝ) :
    HasDerivAt (fun t => Real.sin (n * π * t)) (n * π * Real.cos (n * π * t)) t := by
  have h : HasDerivAt (fun t => n * π * t) (n * π) t := by
    simpa using (hasDerivAt_id t).const_mul (n * π)
  convert h.sin using 1
  ring

theorem sin_mode_deriv2 (n t : ℝ) :
    HasDerivAt (fun t => n * π * Real.cos (n * π * t))
      (-(n * π) ^ 2 * Real.sin (n * π * t)) t := by
  have h : HasDerivAt (fun t => n * π * t) (n * π) t := by
    simpa using (hasDerivAt_id t).const_mul (n * π)
  convert h.cos.const_mul (n * π) using 1
  ring

theorem sin_mode_ends (n : ℕ) :
    Real.sin ((n : ℝ) * π * 0) = 0 ∧ Real.sin ((n : ℝ) * π * 1) = 0 := by
  constructor
  · simp
  · simp
```
:::

::: solution exr:strm-picone
1. Đặt $F = \frac{u}{v} (p_1 u' v - p_2 u v') = p_1 u u' - p_2 u^2 \frac{v'}{v}$. Với $(p_1 u')' = -Q_1 u$ và $(p_2 v')' = -Q_2 v$,
$$ F' = -Q_1 u^2 + p_1 u'^2 + Q_2 u^2 - p_2 \Big( \frac{2 u u' v'}{v} - \frac{u^2 v'^2}{v^2} \Big) , $$
và vế phải của đồng nhất thức khai triển ra cùng biểu thức đó.
2. Nếu $v \ne 0$ trên $[t_1, t_2]$ thì $F$ thuộc lớp $C^1$ ở đó và triệt tiêu tại $t_1$ và $t_2$, nơi $u = 0$. Vậy tích phân của vế phải bằng $0$. Cả ba số hạng đều không âm, nên mỗi số hạng triệt tiêu, và $u' v - u v' = 0$ cho $(u/v)' = 0$. Khi đó $u = c v$, và $u(t_1) = 0$ với $v(t_1) \ne 0$ cho $c = 0$, nên $u = 0$, điều này sai.
3. Vậy $v$ có một không điểm trong $[t_1, t_2]$. Với $p_1 = p_2$, đây là dạng của @thm:strm-comparison với khoảng đóng, được phát biểu sau chứng minh của nó, dạng bao gồm cả trường hợp ngoại lệ $v = c u$. Đồng nhất thức mở rộng nó cho $p_1 \ge p_2$.
:::

::: solution exr:strm-liouville
1. Viết $' = d/dt$ và dùng $s' = \sqrt{w/p}$, nên $p s' = \sqrt{p w} = m^2$. Khi đó $p y' = p s' (u/m)_s = m u_s - u m_s$, và $(p y')' = s' (m u_{ss} - u m_{ss})$. Phương trình trở thành $-s' (m u_{ss} - u m_{ss}) + q u / m = \lambda w u / m$. Chia cho $s' m$ và dùng $s' m^2 = w$ cho $-u_{ss} + \big( \frac{q}{w} + \frac{m_{ss}}{m} \big) u = \lambda u$. Vì $m > 0$, $u$ triệt tiêu đúng tại những chỗ $y$ triệt tiêu.
2. Góc Prüfer của $u$ là nghiệm của @eq:strm-pruefer với $p = 1$ và $Q = \lambda - \tilde q$, một hàm nằm giữa $\lambda - C$ và $\lambda + C$. Theo @lem:strm-angle-comparison, $\theta_{\lambda - C} \le \theta \le \theta_{\lambda + C}$, trong đó $\theta_\mu$ là góc ứng với hằng số $\mu$ có cùng giá trị ban đầu $0$. Với $\mu > 0$, góc $\theta_\mu$ là góc của $\sin(\sqrt\mu \, s)$, nên $\theta_\mu(\ell) \ge k\pi$ đúng khi $\sqrt\mu \, \ell \ge k\pi$, và với $\mu \le 0$ nó luôn ở dưới $\pi$. Tại $\lambda = \lambda_k$, góc bằng $k\pi$ tại $\ell$, nên $\theta_{\lambda_k + C}(\ell) \ge k\pi$ cho $\lambda_k + C \ge (k\pi/\ell)^2$, và $\theta_{\lambda_k - C}(\ell) \le k\pi$ cho $\lambda_k - C \le (k\pi/\ell)^2$.
3. Vậy $\lambda_k = (k\pi/\ell)^2 + O(1)$, điều này kéo theo @eq:strm-weyl. Với @ex:strm-euler, $s = \ln(1 + t)$, $\ell = \ln 2$ và $m = (1 + t)^{-1/2} = e^{-s/2}$, nên $\tilde q = m_{ss}/m = \frac14$ và $C = \frac14$. Các trị riêng chính xác $(k\pi/\ln 2)^2 + \frac14$ đạt đúng chặn trên.
:::

::: solution exr:strm-green-sum
1. Theo @eq:bvp-green-eigen, $\int_0^1 G_0(t, s) \sin(k\pi s) \, ds = \sin(k\pi t)/(k\pi)^2$, và sau khi nhân với $\sqrt2$ đây chính là $K \varphi_k = \varphi_k / \lambda_k$.
2. $\varphi_k(\frac12)^2 = 2 \sin^2 \frac{k\pi}{2}$ bằng $2$ khi $k$ lẻ và bằng $0$ khi $k$ chẵn, nên vế trái là $\frac{2}{\pi^4} \sum_{k \text{ odd}} k^{-4} = \frac{1}{48}$. Ở vế phải, $G_0(\frac12, s) = \frac{s}{2}$ khi $s \le \frac12$ và $\frac{1 - s}{2}$ khi $s \ge \frac12$, nên $\int_0^1 G_0(\frac12, s)^2 \, ds = 2 \int_0^{1/2} \frac{s^2}{4} \, ds = \frac{1}{48}$.
3. Các hệ số của $g = G_0(\frac12, \cdot)$ là $\langle g, \varphi_k \rangle = K \varphi_k(\frac12) = \varphi_k(\frac12)/\lambda_k$, nên vế trái là $\sum_k \langle g, \varphi_k \rangle^2$. Đẳng thức Parseval trong phần 2 của @thm:strm-expansion nói rằng tổng này bằng $\| g \|^2$, chính là vế phải.
:::

::: solution exr:strm-interlace-modes
1. $y_k$ là nghiệm của $(p y')' + Q_k y = 0$ với $Q_k = \lambda_k w - q$, và $Q_{k+1} - Q_k = (\lambda_{k+1} - \lambda_k) w > 0$. Vậy trường hợp ngoại lệ của @thm:strm-comparison bị loại trừ, và $y_{k+1}$ có một không điểm nằm thực sự giữa hai không điểm liên tiếp của $y_k$. Với các điều kiện Dirichlet, $a$ và $b$ là các không điểm của $y_k$.
2. Các không điểm $a = z_0 < z_1 < \dots < z_k = b$ của $y_k$ tạo thành $k$ khoảng, và mỗi khoảng chứa một không điểm của $y_{k+1}$ ở phần trong của nó. Theo @thm:strm-oscillation, $y_{k+1}$ có đúng $k$ không điểm trong $(a, b)$, nên mỗi khoảng chứa đúng một không điểm.
3. $y_2$ có không điểm $0.4142$, và $y_3$ có các không điểm $0.2599$ và $0.5874$, mỗi không điểm nằm trong một khoảng $(0, 0.4142)$ và $(0.4142, 1)$. $y_4$ có các không điểm $0.1892$, $0.4142$ và $0.6818$, mỗi không điểm nằm trong một khoảng $(0, 0.2599)$, $(0.2599, 0.5874)$ và $(0.5874, 1)$.
:::

::: solution exr:strm-sturm-paper
1. Phần thứ nhất nói rằng $V''$ triệt tiêu và đổi dấu giữa $x$ và $X$ ít nhất bằng số lần $V'$ làm vậy. Ngoài ra, đếm từ $x$, mỗi không điểm của $V'$ lớn hơn không điểm cùng thứ hạng của $V''$.
2. Với $V = \rho \sin\theta$ và $K \frac{dV}{dx} = \rho \cos\theta$, tỉ số $K \frac{dV}{dx} / V$ là $\cot\theta$. Điều kiện nói rằng $\cot\theta''(x) \le \cot\theta'(x)$, và vì $\cot$ giảm trên $(0, \pi)$, điều này có nghĩa là $\theta''(x) \ge \theta'(x)$.
3. Các góc là nghiệm của $\theta' = f'(x, \theta)$ và $\theta'' = f''(x, \theta)$ với $f = \frac{\cos^2\theta}{K} + G \sin^2\theta$. Từ $K'' \le K'$ và $G'' \ge G'$ ta có $f' \le f''$. Theo @lem:strm-angle-comparison, $\theta' \le \theta''$ trên $[x, X]$. Không điểm thứ $j$ của $V'$ sau $x$ là điểm tại đó $\theta'$ đạt $j\pi$, và tại điểm đó $\theta'' \ge j\pi$, nên $V''$ có không điểm thứ $j$ của nó tại đó hoặc trước đó. Vì $\theta''(X) \ge \theta'(X)$, góc của $V''$ đi qua ít nhất là nhiều mức $j\pi$ bằng góc của $V'$.
4. Sturm lấy $G(x, m)$ không giảm và $K(x, m)$ không tăng theo $m$, từ $G', K'$ tại $m'$ tới $G'', K''$ tại $m''$, và một tỉ số ban đầu không tăng. Ông phát biểu rằng phần số lần đổi dấu của $V''$ trong $[x, X]$ vượt quá số lần đổi dấu của $V'$ đúng bằng số lần đổi dấu của $V(X, m)$ khi $m$ tăng từ $m'$ tới $m''$. Theo ngôn ngữ góc, bổ đề cho thấy $\theta(X, m)$ không giảm theo $m$. Mỗi lần nó đi qua một bội của $\pi$, $V(X, m)$ đổi dấu, và nghiệm có thêm một không điểm bên trong khoảng. Với $G = \lambda w - q$, $K = p$ và tham số $\lambda$, sự tăng thực sự của $\theta(b, \lambda)$ là @prop:strm-pruefer-monotone, và việc đếm các mức $k\pi$ mà nó đi qua cho @thm:strm-oscillation.
:::

::: solution exr:strm-liouville-paper
1. Phương trình của ông là $g \frac{\partial u}{\partial t} = \frac{\partial}{\partial x}\big( k \frac{\partial u}{\partial x} \big) - l u$, với $\frac{\partial u}{\partial x} - h u = 0$ tại $x$ và $\frac{\partial u}{\partial x} + H u = 0$ tại $X$. Các hàm $V$ là nghiệm của phương trình (A) của ông, $\frac{d}{dx}\big( k \frac{dV}{dx} \big) + (g r - l) V = 0$, với cùng các điều kiện (B). Vậy $p = k$, $q = l$, $w = g$ và $\lambda = r$.
2. Tại $x$, điều kiện là $k V' = h k \, V$, nên $\cot\alpha = h k$, với $\alpha \in (0, \frac{\pi}{2}]$ khi $0 \le h < \infty$ và $\alpha = 0$ khi $h = \infty$. Tại $X$, $k V' = -H k \, V$, nên $\cot\beta = -H k$, với $\beta \in [\frac{\pi}{2}, \pi)$, và $\beta = \pi$ khi $H = \infty$. Đây là các góc của @exr:strm-lower-bound, và đồng nhất thức trong đó cho $r \int g V^2 \ge \int l V^2$. Nếu $l \ge 0$ không đồng nhất bằng $0$ thì vế phải dương, vì $V$ chỉ có các không điểm cô lập.
3. Các nghiệm khác nhau có nghĩa là hàm trong (C) đổi dấu tại mỗi nghiệm. Trong chương này, đó là sự tăng thực sự của $\theta(b, \lambda)$ trong @prop:strm-pruefer-monotone, nhờ đó mỗi mức bị vượt qua một lần, cùng với @prop:strm-simple, nhờ đó mỗi trị riêng có một hàm riêng.
4. $u(x, t) = \sum_n A_n e^{-r_n t} V_n(x)$ với $A_n = \int_x^X g f V_n \, dx / \int_x^X g V_n^2 \, dx$, các hệ số đối với tích trong có trọng với trọng $g$.
:::
