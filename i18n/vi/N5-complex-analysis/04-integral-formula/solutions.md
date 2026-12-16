---
title: Lời giải
source: content/N5-complex-analysis/04-integral-formula/solutions.md
source_hash: "2758ec5f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cif-formula
1. Điểm $\pi$ nằm bên trong đường tròn $|\zeta| = 3$, nên tích phân thứ nhất bằng $2\pi i \cos \pi = -2\pi i$. Điểm $4$ nằm bên ngoài, nên tích phân thứ hai bằng $0$.
2. Hàm $z^2$ có cùng các giá trị trên đường tròn đơn vị. Theo @eq:cif-formula, các giá trị bên trong đường tròn chỉ phụ thuộc vào các giá trị trên nó, nên $f(z) = z^2$ với $|z| < 1$. Vậy $f(0) = 0$ và $f(1/2) = 1/4$.
3. Với $z = e^{it}$, $\cos z = \cos(\cos t) \cosh(\sin t) - i \sin(\cos t) \sinh(\sin t)$. Theo @prop:cif-mean-value, trung bình của $\cos z$ trên đường tròn đơn vị là $\cos 0 = 1$. Lấy phần thực.
:::

::: answer chk:cif-taylor
1. Các cực điểm là $1$ và $2$. Quanh $0$ bán kính là $1$. Quanh $3i$ bán kính là $|3i - 1| = \sqrt{10}$. Quanh $1.5$ bán kính là $0.5$.
2. Theo @eq:cif-derivatives với $n = 4$, tích phân bằng $2\pi i \cos^{(4)}(0)/4! = \pi i/12$.
3. Một hàm chỉnh hình trên $D(0, r)$ có đạo hàm mọi cấp theo @cor:cif-smooth, và trên $(-r, r)$ các đạo hàm phức của nó là các đạo hàm thực dọc theo trục. Hàm $|x|^3$ có đạo hàm cấp ba bằng $6$ với $x > 0$ và bằng $-6$ với $x < 0$, nên nó không có đạo hàm cấp ba tại $0$.
:::

::: answer chk:cif-liouville
1. Với $M = 5$ và $r = 2$, @eq:cif-estimates cho $|f'(0)| \le 5/2$, $|f''(0)| \le 2 \cdot 5/4 = 5/2$ và $|f^{(10)}(0)| \le 10! \cdot 5/2^{10} = 17718.75$.
2. Theo @prop:cif-polynomial-growth, $f$ là một đa thức bậc không quá $2$. Các ước lượng cũng cho $|a_2| \le 1$ và $|a_0| \le 3$. Ví dụ: $f(z) = z^2$ và $f(z) = 1 + z^2$.
3. Hàm $1/f$ là hàm nguyên, vì $f$ không có không điểm, và $|1/f| \le 1$. Theo @thm:cif-liouville nó là hằng, nên $f$ là hằng.
:::

::: answer chk:cif-morera
1. Trên một tập compact $K \subseteq \mathbb{D}$, $|z| \le \rho < 1$ với một $\rho$ nào đó, nên $|z^n| \le \rho^n \to 0$ đều trên $K$. Giới hạn trên $\mathbb{D}$ là $0$. Trên $\bar{\mathbb{D}}$, dãy thậm chí không hội tụ tại $z = -1$.
2. Trên $\bar{\mathbb{D}}$ các số hạng không quá $1/n^2$, nên chuỗi hội tụ đều ở đó theo @prop:cps-m-test. Theo @thm:cif-weierstrass tổng chỉnh hình trên $\mathbb{D}$, và theo @cor:cif-series đạo hàm của nó là $\sum_{n \ge 1} z^{n - 1}/n$.
3. Định lý nói về các hàm chỉnh hình trên một tập mở của $\mathbb{C}$. Chuỗi $\sum 2^{-n} \cos(4^n z)$ phân kỳ tại mỗi $z$ với $\operatorname{Im} z \ne 0$, vì $|\cos(4^n z)|$ tăng như $e^{4^n |\operatorname{Im} z|}/2$. Hội tụ đều trên $\mathbb{R}$ không nói gì về đạo hàm, và hàm $f$ này không có đạo hàm tại bất kỳ điểm nào.
:::

::: answer chk:cif-zeros
1. Các cấp là $3$, $3$ và $4$, từ $z^2 (e^z - 1) = z^3 + \dots$, $\sin z - z = -z^3/6 + \dots$ và $\cos(z^2) - 1 = -z^4/2 + \dots$.
2. Không. Tại các điểm $1/n$ với $n$ chẵn, $f(1/n) = 1/n$, nên $f(z) = z$ theo @thm:cif-identity. Nhưng khi đó $f(1/3) = 1/3 \ne -1/3$.
3. Các hàm $f$ và $z^3$ trùng nhau trên $[0, 1]$, một tập có điểm giới hạn trong miền $\mathbb{C}$. Vậy $f(z) = z^3$, và $f(i) = -i$.
:::

::: answer chk:cif-maximum
1. $|e^{x + iy}| = e^x$, nên giá trị lớn nhất là $e$, đạt tại mỗi điểm $1 + iy$ của cạnh phải.
2. Theo @cor:cif-maximum-boundary, $|f| \le 1$ trên $\bar{\mathbb{D}}$. Vậy $|f|$ có cực đại tại điểm trong $0$, và $f$ là hằng theo @thm:cif-maximum-modulus, với giá trị $f(0) = 1$.
3. Lấy $f(z) = z$. Môđun của nó có cực tiểu $0$ tại $0$. Hệ quả đòi hỏi $f$ không có không điểm, mà $f(0) = 0$.
:::

::: answer chk:cif-general
1. Không. Điểm $1$ nằm ngoài $U$, và $n(\Gamma', 1) = 1 - 0 = 1$. Với $f(z) = 1/(z - 1)$, chỉnh hình trên $U$, $\oint_{\Gamma'} f = 2\pi i - 0 \ne 0$.
2. Lấy $U = \mathbb{C} \setminus \{0\}$ và $\Gamma = C(0, 5) - C(0, 1)$. Điểm duy nhất ngoài $U$ là $0$, và $n(\Gamma, 0) = 1 - 1 = 0$. Vậy $\oint_\Gamma f = 0$, đó chính là khẳng định.
3. Ở Bước 2, để có $U \cup V = \mathbb{C}$. Không có nó, $\varphi$ không được định nghĩa trên toàn mặt phẳng, và định lý Liouville không áp dụng được.
:::

::: answer chk:cif-computing
1. Các điểm là $1$ và $-1$, và $f = 1$ tại cả hai. Vậy $\tilde a_0 = (1 + 1)/2 = 1$ và $\tilde a_1 = (1 - 1)/2 = 0$. Giá trị đúng của $a_0$ là $0$: hệ số $a_2 = 1$ chồng phổ với $a_0$, như @eq:cif-aliasing nói với $j = 1$.
2. Ở đây $a_m = 2^{-m-1}$, nên theo @eq:cif-aliasing sai số trong $a_0$ là $\sum_{j \ge 1} 2^{-jN - 1} = 1/(2(2^N - 1))$. Nó nhỏ hơn $10^{-10}$ khi $2^N > 5 \cdot 10^9 + 1$, tức là từ $N = 33$ trở đi.
3. Theo @eq:cif-rounding, sai số làm tròn tương đối so với $a_{20} = 1/20!$ vào khoảng $\varepsilon \, e^{0.1} \, 20!/0.1^{20} \approx 3 \cdot 10^{22}$. Kết quả hoàn toàn là nhiễu.
:::

## Bài tập

::: solution exr:cif-integrals
1. Hàm $\zeta e^\zeta$ là hàm nguyên, và $1$ nằm bên trong đường tròn. Theo @eq:cif-formula tích phân bằng $2\pi i \cdot 1 \cdot e = 2\pi i e$.
2. Theo @eq:cif-derivatives với $f = \sin$, $z = 0$ và $n = 3$, tích phân bằng $2\pi i \sin'''(0)/3! = -2\pi i/6 = -\pi i/3$.
3. Viết $\frac{1}{(\zeta - 1)(\zeta - 2)} = \frac{1}{\zeta - 2} - \frac{1}{\zeta - 1}$. Trên $|\zeta| = 3$ cả hai điểm đều ở bên trong, và tích phân bằng $2\pi i - 2\pi i = 0$. Trên $|\zeta| = 3/2$ hàm $1/(\zeta - 2)$ chỉnh hình trên một đĩa chứa đường tròn, nên tích phân của nó bằng $0$, và tích phân bằng $-2\pi i$.
:::

::: solution exr:cif-radii
Trong mỗi trường hợp, @thm:cif-analytic cho một bán kính ít nhất bằng khoảng cách tới điểm gần nhất mà tại đó hàm không chỉnh hình. Bán kính không lớn hơn, vì tổng của một chuỗi lũy thừa liên tục trên đĩa hội tụ mở của nó, còn hàm dần tới $\infty$ tại điểm đó.

1. $\cos(x + iy) = \cos x \cosh y - i \sin x \sinh y$. Một không điểm cần $\cos x = 0$, vì $\cosh y > 0$. Khi đó $\sin x = \pm 1$, nên $\sinh y = 0$ và $y = 0$. Vậy các không điểm của $\cos$ là các điểm thực $\pi/2 + k\pi$, và bán kính là $\pi/2$.
2. Các không điểm của $1 + z + z^2$ là $-\frac12 \pm \frac{\sqrt 3}{2} i$, và cả hai có khoảng cách $\sqrt{9/4 + 3/4} = \sqrt 3$ tới $1$. Bán kính là $\sqrt 3$.
3. Các cực điểm là $\pm 2i$, với khoảng cách $|1 - i| = \sqrt 2$ và $|1 + 3i| = \sqrt{10}$ tới $1 + i$. Bán kính là $\sqrt 2$.
:::

::: solution exr:cif-estimates-examples
1. Theo @eq:cif-estimates với $n = 3$, $r = 2$ và $M_r \le 10$: $|f'''(0)| \le 3! \cdot 10/8 = 7.5$.
2. Với mỗi $r > 0$, $M_r \le e^r$, nên $|f^{(n)}(0)| \le n! \, e^r/r^n$. Hàm $r - n \ln r$ đạt cực tiểu tại $r = n$, và lựa chọn này cho $n! \, e^n/n^n$.
:::

::: solution exr:cif-growth
Theo @eq:cif-estimates, $|a_n| \le (1 + r^{3/2})/r^n$ với mỗi $r > 0$. Với $n \ge 2$ vế phải dần tới $0$ khi $r \to \infty$, nên $a_n = 0$. Theo @thm:cif-analytic chuỗi Taylor tại $0$ hội tụ về $f$ trên $\mathbb{C}$, nên $f(z) = a_0 + a_1 z$. Cuối cùng, $|a_0| = |f(0)| \le 1$.
:::

::: solution exr:cif-uniqueness
1. Hàm $z^2$ có tính chất này. Nó là hàm duy nhất: hai hàm như vậy trùng nhau trên tập $\{1/n\}$, tập này có điểm giới hạn $0$ trong $\mathbb{D}$, nên chúng trùng nhau trên $\mathbb{D}$ theo @thm:cif-identity.
2. Không có hàm nào. Tại các điểm $1/(2n)$ hàm sẽ bằng $2z$, nên $f(z) = 2z$ theo @thm:cif-identity. Khi đó $f(1/(2n - 1)) = 2/(2n - 1)$, và số này không bằng $1/n$.
3. Hàm $f = 0$ có tính chất này, và nó là hàm duy nhất. Giả sử $f \ne 0$. Do tính liên tục, $f(0) = \lim f(1/n) = 0$. Đĩa liên thông, nên theo @thm:cif-identity không điểm tại $0$ có cấp hữu hạn $k \ge 1$, và $f(z) = z^k g(z)$ với $g$ chỉnh hình và $g(0) \ne 0$ (@prop:cif-factor). Khi đó $n^k |f(1/n)| = |g(1/n)| \to |g(0)| > 0$. Nhưng $n^k |f(1/n)| \le n^k e^{-n} \to 0$, mâu thuẫn.
:::

::: solution exr:cif-max-disc
Với $f(z) = z^2 - 1$, giá trị lớn nhất nằm trên đường tròn theo @cor:cif-maximum-boundary. Ở đó $|e^{2it} - 1| = |e^{it} - e^{-it}| = 2 |\sin t|$, với giá trị lớn nhất $2$ tại $t = \pm \pi/2$. Vậy giá trị lớn nhất là $2$, chỉ đạt tại $\pm i$, vì $f$ không là hằng. Giá trị nhỏ nhất là $0$, tại các không điểm $\pm 1$.

Với $f(z) = e^{z^2}$, $|f(x + iy)| = e^{x^2 - y^2}$. Trên đường tròn đại lượng này là $e^{\cos 2t}$. Giá trị lớn nhất là $e$, tại $\pm 1$. Hàm không có không điểm, nên theo @cor:cif-minimum-modulus giá trị nhỏ nhất cũng nằm trên đường tròn. Nó là $e^{-1}$, tại $\pm i$.
:::

::: solution exr:cif-series
Từ $\sin(x + iy) = \sin x \cosh y + i \cos x \sinh y$ ta có $|\sin(x + iy)|^2 = \sin^2 x + \sinh^2 y \le \cosh^2 y$, và $\cosh y \le e^{|y|}$. Cho $0 < c < \ln 2$ và $|\operatorname{Im} z| \le c$. Khi đó $|2^{-n} \sin(nz)| \le (e^c/2)^n$, và $e^c/2 < 1$. Theo @prop:cps-m-test chuỗi hội tụ đều trên dải đóng $|\operatorname{Im} z| \le c$. Mỗi tập compact $K \subseteq S$ nằm trong một dải như vậy, vì $|\operatorname{Im} z|$ có giá trị lớn nhất trên $K$, và giá trị đó nhỏ hơn $\ln 2$. Vậy chuỗi hội tụ đều địa phương trên $S$, và $F$ chỉnh hình theo @thm:cif-weierstrass. Theo @cor:cif-series, $F'(z) = \sum_{n \ge 1} n 2^{-n} \cos(nz)$.
:::

::: solution exr:cif-zeta-series
Mỗi số hạng $n^{-z} = e^{-z \ln n}$ là hàm nguyên, với $|n^{-z}| = n^{-\operatorname{Re} z}$. Cho $c > 1$. Trên nửa mặt phẳng $\operatorname{Re} z \ge c$ các số hạng không quá $n^{-c}$, và $\sum n^{-c}$ hội tụ, nên chuỗi hội tụ đều ở đó theo @prop:cps-m-test. Mỗi tập compact trong $\operatorname{Re} z > 1$ nằm trong một nửa mặt phẳng như vậy, vì $\operatorname{Re} z$ có giá trị nhỏ nhất trên tập đó. Theo @thm:cif-weierstrass, $\zeta$ chỉnh hình, và theo @cor:cif-series đạo hàm của nó là tổng các đạo hàm $-(\ln n) \, n^{-z}$.
:::

::: solution exr:cif-real-part-bounded
1. Hàm $g = e^f$ là hàm nguyên, và $|g| = e^{\operatorname{Re} f} \le 1$. Theo @thm:cif-liouville, $g$ là hằng. Vậy $0 = g' = f' e^f$, và vì $e^f$ không có không điểm nên $f' = 0$. Theo @thm:hol-zero-derivative, $f$ là hằng.
2. Hàm $g = 1/(f - w)$ là hàm nguyên, vì $f$ không bao giờ nhận giá trị $w$, và $|g| \le 1/\delta$, vì $|f - w| \ge \delta$. Vậy $g$ là hằng, và $f = w + 1/g$ cũng vậy.
:::

::: solution exr:cif-periodic
Hàm $f$ liên tục trên hình vuông compact $Q = [0, 1] \times [0, 1]$, nên $|f| \le M$ trên $Q$ với một $M$ nào đó. Hai phương trình cũng cho $f(z - 1) = f(z)$ và $f(z - i) = f(z)$. Với $z = x + iy$, điểm $z - \lfloor x \rfloor - i \lfloor y \rfloor$ nằm trong $Q$, và $f$ tại đó có cùng giá trị như tại $z$. Vậy $|f| \le M$ trên $\mathbb{C}$, và $f$ là hằng theo @thm:cif-liouville.
:::

::: solution exr:cif-coefficients-compute
Chương trình Go cho các sai số tương đối sau. Chúng như nhau đối với $a_{10}$ và $a_{20}$ tới hai chữ số, trừ hàng đầu tiên.

| $r$ | $N = 32$ | $N = 64$ | $N = 128$ |
|---|---|---|---|
| $0.3$ | $9.0 \cdot 10^{-11}$ | $1.2 \cdot 10^{-13}$ và $1.2 \cdot 10^{-10}$ | $8.6 \cdot 10^{-14}$ và $8.9 \cdot 10^{-11}$ |
| $0.5$ | $1.1 \cdot 10^{-3}$ | $1.3 \cdot 10^{-6}$ | $1.7 \cdot 10^{-12}$ |
| $0.6$ | $0.63$ | $0.18$ | $0.023$ |

Với $r = 0.3$ và $N \ge 64$, hai số là của $a_{10}$ và $a_{20}$.

Theo @eq:cif-aliasing, $\tilde a_n - a_n = \sum_{j \ge 1} a_{n + jN} r^{jN}$. Công thức Binet cho $F_m \approx \varphi^m/\sqrt 5$, nên $a_{n + jN}/a_n \approx \varphi^{jN}$, và sai số tương đối vào khoảng
$$ \sum_{j \ge 1} (r\varphi)^{jN} = \frac{q^N}{1 - q^N}, \qquad q = r \varphi , $$
không phụ thuộc vào $n$. Với $r = 0.5$, $q \approx 0.809$ và $q^{64} \approx 1.3 \cdot 10^{-6}$. Với $r = 0.6$, $q \approx 0.971$, và sai số giảm chậm. Với $r = 0.3$ và $N \ge 64$, sai số chồng phổ dưới $10^{-20}$, và chỉ còn lại sai số làm tròn @eq:cif-rounding: vào khoảng $\varepsilon \cdot 1.6 \cdot 0.3^{-n}/a_n$, lớn hơn đối với $a_{20}$ so với $a_{10}$.
:::

::: solution exr:cif-lean
Bổ đề `Differentiable.apply_eq_apply_of_bounded` là định lý Liouville trong Mathlib: một hàm khả vi trên $\mathbb{C}$ có tập giá trị bị chặn nhận cùng một giá trị tại hai điểm bất kỳ. Chặn trên tập giá trị đến từ `isBounded_iff_forall_norm_le`. Định lý cơ bản của đại số là `Complex.exists_root`. Mã đã được kiểm tra bằng Lean và Mathlib.

```lean
import Mathlib

example (f : ℂ → ℂ) (hf : Differentiable ℂ f) (M : ℝ)
    (hM : ∀ z, ‖f z‖ ≤ M) : ∃ c, ∀ z, f z = c :=
  ⟨f 0, fun z => hf.apply_eq_apply_of_bounded
    (isBounded_iff_forall_norm_le.2 ⟨M, by rintro _ ⟨x, rfl⟩; exact hM x⟩) z 0⟩

example (p : Polynomial ℂ) (hp : 0 < p.degree) : ∃ z, p.IsRoot z :=
  Complex.exists_root hp
```
:::

::: solution exr:cif-mean-square
1. Trên đường tròn, $f(r e^{it}) = \sum_n a_n r^n e^{int}$, và $\sum_n |a_n| r^n$ hội tụ, vì $r$ nhỏ hơn bán kính hội tụ. Vậy chuỗi kép
$$ |f(r e^{it})|^2 = \sum_{m, n} a_m \bar a_n r^{m + n} e^{i(m - n)t} $$
hội tụ đều theo $t$, và có thể lấy tích phân từng số hạng. Tích phân của $e^{i(m - n)t}$ trên $[0, 2\pi]$ bằng $2\pi$ khi $m = n$ và bằng $0$ trong các trường hợp còn lại.
2. Mỗi số hạng của tổng không vượt quá tổng, và trung bình của $|f|^2$ không vượt quá $\max_{C(0, r)} |f|^2$.
3. Đặt $M = |f(0)| = |a_0|$. Với mỗi $r < R$, phần 1 cho $\sum_n |a_n|^2 r^{2n} \le M^2 = |a_0|^2$. Vậy $a_n = 0$ với $n \ge 1$, và $f = a_0$ trên $D(0, R)$.
:::

::: solution exr:cif-poisson
Cho $f$ chỉnh hình trên $D(0, R)$ với $R > 1$. Đặt $\zeta = e^{it}$, khi đó $d\zeta = i \zeta \, dt$ và $\bar \zeta = 1/\zeta$. Công thức Cauchy có dạng
$$ f(z) = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\zeta}{\zeta - z} \, dt . $$
Hàm $\zeta \mapsto f(\zeta) \bar z/(1 - \bar z \zeta)$ chỉnh hình trên đĩa $|\zeta| < \min(R, 1/|z|)$, đĩa này chứa đĩa đơn vị đóng (khi $z = 0$ hàm bằng $0$). Theo @thm:cint-cauchy-disc tích phân của nó dọc theo đường tròn bằng $0$:
$$ 0 = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\bar z \zeta}{1 - \bar z \zeta} \, dt = \frac{1}{2\pi} \int_0^{2\pi} f(\zeta) \, \frac{\bar z}{\bar \zeta - \bar z} \, dt . $$
Cộng hai phương trình. Với $|\zeta| = 1$,
$$ \frac{\zeta}{\zeta - z} + \frac{\bar z}{\bar \zeta - \bar z} = \frac{\zeta (\bar \zeta - \bar z) + \bar z (\zeta - z)}{|\zeta - z|^2} = \frac{1 - |z|^2}{|\zeta - z|^2} . $$
:::

::: solution exr:cif-real-on-real
Theo @thm:cif-analytic, $f(z) = \sum_n a_n z^n$ với mọi $z$, với $a_n = f^{(n)}(0)/n!$. Trên trục thực, đạo hàm phức là giới hạn của các thương sai phân thực, nên các đạo hàm của $f$ là thực trên trục, và mỗi $a_n$ là số thực. Điều tương tự đúng với các hệ số tại một điểm thực $c$ bất kỳ. Vậy $f(\bar z) = \sum_n a_n \bar z^n = \overline{\sum_n a_n z^n} = \overline{f(z)}$.

Một chứng minh thứ hai dùng @thm:cif-identity: hàm $g(z) = \overline{f(\bar z)}$ là hàm nguyên, vì thương sai phân của nó tại $z$ là liên hợp của thương sai phân của $f$ tại $\bar z$. Nó trùng với $f$ trên $\mathbb{R}$, nên $g = f$.
:::

::: solution exr:cif-polynomial-bound
Cho $p(z) = c_0 + c_1 z + \dots + c_n z^n$. Khi đó $q(z) = z^n p(1/z) = c_0 z^n + \dots + c_n$ là một đa thức. Với $|z| = 1$, $|q(z)| = |p(1/z)| \le M$, vì $|1/z| = 1$. Theo @cor:cif-maximum-boundary, $|q(w)| \le M$ với $|w| \le 1$. Với $|z| \ge 1$ đặt $w = 1/z$. Khi đó $|p(z)| = |q(w)|/|w|^n \le M |z|^n$.
:::

::: solution exr:cif-general-derivatives
Đặt $F(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta$ với $z \notin \Gamma^*$. Cố định $z_0 \in U \setminus \Gamma^*$, và lấy $d > 0$ đủ nhỏ để $D(z_0, d) \subseteq U$ và $d \le \operatorname{dist}(z_0, \Gamma^*)$. Với $|z - z_0| \le d/2$ và $\zeta \in \Gamma^*$,
$$ \frac{1}{\zeta - z} = \sum_{k = 0}^{\infty} \frac{(z - z_0)^k}{(\zeta - z_0)^{k + 1}} , $$
và các số hạng không quá $2^{-k}/d$, nên chuỗi hội tụ đều trên $\Gamma^*$. Theo @prop:cint-uniform-limit có thể lấy tích phân từng số hạng:
$$ F(z) = \sum_{k = 0}^{\infty} c_k (z - z_0)^k, \qquad c_k = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{(\zeta - z_0)^{k + 1}} \, d\zeta . $$
Vậy $F^{(k)}(z_0) = k! \, c_k$ theo @prop:cps-coefficients. Mặt khác, @thm:cif-general-formula cho $F(z) = n(\Gamma, z) f(z)$ trên $D(z_0, d)$, và chỉ số là hằng trên đĩa này. Vậy $F^{(k)}(z_0) = n(\Gamma, z_0) f^{(k)}(z_0)$.
:::

::: solution exr:cif-dixon-lemma
1. Cho $K \subseteq U$ là tập compact. Tập $\Gamma^* \times K$ compact và nằm trong $U \times U$, và $g$ liên tục ở đó theo @lem:cif-difference-quotient. Theo @thm:mcont-heine-cantor nó liên tục đều. Đặt $h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta$. Với $z, z_0$ trong một đĩa đóng $K \subseteq U$, @thm:cint-estimate cho
$$ |h(z) - h(z_0)| \le \frac{L(\Gamma)}{2\pi} \max_{\zeta \in \Gamma^*} |g(\zeta, z) - g(\zeta, z_0)| , $$
đại lượng này dần tới $0$ khi $z \to z_0$. Vậy $h$ liên tục.
2. Cho $T \subseteq U$ là một tam giác đóng. Tham số hóa các cạnh của $\partial T$ và các khúc trơn của $\Gamma$ trên các khoảng compact. Hàm dưới dấu tích phân kép liên tục trên mỗi tích của hai khoảng như vậy. Theo @thm:fubini-box,
$$ \oint_{\partial T} h(z) \, dz = \frac{1}{2\pi i} \oint_\Gamma \Big( \oint_{\partial T} g(\zeta, z) \, dz \Big) d\zeta . $$
Với mỗi $\zeta$, hàm $z \mapsto g(\zeta, z)$ liên tục trên $U$ và chỉnh hình ngoài $\zeta$, nên tích phân bên trong bằng $0$ theo @thm:cint-goursat. Theo @thm:cif-morera, $h$ chỉnh hình.
3. Với chiều ngược lại, cho $a \notin U$. Hàm $1/(z - a)$ chỉnh hình trên $U$, và tích phân của nó dọc theo $\Gamma$ bằng $2\pi i \, n(\Gamma, a)$. Vậy nếu $\oint_\Gamma f = 0$ với mọi $f$ chỉnh hình trên $U$, thì $n(\Gamma, a) = 0$.
:::
