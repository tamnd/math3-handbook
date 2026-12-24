---
title: "Bài tập"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/exercises.md
source_hash: "495821d1"
translator: agent
reviewed_by: ""
---

::: exercise exr:dlwt-cube-root {level=1}
Nhân $1 + \gamma e$ trên ba liên hợp $\gamma$ của $\sqrt[3]{2}$.
:::

::: exercise exr:dlwt-log-two {level=1}
Từ trường hợp $n = 2$ của @thm:dlwt-linear, suy ra rằng $\log2$ siêu việt.
:::

::: exercise exr:dlwt-arctan {level=1}
Chứng tỏ rằng $\arctan2$ siêu việt.
:::

::: exercise exr:dlwt-formal-product {level=1}
Tính tích của các tổng hình thức $[0] + [1]$ và $[0] - [1] + [2]$. Những số hạng nào triệt tiêu?
:::

::: exercise exr:dlwt-pi-twice {level=2}
Từ @thm:dlwt-linear, đưa ra hai chứng minh rằng $\pi$ siêu việt, một chứng minh với $e^{i\pi}$ và một chứng minh với một giá trị của sin.
:::

::: exercise exr:dlwt-pairs {level=2}
Chứng tỏ rằng $e$ và $e^{\sqrt2}$ độc lập đại số trên $\mathbb{Q}$. Các số $e$, $e^{\sqrt2}$ và $e^{(1+\sqrt2)/2}$ có độc lập đại số không?
:::

::: exercise exr:dlwt-arc-end {level=2}
Một cung của đường tròn đơn vị bắt đầu tại $(1, 0)$ và có độ dài đại số $s > 0$. Chứng tỏ rằng cả hai tọa độ của đầu mút kia đều siêu việt.
:::

::: exercise exr:dlwt-hyperbolic {level=2}
Cho $\alpha \neq 0$ là số đại số. Chứng tỏ rằng $\sinh\alpha$, $\cosh\alpha$ và $\tanh\alpha$ xác định và siêu việt.
:::

::: exercise exr:dlwt-tan-fixed {level=2}
Chứng tỏ rằng mọi nghiệm thực $x \neq 0$ của $\tan x = x$ đều siêu việt.
:::

::: exercise exr:dlwt-order-products {level=2}
Trong thứ tự của @lem:dlwt-order, cho $z \prec w$. Chứng tỏ rằng $rz \prec rw$ với mọi số thực $r > 0$, và rằng $-w \prec -z$. Với những $u \in \mathbb{C}$ nào thì $z \prec w$ suy ra $uz \prec uw$ với mọi $z$ và $w$?
:::

::: exercise exr:dlwt-pair-three {level=2}
Đặt $C = [\sqrt2] + [-\sqrt2]$, $l = 1$ và $p = 3$. Tính $J_1$ và $J_2$ dưới giả thiết $\operatorname{ev}(C) = 0$, và kiểm tra @eq:dlwt-congruence.
:::

::: exercise exr:dlwt-omega {level=2}
Chứng tỏ rằng $xe^x = 1$ có đúng một nghiệm thực, và nghiệm này siêu việt.
:::

::: exercise exr:dlwt-e-coefficients {level=2}
Những chuỗi nào sau đây thỏa mãn các điều kiện 2 và 3 của @def:dlwt-e-function: $\sin\beta z$ với $\beta$ đại số, $\ \sum z^n$, $\ \sum z^n/(n!)^2$?
:::

::: exercise exr:dlwt-log-independent {level=2}
Giả sử giả thuyết Schanuel đúng. Chứng tỏ rằng $\log2$ và $\log3$ độc lập đại số.
:::

::: exercise exr:dlwt-polynomial-value {level=3}
Cho $P(x, y)$ là một đa thức với hệ số đại số, và cho $\alpha \neq 0$ là số đại số. Giả sử đa thức $P(\alpha, y)$ khác không. Chứng tỏ rằng $P(\alpha, e^\alpha) \neq 0$. Khi nào giá trị này là số đại số?
:::

::: exercise exr:dlwt-tower {level=3}
Giả sử giả thuyết Schanuel đúng. Chứng tỏ rằng $e$ và $e^e$ độc lập đại số, rồi chứng tỏ rằng $e$, $e^e$ và $e^{e^e}$ cũng vậy.
:::

::: exercise exr:dlwt-linear-form {level=4 source=popken1929}
Tìm một cận dưới của $\lvert a_0 + a_1e + a_2e^2\rvert$, với các số nguyên $a_i$ không cùng bằng không và có $\lvert a_i\rvert \leq H$, trong đó $H \geq 3$. Cận chỉ được phụ thuộc vào $H$. Chứng tỏ rằng có thể lấy $H^{-c\log\log H}$ với một hằng số tuyệt đối $c$. (Dùng các phân số của @prop:dliu-hermite-fractions với một số nguyên tố thích hợp.)
:::

::: exercise exr:dlwt-lean {level=2 lean=true}
Trong Mathlib, vành $\mathcal{E}$ là `AddMonoidAlgebra ℂ ℂ`, và $\beta[\alpha]$ là `single α β`. Chứng minh trong Lean quy tắc cho tích của hai hàm mũ, và chứng minh rằng $\mathcal{E}$ không có ước của không.

```lean
import Mathlib.Algebra.Group.UniqueProds.VectorSpace
import Mathlib.Algebra.MonoidAlgebra.NoZeroDivisors
import Mathlib.Analysis.Complex.Basic

open AddMonoidAlgebra in
example (z w : ℂ) :
    (single z 1 * single w 1 : AddMonoidAlgebra ℂ ℂ) = single (z + w) 1 := by
  sorry

example (a b : AddMonoidAlgebra ℂ ℂ) (ha : a ≠ 0) (hb : b ≠ 0) :
    a * b ≠ 0 := by
  sorry
```
:::
