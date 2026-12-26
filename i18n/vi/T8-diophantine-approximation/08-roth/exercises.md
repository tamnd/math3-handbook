---
title: "Bài tập"
source: content/T8-diophantine-approximation/08-roth/exercises.md
source_hash: "0f53cb01"
translator: agent
reviewed_by: ""
---

::: exercise exr:drot-quadratic {level=1}
Chứng minh định lý Roth cho một số vô tỉ bậc hai $\alpha$ mà không dùng công cụ của chương này. Hãy chứng tỏ rằng $\lvert\alpha - p/q\rvert > c/q^2$ với mọi phân số, với một $c > 0$ phụ thuộc vào $\alpha$.
:::

::: exercise exr:drot-index-example {level=1}
Tính chỉ số của $(x - 1)^2(y - 1)$ tại $(1, 1)$ với $d = (2, 1)$, $d = (1, 1)$ và $d = (3, 3)$.
:::

::: exercise exr:drot-three-power {level=1}
Chứng tỏ rằng $\xi = \sum_{k\geq0}2^{-3^k}$ là siêu việt, và nó không phải là một số Liouville.
:::

::: exercise exr:drot-epsilon-zero {level=1}
Chứng tỏ rằng @thm:drot-roth trở thành sai với mọi số vô tỉ đại số $\alpha$ nếu $\varepsilon = 0$.
:::

::: exercise exr:drot-thue-equation {level=2}
Chứng tỏ rằng $x^4 - 2y^4 = x + y$ chỉ có hữu hạn nghiệm nguyên.
:::

::: exercise exr:drot-almost-all {level=2}
Dùng định lý Khinchin của Chương 11, chứng tỏ hai điều với hầu mọi số thực $\alpha$. Bất đẳng thức $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$ có vô hạn nghiệm với $q \geq 2$. Bất đẳng thức $\lvert\alpha - p/q\rvert < 1/(q^2(\log q)^{1+\varepsilon})$ chỉ có hữu hạn nghiệm với mỗi $\varepsilon > 0$.
:::

::: exercise exr:drot-count-one {level=2 lean=true}
Chứng minh trực tiếp @lem:drot-counting với $m = 1$: với $d \geq 1$ và $0 \leq \varepsilon \leq \frac12$, có không quá $e^{-2\varepsilon^2}(d + 1)$ số nguyên $i$ với $0 \leq i \leq d$ thỏa mãn $i \leq (\frac12 - \varepsilon)d$. Sau đó, chứng minh điều này trong Lean.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp

example (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) :
    (((Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ Real.exp (-2 * ε ^ 2) * (d + 1) := by
  sorry
```
:::

::: exercise exr:drot-chebyshev {level=2}
Chứng minh một bổ đề đếm yếu hơn bằng bất đẳng thức Chebyshev: với $\varepsilon > 0$, tỉ lệ các điểm của hộp có $\sum_h i_h/d_h \leq m(\frac12 - \varepsilon)$ không quá $1/(4\varepsilon^2m)$. Nó có đủ cho chứng minh của định lý Roth không?
:::

::: exercise exr:drot-expansion {level=2}
Cho $P \in \mathbb{Z}[x_1, \dots, x_m]$ có bậc không quá $d_h$ theo $x_h$, và cho $r = (p_1/q_1, \dots, p_m/q_m)$. Chứng tỏ rằng $q_1^{d_1}\cdots q_m^{d_m}\partial_JP(r)$ là một số nguyên với mọi $J$, và $\lvert\partial_JP(r)\rvert \leq 2^{d_1+\dots+d_m}H(P)\prod_h\max(1, \lvert r_h\rvert)^{d_h}$.
:::

::: exercise exr:drot-derivative-index {level=2}
Chứng tỏ rằng quy tắc 3 của @prop:drot-index-rules có thể là một bất đẳng thức ngặt, với $P = x^2 + y$ tại $(0, 0)$ và $d = (2, 2)$. Chứng tỏ rằng với một biến, nó là một đẳng thức khi cấp của không điểm ít nhất là $j$.
:::

::: exercise exr:drot-wronskian-three {level=2}
Tìm các đa chỉ số cho một định thức Wronski suy rộng khác không của $x$, $y$ và $xy$ trong $\mathbb{Q}[x, y]$. Chứng tỏ rằng mọi định thức Wronski suy rộng của $x + y$, $x - y$ và $x$ đều là $0$.
:::

::: exercise exr:drot-char-p {level=2}
Chứng tỏ rằng @lem:drot-wronskian không đúng trên một trường có đặc số $p > 0$.
:::

::: exercise exr:drot-lemma-one {level=2}
Với $m = 1$, chứng tỏ rằng bổ đề Roth là bổ đề Gauss ở dạng sau: nếu $(qx - p)^k$ là ước của $P \in \mathbb{Z}[x]$, $P \neq 0$, với $\gcd(p, q) = 1$, thì $q^k \leq H(P)$. Chứng tỏ rằng $P = (qx - p)^k$ với $0 \leq p \leq q$ có $q^k \leq H(P) \leq (2q)^k$, nên cận này là chặt nhất, sai khác một thừa số không quá $2^k$.
:::

::: exercise exr:drot-ten-power {level=2}
Dùng định lý Roth, chứng tỏ rằng $\sum_{k\geq1}10^{-\lfloor2.5^k\rfloor}$ là siêu việt. Vì sao định lý Roth không đủ cho $\sum_k10^{-\lfloor1.5^k\rfloor}$?
:::

::: exercise exr:drot-tower {level=3}
Cho $\alpha$ là một số vô tỉ đại số với các phân số hội tụ $p_n/q_n$. Chứng tỏ rằng với mỗi $\varepsilon > 0$, ta có $\log\log q_n \leq \varepsilon n$ với mọi $n$ đủ lớn.
:::

::: exercise exr:drot-decreasing-degrees {level=3}
Chứng tỏ rằng @thm:drot-roth-lemma trở thành sai với $m = 2$ nếu bỏ giả thiết 2. Với $d_1 = d_2 = d$ và $P = (x_1 - x_2)^d$, mọi giả thiết khác có thể đúng cho các phân số $p/q$ với $q$ lớn, trong khi chỉ số là $1$.
:::

::: exercise exr:drot-window {level=4}
Cho $\alpha$ là số đại số bậc $n \geq 2$ và $0 < \varepsilon \leq 1$. Chứng tỏ rằng @eq:drot-roth có không quá $1 + \log k/\log(1 + \varepsilon/2)$ nghiệm tối giản với $Q \leq q \leq Q^k$, nếu $Q$ đủ lớn theo $\alpha$ và $\varepsilon$. Sau đó, cho $\alpha$ là một số nguyên đại số. Dùng chứng minh của Mục 8.7, chứng tỏ rằng mọi nghiệm với $q$ lớn nằm trong không quá $m - 1$ cửa sổ $[Q, Q^{2/\omega}]$.
:::

::: exercise exr:drot-cube-root-compute {level=2 compute=true}
Tính $40$ thương riêng đầu tiên của $\sqrt[3]2$ bằng phương pháp của Mục 8.9, ba thương đầu tính bằng tay và các thương còn lại bằng máy tính. Sau đó, tìm số mũ của các phân số hội tụ từ các thương riêng này bằng @thm:dcfr-exponent, và so sánh với @fig:drot-convergents.
:::
