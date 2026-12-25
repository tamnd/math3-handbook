---
title: "Bài tập"
source: content/T8-diophantine-approximation/03-liouville-e-pi/exercises.md
source_hash: "40bdee6e"
translator: agent
reviewed_by: ""
---

::: exercise exr:dliu-digits {level=1}
Tìm một số Liouville có mọi chữ số thập phân là $0$ hoặc $2$.
:::

::: exercise exr:dliu-linear {level=1}
Tính tích phân $I(t)$ của @eq:dliu-hermite-identity cho $f(x) = x$ theo hai cách.
:::

::: exercise exr:dliu-e-squared {level=1}
Dùng @prop:dliu-hermite-fractions, nhưng không dùng @thm:dliu-e, chứng minh rằng $e^2$ vô tỉ.
:::

::: exercise exr:dliu-shift {level=2}
Chứng minh rằng tổng của một số Liouville và một số hữu tỉ là một số Liouville.
:::

::: exercise exr:dliu-tree {level=2}
Không dùng định lý Baire, chứng minh rằng $\mathcal{L}$ không đếm được. Dùng một cây các chữ số.
:::

::: exercise exr:dliu-product {level=2}
Chứng minh rằng mọi số dương đều là tích của hai số Liouville.
:::

::: exercise exr:dliu-rational-powers {level=2}
Cho $a$ và $b$ là các số nguyên dương. Dùng tích phân Hermite, chứng minh rằng $e^{a/b}$ vô tỉ.
:::

::: exercise exr:dliu-degree-two {level=2}
Cho $a_0, a_1, a_2$ là các số nguyên có giá trị tuyệt đối không quá $10$, và cho $a_0 \neq 0$. Chứng minh rằng $p = 5$ hoặc $p = 7$ là đủ để chứng minh $a_0 + a_1e + a_2e^2 \neq 0$.
:::

::: exercise exr:dliu-sine {level=2}
Chứng minh rằng $\sin1$ siêu việt. Dùng tích phân Hermite với các không điểm tại $i, 2i, \dots, mi$.
:::

::: exercise exr:dliu-chebyshev-quotient {level=2}
Chứng minh rằng $\frac{(30n)!\,n!}{(15n)!\,(10n)!\,(6n)!}$ là một số nguyên với mỗi $n \geq 1$.
:::

::: exercise exr:dliu-maximum {level=2}
Dùng các đạo hàm riêng, tìm giá trị lớn nhất của $\frac{x(1-x)y(1-y)}{1-xy}$ trên hình vuông đơn vị mở.
:::

::: exercise exr:dliu-binomial-sum {level=2}
Chứng minh rằng số $b_n$ của @thm:dliu-beukers cũng bằng $\sum_{k=0}^{n}(-1)^{n+k}\binom nk\binom{n+k}k^2$.
:::

::: exercise exr:dliu-pi-and-e {level=2}
Chứng minh rằng ít nhất một trong các số $\pi + e$ và $\pi e$ siêu việt.
:::

::: exercise exr:dliu-two-bases {level=3}
Trong @lem:dliu-sequence, giả sử ta chỉ biết $s^{n(1+o(1))} \leq \lvert b_n\xi - a_n\rvert \leq r^{n(1+o(1))}$, với $0 < s \leq r < 1$. Chứng minh rằng $\mu(\xi) \leq \frac{\log R + \log(1/s)}{\log(1/r)}$.
:::

::: exercise exr:dliu-log-two {level=3}
Cho $P_n$ là đa thức @eq:dliu-legendre. Dùng $\int_0^1\frac{P_n(x)}{1+x}\,dx$ để chứng minh rằng $\mu(\log2) \leq 5.37$.
:::

::: exercise exr:dliu-e-not-liouville {level=4}
Chỉ dùng trường hợp $m = 1$ của các phân số Hermite, chứng minh rằng $\mu(e) = 2$. Nói riêng, $e$ không phải là số Liouville.
:::

::: exercise exr:dliu-least-prime {level=2 compute=true}
Viết một chương trình tìm số nguyên tố nhỏ nhất mà với nó cận @eq:dliu-e-small chứng minh được $P(e) \neq 0$. Thử nó với $x^2 - 3x + 1$, $3x - 8$ và $7x - 19$.
:::

::: exercise exr:dliu-lean {level=2 lean=true}
Chứng minh đồng nhất thức Hermite cho một đa thức thực trong Lean. Trong Mathlib, `f.sumIDeriv` là tổng $F$ của mọi đạo hàm.

```lean
import Mathlib.Algebra.Polynomial.SumIteratedDerivative
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Topology.Algebra.Polynomial

example (f : Polynomial ℝ) (t : ℝ) :
    ∫ u in (0 : ℝ)..t, Real.exp (t - u) * f.eval u =
      Real.exp t * f.sumIDeriv.eval 0 - f.sumIDeriv.eval t := by
  sorry
```
:::
