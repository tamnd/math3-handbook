---
title: Lời giải
source: content/N5-complex-analysis/02-complex-power-series/solutions.md
source_hash: "088d53ed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cps-series
1. Có, vì $|(1 + i)/2| = 1/\sqrt2 < 1$. Tổng là $1/(1 - (1 + i)/2) = 1 + i$.
2. Với $|z| \le 1$ các số hạng thỏa $|z^n/(n^3 + |z|)| \le 1/n^3$, và $\sum 1/n^3$ hội tụ. Tiêu chuẩn M áp dụng được.
3. Trên $|z| \le r$ các số hạng không quá $M_n = (2r)^n$, và $\sum M_n$ hội tụ khi và chỉ khi $r < 1/2$. Vậy tiêu chuẩn M dùng được trên các đĩa với $r < 1/2$.
:::

::: answer chk:cps-disc
1. Ở đây $|a_n|^{1/n} = 5/(n^2 + 1)^{1/n} \to 5$, nên bán kính là $1/5$.
2. Với $w = z^2$ chuỗi hội tụ khi $|w| < 2$ và phân kỳ khi $|w| > 2$, nên bán kính là $\sqrt2$.
3. Có, theo @ex:cps-boundary, vì $-i \ne 1$.
:::

::: answer chk:cps-holomorphic
1. Lấy đạo hàm $\sum z^n = 1/(1 - z)$ theo @thm:cps-holomorphic: tổng là $1/(1 - z)^2$.
2. Lấy đạo hàm từng số hạng hai lần cho $f''(z) = \sum_{n \ge 1} z^{2n-2}/(2n - 2)! = \sum_{m \ge 0} z^{2m}/(2m)! = f(z)$.
3. Theo @prop:cps-coefficients, $a_5 = f^{(5)}(0)/5!$, nên $f^{(5)}(0) = 5! \cdot 2^{-5} = 120/32$.
:::

::: answer chk:cps-exponential
1. $e^2 (\cos \frac{\pi}{3} + i \sin \frac{\pi}{3}) = 3.695 + 6.399 i$.
2. Ta cần $e^x = 2$ và $e^{iy} = -1$, nên $z = \ln 2 + i(2k + 1)\pi$ với các số nguyên $k$.
3. $|e^{iz}| = e^{\operatorname{Re}(iz)} = e^{-\operatorname{Im} z} \le 1$ khi $\operatorname{Im} z \ge 0$.
:::

::: answer chk:cps-trigonometric
1. $\cos i = (e^{-1} + e)/2 = \cosh 1 = 1.543$. Theo @eq:cps-addition, $\sin(\pi/2 + i) = \cos i = 1.543$.
2. Các hệ số là số thực, và phép liên hợp liên tục.
3. Với $w = e^{iz}$, $w + 1/w = 6$, nên $w = 3 \pm 2\sqrt2$ và $z = 2\pi k \pm 1.763 i$.
:::

::: answer chk:cps-logarithm
1. $\operatorname{Log}(-3i) = \ln 3 - i\pi/2 = 1.099 - 1.571 i$ và $\operatorname{Log}(\sqrt3 + i) = \ln 2 + i\pi/6 = 0.693 + 0.524 i$.
2. Theo @eq:cps-all-logs, $w = \frac12 \ln 2 + i(\pi/4 + 2\pi k)$ với các số nguyên $k$.
3. Nhánh $\ln|z| + i \arg_{\pi/2} z$, với acgumen trong $(\pi/2, 5\pi/2)$, có giá trị $i\pi$ tại $-1$.
:::

::: answer chk:cps-powers
1. $2^i = e^{i \ln 2} = 0.769 + 0.639 i$. Các giá trị của $1^{1/4}$ là $1$, $i$, $-1$ và $-i$.
2. $|z^a| = e^{\operatorname{Re}(a \operatorname{Log} z)}$ và $\operatorname{Re}(a \operatorname{Log} z) = \operatorname{Re} a \ln|z| - \operatorname{Im} a \operatorname{Arg} z$.
3. $\binom{i}{0} = 1$, $\binom{i}{1} = i$ và $\binom{i}{2} = i(i - 1)/2 = -(1 + i)/2$. Vậy $(1 + z)^i = 1 + iz - \frac{1 + i}{2} z^2 + \cdots$.
:::

::: answer chk:cps-analytic
1. $\frac{1}{1 - z} = \sum_{k \ge 0} \frac{(z - i)^k}{(1 - i)^{k+1}}$, với bán kính $|1 - i| = \sqrt2$.
2. $b_k = \sum_{n \ge k} \binom{n}{k} \frac{b^{n-k}}{n!} = \frac{1}{k!} \sum_{n \ge k} \frac{b^{n-k}}{(n - k)!} = \frac{e^b}{k!}$, nên $e^z = e^b \sum_k (z - b)^k/k!$ với mọi $z$.
3. Có, theo @prop:cps-analytic-operations, vì $1 + z^2$ là một đa thức chỉ có các không điểm $\pm i$.
:::

## Bài tập

::: solution exr:cps-radii
1. $|a_n|^{1/n} = \sqrt2 / n^{1/n} \to \sqrt2$, nên bán kính là $1/\sqrt2$.
2. $|a_n/a_{n+1}| = (n + 1)^{n+1} n! / ((n + 1)! \, n^n) = (1 + 1/n)^n \to e$, nên bán kính là $e$ (@prop:ps-ratio-radius).
3. Hệ số của $z^{3n}$ là $2^n$, và các hệ số khác bằng $0$. Vậy $\limsup |a_m|^{1/m} = \lim 2^{n/(3n)} = 2^{1/3}$, và bán kính là $2^{-1/3}$.
4. $2^n - 1 \le |2^n + i^n| \le 2^n + 1$, nên $|a_n|^{1/n} \to 1/2$, và bán kính là $2$.
:::

::: solution exr:cps-values
1. $e^{-1 + 3\pi i/4} = e^{-1}(-1 + i)/\sqrt2 = -0.260 + 0.260 i$. Theo @thm:cps-exp-add, $e^{i\pi/2} e^{-i\pi/6} = e^{i\pi/3} = \frac12 + \frac{\sqrt3}{2} i = 0.500 + 0.866 i$.
2. $\sin i = (e^{-1} - e)/(2i) = i \sinh 1 = 1.175 i$. $\cos(\pi + i) = -\cos i = -\cosh 1 = -1.543$. $\sin(\frac{\pi}{2} + i \ln 2) = \cos(i \ln 2) = \cosh(\ln 2) = (2 + \frac12)/2 = 1.250$.
3. $\operatorname{Log}(1 - i) = \frac12 \ln 2 - i\pi/4 = 0.347 - 0.785 i$. $\operatorname{Log}(-3 - 4i) = \ln 5 + i(\arctan \frac43 - \pi) = 1.609 - 2.214 i$.
:::

::: solution exr:cps-all-values
1. Các giá trị của $i^i$ là $e^{i \cdot i(\pi/2 + 2\pi k)} = e^{-\pi/2 - 2\pi k}$, tất cả đều là số thực dương.
2. Các giá trị là $e^{\frac13 (i\pi + 2\pi i k)}$ với $k = 0, 1, 2$: giá trị chính $e^{i\pi/3} = \frac12 + \frac{\sqrt3}{2} i$, rồi $e^{i\pi} = -1$ và $e^{5i\pi/3} = \frac12 - \frac{\sqrt3}{2} i$.
3. Các lôgarit của $1 + i$ là $\frac12 \ln 2 + i(\pi/4 + 2\pi k)$. Nhân với $1 + i$ cho phần thực $\frac12 \ln 2 - \pi/4 - 2\pi k$ và phần ảo $\frac12 \ln 2 + \pi/4 + 2\pi k$. Vậy các giá trị là $\sqrt2 \, e^{-\pi/4 - 2\pi k} e^{i(\frac12 \ln 2 + \pi/4)}$, tất cả nằm trên một tia. Giá trị chính ($k = 0$) là $0.274 + 0.584 i$.
:::

::: solution exr:cps-modulus-exp
1. Với $z = x + iy$, @prop:cps-euler-formula cho $e^z = e^x(\cos y + i \sin y)$. Vậy $|e^z| = e^x$, và $\overline{e^z} = e^x (\cos y - i \sin y) = e^{x - iy} = e^{\bar z}$.
2. $|e^z| = e^{\operatorname{Re} z} \le e^{|z|}$, vì $\operatorname{Re} z \le |z|$ và hàm mũ thực tăng. Dấu bằng xảy ra khi và chỉ khi $\operatorname{Re} z = |z|$, tức là khi $z$ là số thực và $z \ge 0$.
3. $|e^{iz}| = e^{-\operatorname{Im} z} > 1$ khi và chỉ khi $\operatorname{Im} z < 0$. Tiếp theo $|e^{z^2}| = e^{x^2 - y^2}$, bằng $1$ khi và chỉ khi $|x| = |y|$, trên hai đường chéo.
:::

::: solution exr:cps-cos-zeros
1. Theo @eq:cps-addition, $\cos z = \sin(\frac{\pi}{2} - z)$. Theo @prop:cps-trig-zeros các không điểm của $\sin$ là các số $k\pi$, nên $\cos z = 0$ khi và chỉ khi $\frac{\pi}{2} - z = k\pi$, tức là $z = \frac{\pi}{2} + k\pi$ sau phép đổi $k \to -k$.
2. Theo @eq:cps-addition, $\cos(x + iy) = \cos x \cosh y - i \sin x \sinh y$. Vậy $|\cos(x + iy)|^2 = \cos^2 x \cosh^2 y + \sin^2 x \sinh^2 y = \cos^2 x (1 + \sinh^2 y) + \sin^2 x \sinh^2 y = \cos^2 x + \sinh^2 y$.
3. Với $w = e^{iz}$, phương trình trở thành $w + 1/w = -4$, nên $w = -2 \pm \sqrt3$. Cả hai giá trị đều âm, với $\operatorname{Log} w = \ln(2 \mp \sqrt3) + i\pi$. Vì $\ln(2 - \sqrt3) = -\ln(2 + \sqrt3)$, các nghiệm là $z = \pi + 2\pi k \pm i \ln(2 + \sqrt3) = \pi + 2\pi k \pm 1.317 i$.
:::

::: solution exr:cps-log-series
1. Các hệ số có môđun $1/n$ và $n^{1/n} \to 1$, nên bán kính là $1$. Các số hạng là $-(-z)^n/n$. Theo @ex:cps-boundary, $\sum w^n/n$ hội tụ với $|w| = 1$, $w \ne 1$, nên chuỗi hội tụ với $|z| = 1$, $z \ne -1$. Tại $z = -1$ chuỗi là $-\sum 1/n$, phân kỳ.
2. Theo @prop:cps-log-series, $\operatorname{Log}(1 + z) - \operatorname{Log}(1 - z) = \sum (-1)^{n-1} z^n/n + \sum z^n/n = 2 \sum_k z^{2k+1}/(2k + 1)$. Các số $1 \pm z$ có phần thực dương, nên acgumen chính của chúng nằm trong $(-\pi/2, \pi/2)$. Hiệu của hai lôgarit là một lôgarit của $(1 + z)/(1 - z)$ với phần ảo trong $(-\pi, \pi)$, nên nó là lôgarit chính.
3. Với $z = 1/3$ ta có $(1 + z)/(1 - z) = 2$, nên $\ln 2 = 2 \sum_k 3^{-(2k+1)}/(2k + 1)$. Năm số hạng cho $0.6931460$, với sai số $1.1 \times 10^{-6}$. Sáu số hạng cho $0.6931471$, với sai số $1.1 \times 10^{-7}$, đủ để chốt sáu chữ số thập phân: $\ln 2 = 0.693147$.
:::

::: solution exr:cps-pythagoras
1. Theo @thm:cauchy-product, hệ số của $z^{2m}$ trong $\cos^2 z$ là
$$ \sum_{k + l = m} \frac{(-1)^{k+l}}{(2k)! \, (2l)!} = \frac{(-1)^m}{(2m)!} \sum_{k} \binom{2m}{2k} , $$
và trong $\sin^2 z$ là
$$ \sum_{k + l = m - 1} \frac{(-1)^{k+l}}{(2k + 1)! \, (2l + 1)!} = \frac{(-1)^{m-1}}{(2m)!} \sum_{k} \binom{2m}{2k + 1} . $$
Tổng của hai hệ số là $\frac{(-1)^m}{(2m)!} \sum_j (-1)^j \binom{2m}{j}$, như đã khẳng định. Các hệ số bậc lẻ của cả hai bình phương đều bằng $0$.
2. Tổng $\sum_j (-1)^j \binom{2m}{j} = (1 - 1)^{2m}$ bằng $0$ với $m \ge 1$. Số hạng hằng là $1$, nên $\cos^2 z + \sin^2 z = 1$, theo tính duy nhất của các hệ số.
3. Theo @eq:cps-sin-cos-exp,
$$ \cos^2 z + \sin^2 z = \frac{e^{2iz} + 2 + e^{-2iz}}{4} - \frac{e^{2iz} - 2 + e^{-2iz}}{4} = 1 . $$
:::

::: solution exr:cps-sqrt-continuity
1. Trên mặt phẳng có vết cắt, $\sqrt z = e^{\frac12 \operatorname{Log} z}$ liên tục, vì $\operatorname{Log}$ liên tục ở đó. Tại $0$ ta có $|\sqrt z - \sqrt 0| = \sqrt{|z|} \to 0$.
2. Cho $r > 0$. Khi đó $\sqrt{-r} = i\sqrt r$. Các điểm $z_n = -r - i/n$ dần tới $-r$, và $\operatorname{Arg} z_n \to -\pi$, nên $\sqrt{z_n} = \sqrt{|z_n|} \, e^{i \operatorname{Arg}(z_n)/2} \to -i \sqrt r \ne \sqrt{-r}$.
3. Với $h$ trong mặt phẳng có vết cắt, $|(\sqrt h - \sqrt 0)/h| = 1/\sqrt{|h|} \to \infty$ khi $h \to 0$. Vậy thương sai phân không có giới hạn.
:::

::: solution exr:cps-exp-compute
Gói `examples/N5/series` cho các giá trị sau. Sai số tương đối được đo so với hàm thư viện `cmplx.Exp` của Go.

| $z$ | số lần chia đôi | số số hạng | cận | sai số |
| --- | --- | --- | --- | --- |
| $10i$ | 5 | 13 | $4.2 \times 10^{-13}$ | $3.0 \times 10^{-15}$ |
| $100i$ | 8 | 14 | $3.6 \times 10^{-12}$ | $1.1 \times 10^{-14}$ |
| $1000i$ | 11 | 15 | $3.0 \times 10^{-11}$ | $1.1 \times 10^{-13}$ |
| $20 + 20i$ | 6 | 14 | $8.9 \times 10^{-13}$ | $6.4 \times 10^{-15}$ |
| $-30$ | 6 | 14 | $8.9 \times 10^{-13}$ | $9.4 \times 10^{-16}$ |

1. Cận đúng trong mọi trường hợp, và nó vào khoảng $100$ lần sai số thực sự. Giá trị với $1000i$ là $0.562379076290622 + 0.826879540531934 i$.
2. Chuỗi trực tiếp cho $0.154354 - 0.988034 i$ với $z = 30i$, với sai số tương đối $10^{-4}$. Nó cho $1.2 \times 10^{26}$ với $z = 100i$ và $6.1 \times 10^{-6}$ với $z = -30$, trong khi các giá trị đúng có môđun $1$ và $9.36 \times 10^{-14}$. Số hạng lớn nhất có cỡ khoảng $e^{|z|}/\sqrt{2\pi |z|}$, và sai số làm tròn của nó, bằng $2^{-53}$ lần cỡ của nó, không triệt tiêu.
3. Vòng lặp dừng tại $k$ đầu tiên với $|z|/2^k \le 1/2$, nên $2|z| \le 2^k < 4|z|$ khi $|z| > 1/2$. Mỗi lần bình phương nhân đôi sai số tương đối, vì $(1 + \varepsilon)^2 \approx 1 + 2\varepsilon$. Vậy sai số tương đối của tổng được nhân với khoảng $2^k$, nằm giữa $2|z|$ và $4|z|$. Không phương pháp nào làm tốt hơn nhiều: làm tròn $z$ với sai số tương đối $\delta$ làm thay đổi $e^z$ một lượng tương đối $|z| \delta$.
:::

::: solution exr:cps-lean
Bổ đề `Function.Periodic.int_mul` biến một chu kỳ $c$ thành chu kỳ $n c$ với một số nguyên $n$.

```lean
import Mathlib

example : Function.Periodic Complex.exp (2 * Real.pi * Complex.I) :=
  Complex.exp_periodic

example (n : ℤ) (z : ℂ) :
    Complex.exp (z + n * (2 * Real.pi * Complex.I)) = Complex.exp z :=
  (Complex.exp_periodic.int_mul n) z

example (z : ℂ) : Complex.exp z = 1 ↔ ∃ n : ℤ, z = n * (2 * Real.pi * Complex.I) :=
  Complex.exp_eq_one_iff

#check @Complex.log_exp
```

Phát biểu của `Complex.exp_eq_one_iff` là khẳng định thứ hai của @thm:cps-exp-periodic. Bổ đề `Complex.log_exp` nói rằng $\log(e^x) = x$ khi $-\pi < \operatorname{Im} x \le \pi$, tức là trên dải của @prop:cps-exp-strip.
:::

::: solution exr:cps-holomorphic-recentering
1. Cho $|h| \le \rho/2$. Khi đó $|f(b + h) - b_0 - b_1 h| = \left| \sum_{k \ge 2} b_k h^k \right| \le C |h|^2$ với $C = \sum_{k \ge 2} |b_k| (\rho/2)^{k-2}$. Tổng này hữu hạn, vì chuỗi quanh $b$ hội tụ tuyệt đối tại khoảng cách $\rho/2 < \rho$.
2. Với $0 < |h| \le \rho/2$, phần 1 cho $\left| \frac{f(b + h) - f(b)}{h} - b_1 \right| \le C|h|$, dần tới $0$. Vậy $f'(b) = b_1$.
3. Công thức @eq:cps-recentering với $k = 1$ cho $b_1 = \sum_n n a_n (b - c)^{n-1}$. Cùng với phần 2, đây là @eq:cps-derived tại $z = b$. Chứng minh chỉ dùng chuỗi kép, không dùng @thm:cps-holomorphic.
:::

::: solution exr:cps-periods-subgroup
1. Nếu $w \in P$, lấy $z = 0$: khi đó $e^w = 1$. Ngược lại, $e^w = 1$ cho $e^{z + w} = e^z e^w = e^z$ theo @thm:cps-exp-add. Nếu $e^{w_1} = e^{w_2} = 1$, thì $e^{w_1 + w_2} = 1$ và $e^{-w_1} = 1/e^{w_1} = 1$, nên $P$ là một nhóm con.
2. Với $|w| \le 1/2$,
$$ |e^w - 1 - w| \le \sum_{n \ge 2} \frac{|w|^n}{n!} \le |w| \sum_{n \ge 2} \frac{2^{1-n}}{n!} = 2|w| (e^{1/2} - \tfrac32) \le 0.3 |w| , $$
nên $|e^w - 1| \ge 0.7 |w| \ge |w|/2$. Vậy $e^w \ne 1$ với $0 < |w| \le 1/2$.
3. $e^w = 1$ cho $e^{\operatorname{Re} w} = |e^w| = 1$, nên $\operatorname{Re} w = 0$. Cho $G \subseteq i\mathbb{R}$ là một nhóm con như vậy với $G \ne \{0\}$, và cho $t$ là infimum của các $s > 0$ với $is \in G$. Khi đó $t \ge 1/2$. Nếu $t$ không thuộc $G$, sẽ có $is_1, is_2 \in G$ với $t < s_1 < s_2 < t + 1/2$, và $i(s_2 - s_1) \in G$ sẽ là một điểm của $D(0, 1/2)$ khác $0$. Vậy $it \in G$. Với $is \in G$ viết $s = mt + r$ với $m \in \mathbb{Z}$ và $0 \le r < t$. Khi đó $ir = is - m \cdot it \in G$, nên $r = 0$ theo cách chọn $t$. Do đó $G = it\mathbb{Z}$. Với $G = P$, @prop:cps-euler-formula cho $e^{is} = 1$ khi và chỉ khi $\cos s = 1$ và $\sin s = 0$. Số $s > 0$ nhỏ nhất như vậy là $2\pi$ (@prop:elem-periodic), nên $t = 2\pi$.
:::

::: solution exr:cps-no-sqrt
1. $h$ liên tục vì là tích của các hàm liên tục, và $h(t)^2 = g(e^{it})^2 e^{-it} = e^{it} e^{-it} = 1$, nên $h(t) = \pm 1$.
2. $[0, 2\pi]$ liên thông, và $h$ liên tục với giá trị trong tập $\{1, -1\}$, nên $h$ là hằng (@prop:mcon-constant). Nhưng $h(2\pi) = g(1) e^{-i\pi} = -g(1) = -h(0)$, và $h(0) \ne 0$. Đây là một mâu thuẫn.
3. Nếu $L$ là một nhánh của lôgarit, thì $e^{L/2}$ liên tục và $(e^{L/2})^2 = e^{L} = z$. Một nhánh trên một tập mở chứa đường tròn đơn vị sẽ cho một căn bậc hai liên tục trên đường tròn, điều mà phần 2 loại trừ.
:::

::: solution exr:cps-recentering-radius
1. $\frac{1}{1 - z} = \frac{1}{(1 - b) - (z - b)} = \sum_{k \ge 0} \frac{(z - b)^k}{(1 - b)^{k+1}}$ với $|z - b| < |1 - b|$, và bán kính là $|1 - b|$ theo tiêu chuẩn căn. Vì $|1 - b| \ge 1 - |b|$ với dấu bằng khi và chỉ khi $b$ là một số thực không âm, bán kính được hứa hẹn là bán kính thực sự khi và chỉ khi $b \in [0, 1)$.
2. Chuỗi có bán kính $1$, vì các hệ số của nó là $0$ và $1$. Với $n \ge m$ ta có $\eta^{2^n} = 1$, nên $f(t\eta) = \sum_{n < m} (t\eta)^{2^n} + \sum_{n \ge m} t^{2^n}$. Tổng thứ nhất bị chặn bởi $m$, và tổng thứ hai dần tới $\infty$ khi $t \to 1$. Bây giờ cho $g$ là tổng của chuỗi của $f$ quanh $b = r\eta$, và giả sử bán kính của nó là $\rho > 1 - r$. Theo @thm:cps-recentering, $g = f$ trên $|z - b| < 1 - r$, tập này chứa các điểm $t\eta$ với $r \le t < 1$. Điểm $\eta$ nằm trong đĩa $|z - b| < \rho$, nên $f(t\eta) = g(t\eta) \to g(\eta)$, một mâu thuẫn.
3. Chuỗi $F$ của @ex:cps-log-analytic có các hệ số $(-1)^{n-1}/(n c^n)$, nên bán kính của nó là $|c|$. Khi $\operatorname{Re} c < 0$, khoảng cách từ $c$ tới vết cắt là $|\operatorname{Im} c| < |c|$, và đĩa của $F$ cắt qua vết cắt. Tổng $F$ liên tục, còn $\operatorname{Log}$ nhảy khi đi qua vết cắt, nên $F \ne \operatorname{Log}$ ở phía bên kia vết cắt. Ở đó $F$ là nhánh $\operatorname{Log} + 2\pi i$; với $c = -1 + \frac{i}{10}$ và $z = -1 - \frac{i}{10}$ nó cho $0.005 + 3.241 i$.
:::

::: solution exr:cps-fejer
1. Đặt $W_k = \sum_{j=1}^{k} w^j$, sao cho $|W_k| = |w(1 - w^k)/(1 - w)| \le 2/|1 - w|$. Lấy tổng từng phần cho
$$ \sum_{k=1}^{p} \frac{w^k}{k} = \frac{W_p}{p} + \sum_{k=1}^{p-1} W_k \left( \frac1k - \frac{1}{k + 1} \right) , $$
nên môđun không quá $\frac{2}{|1 - w|} \left( \frac1p + 1 - \frac1p \right) = \frac{2}{|1 - w|}$.
2. $V_n(w) = \sum_{k=1}^{n} w^k/k - \sum_{k=1}^{n} w^{n+k}/k$. Với $p \le n$ tổng riêng là $\sum_{k \le p} w^k/k$, có môđun không quá $\min(H_n, 2/|1 - w|)$ theo phần 1. Với $p = n + q$, $1 \le q \le n$, tổng riêng là $L_n(w) - w^n \sum_{k \le q} w^k/k$, có môđun không quá $\min(2H_n, 4/|1 - w|)$.
3. Mỗi hệ số có môđun không quá $\varepsilon_j/k \le 1$, nên bán kính ít nhất là $1$. Hệ số của $z^{m_j + 1}$ là $\varepsilon_j e^{-i\alpha_j}$, có môđun $1/j^2$, và $(1/j^2)^{1/(m_j + 1)} \to 1$. Vậy bán kính là $1$. Cho $|z| = 1$ và $w_j = z e^{-i\alpha_j}$. Theo phần 2, mỗi khối $j$ đầy đủ hay một phần của một tổng riêng có môđun không quá $4\varepsilon_j/|1 - w_j|$. Vậy chuỗi hội tụ nếu $\sum_j \varepsilon_j/|1 - w_j| < \infty$, theo tiêu chuẩn Cauchy. Với $z \ne 1$ ta có $|1 - w_j| = |e^{i\alpha_j} - z| \to |1 - z| > 0$, nên các số hạng không quá một hằng số nhân $1/j^2$ khi $j$ lớn. Với $z = 1$, $|1 - w_j| = 2\sin(\alpha_j/2) \ge 2\alpha_j/\pi$, vì $\sin x \ge 2x/\pi$ trên $[0, \pi/2]$. Khi đó $\varepsilon_j/|1 - w_j| \le \frac{\pi}{2} j^{-3/2}$, và các số hạng này cũng khả tổng.
4. Tại $z = e^{i\alpha_j}$ ta có $w_j = 1$. Các số hạng của chuỗi có bậc từ $m_j + 1$ tới $m_j + n_j$ cộng lại thành $\varepsilon_j H_{n_j} \ge \varepsilon_j \ln n_j \ge \varepsilon_j j^2 = 1$. Vậy các tổng riêng không Cauchy đều trên đường tròn.
:::

::: solution exr:cps-exp-unique
1. Cho $h(z) = f(z) e^{-z}$. Khi đó $h' = f' e^{-z} - f e^{-z} = 0$ trên $\mathbb{C}$, nên $h$ là hằng theo @thm:hol-zero-derivative, với $h(0) = 1$. Do đó $f(z) = e^z$, nhờ $e^z e^{-z} = 1$.
2. Vì $(n + 1)! \, j! \le (n + 1 + j)!$,
$$ \left| \sum_{k > n} \frac{z^k}{k!} \right| \le \frac{|z|^{n+1}}{(n + 1)!} \sum_{j \ge 0} \frac{(n + 1)! \, |z|^j}{(n + 1 + j)!} \le \frac{|z|^{n+1}}{(n + 1)!} e^{|z|} . $$
3. Phần 2 cho cận với $p_n$ với $C = e/(n + 1)!$ trên $|z| \le 1$. Cho $p$ là một đa thức khác như vậy, và $q = p - p_n = \sum_{k \le n} q_k z^k$. Khi đó $|q(z)| \le C' |z|^{n+1}$ khi $|z|$ nhỏ. Nếu $q \ne 0$, cho $q_k$ là hệ số khác không đầu tiên của nó. Khi đó $|q(z)|/|z|^k \to |q_k| > 0$ khi $z \to 0$, nhưng cũng có $|q(z)|/|z|^k \le C' |z|^{n+1-k} \to 0$. Vậy $q = 0$.
4. $g(0) = g(0)^2$, nên $g(0)$ bằng $0$ hoặc $1$. Nếu $g(0) = 0$, thì $g(z) = g(z) g(0) = 0$ với mọi $z$, điều bị loại trừ. Vậy $g(0) = 1$, và
$$ \frac{g(z + h) - g(z)}{h} = g(z) \frac{g(h) - g(0)}{h} \to a \, g(z) . $$
Vậy $g' = a g$. Như trong phần 1, $g(z) e^{-az}$ có đạo hàm $0$ và giá trị $1$ tại $0$, nên $g(z) = e^{az}$.
:::
