---
title: "Bài tập"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/exercises.md
source_hash: "e91bb92d"
translator: agent
reviewed_by: ""
---

::: exercise exr:skpl-square-swap {level=1}
Trong mặt phẳng lượng tử $k_q[x, y]$, viết $y^2 x^2$ và $(y x)^3$ thành các bội của $x^2 y^2$ và $x^3 y^3$.
:::

::: exercise exr:skpl-delta-one {level=1}
Cho $\delta$ là một $\sigma$-đạo hàm của một vành $R$. Chỉ ra rằng $\delta(1) = 0$. Nếu $r \in R$ khả nghịch, chỉ ra rằng $\delta(r^{-1}) = -\sigma(r)^{-1} \delta(r) \, r^{-1}$.
:::

::: exercise exr:skpl-shift-domain {level=1}
Trong đại số dịch chuyển $k[y][x; \sigma]$ với $\sigma(y) = y + 1$, chỉ ra rằng $x^n f(y) = f(y + n) x^n$, và chỉ ra rằng vành này là một miền. Khi $k$ có đặc số $p > 0$, tìm mọi $n \geq 1$ sao cho $x^n$ thuộc tâm.
:::

::: exercise exr:skpl-minus-one-square {level=1}
Cho $q = -1$ trong một trường có đặc số $\neq 2$. Khai triển $(x + y)^2$ và $(x + y)^4$ trong $k_q[x, y]$, một lần bằng @prop:skpl-binomial và một lần bằng quy tắc $y x = -x y$.
:::

::: exercise exr:skpl-inner-change {level=2}
Cho $R$ là một vành, $\sigma$ là một tự đồng cấu và $a \in R$.

1. Chỉ ra rằng $\delta(r) = a r - \sigma(r) a$ là một $\sigma$-đạo hàm.
2. Trong $S = R[x; \sigma, \delta]$, cho $x' = x - a$. Chỉ ra rằng $x' r = \sigma(r) x'$ với $r \in R$, và $1, x', x'^2, \dots$ là một cơ sở của $S$ trên $R$. Từ đó suy ra $S$ là một vành đa thức xoắn $R[x'; \sigma]$.
:::

::: exercise exr:skpl-conj-centre {level=2}
Cho $S = \mathbb{C}[x; \sigma]$ với phép liên hợp phức $\sigma$.

1. Chỉ ra rằng tâm của $S$ là $\mathbb{R}[x^2]$.
2. Chỉ ra rằng $S / S (x^2 + 1)$ đẳng cấu với vành các quaternion $\mathbb{H}$. Dùng @ex:divr-hamilton.
3. Từ đó suy ra $x^2 + 1$ không là tích của hai phần tử bậc $1$.
:::

::: exercise exr:skpl-torus-units {level=2}
Cho $T$ là hình xuyến lượng tử với một $q \neq 0$ nào đó. Sắp thứ tự các cặp $(a, b) \in \mathbb{Z}^2$ theo thứ tự từ điển. Chỉ ra rằng số hạng lớn nhất của một tích $f g$ là tích của các số hạng lớn nhất của $f$ và $g$, và điều tương tự đúng cho các số hạng nhỏ nhất. Từ đó suy ra $T$ là một miền, và các phần tử khả nghịch của nó là các $c x^a y^b$ với $c \neq 0$.
:::

::: exercise exr:skpl-automorphisms {level=2}
Cho $q \neq 0$ và $\alpha, \beta \in k^\times$.

1. Chỉ ra rằng có một tự đẳng cấu của $k_q[x, y]$ với $x \mapsto \alpha x$ và $y \mapsto \beta y$.
2. Chỉ ra rằng có một tự đẳng cấu với $x \mapsto y$ và $y \mapsto x$ khi và chỉ khi $q^2 = 1$.
:::

::: exercise exr:skpl-minus-one-free {level=2}
Cho $q = -1$, và cho $C = k[x^2, y^2] \subseteq k_q[x, y]$.

1. Chỉ ra rằng $C$ thuộc tâm, và $k_q[x, y]$ là một $C$-môđun tự do với cơ sở $1, x, y, x y$.
2. Trong đặc số $\neq 2$, chỉ ra rằng $C$ là tâm.
3. Điều gì thay đổi trong đặc số $2$?
:::

::: exercise exr:skpl-right-chain {level=2}
Cho $S$ là một miền và $a, b$ là hai phần tử khác không của $S$ sao cho $a S \cap b S = 0$.

1. Chỉ ra rằng tổng $\sum_{n \geq 0} b^n a S$ là tổng trực tiếp.
2. Từ đó suy ra $S$ không là Noether phải.
3. Áp dụng điều này cho $K[t; \sigma]$ với $K = k(s)$ và $\sigma(s) = s^2$, bằng @prop:oreq-one-sided.
:::

::: exercise exr:skpl-primes-xy {level=2}
Cho $q \neq 0$ và $S = k_q[x, y]$. Ta dùng iđêan nguyên tố theo nghĩa của @def:prsr-prime.

1. Chỉ ra rằng $S x$ và $S y$ là các iđêan hai phía với $S / S x \cong k[y]$ và $S / S y \cong k[x]$.
2. Chỉ ra rằng các iđêan nguyên tố của $S$ chứa $x$ là $S x$ và các iđêan $S x + S g(y)$ với $g \in k[y]$ monic và bất khả quy.
3. Hãy nêu các iđêan nguyên tố chứa $y$, và tìm các iđêan nguyên tố chứa cả $x$ và $y$.
:::

::: exercise exr:skpl-binomial-compute {level=2 compute=true}
Viết một chương trình nhân trong đại số tự do $k\langle x, y \rangle$ theo môđun $y x - q x y$, bằng cách chuyển mọi $y$ sang bên phải mọi $x$. Kiểm tra @prop:skpl-binomial với $n \leq 8$ và với một số giá trị của $q$, trong đó có $q = 1$, $q = -1$ và một căn của đơn vị có cấp $3$. Bạn cũng có thể dùng gói `examples/A18/skew`.
:::

::: exercise exr:skpl-matrix-units {level=2}
Cho $q = 0$, khi đó $S = A_1^0(k)$ có $y x = 1$. Cho $z = 1 - x y$ và $e_{ij} = x^i z y^j$ với $i, j \geq 0$.

1. Chỉ ra rằng $z x = 0$, $y z = 0$ và $z^2 = z$.
2. Chỉ ra rằng $e_{ij} e_{lm} = e_{im}$ nếu $j = l$, và $e_{ij} e_{lm} = 0$ nếu $j \neq l$.
3. Chỉ ra rằng các $e_{ij}$ độc lập tuyến tính. Từ đó suy ra với mọi $n \geq 1$, không gian sinh bởi các $e_{ij}$ với $i, j < n$, với các phép toán của $S$, là một vành đẳng cấu với $M_n(k)$. Chỉ ra rằng phần tử đơn vị của vành này là $1 - x^n y^n$.
:::

::: exercise exr:skpl-primes-generic {level=3}
Cho $q \neq 0$ không là căn của đơn vị. Chỉ ra rằng mọi iđêan khác không của $k_q[x, y]$ chứa một đơn thức $x^i y^j$, và mọi iđêan nguyên tố khác không chứa $x$ hoặc $y$. Cùng với @exr:skpl-primes-xy, liệt kê mọi iđêan nguyên tố.
:::

::: exercise exr:skpl-char-p {level=3}
Cho $k$ là một trường có đặc số $p > 0$, cho $R = k[y] / (y^p)$, và cho $\delta$ là ánh xạ cảm sinh bởi $d/dy$.

1. Chỉ ra rằng $d/dy$ ánh xạ iđêan $(y^p)$ của $k[y]$ vào chính nó, nên $\delta$ là một đạo hàm xác định tốt của $R$.
2. Chỉ ra rằng $R$ là $\delta$-đơn và $\delta$ không là đạo hàm trong.
3. Chỉ ra rằng $x^p$ thuộc tâm của $R[x; \delta]$, và từ đó suy ra $R[x; \delta]$ không đơn.
4. Vì sao vành $k[y]$ với $\delta = d/dy$ không cho một ví dụ như vậy?
:::

::: exercise exr:skpl-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, `SkewPolynomial R` là vành $R[x; \varphi]$ ứng với tự đồng cấu `φ` cho bởi một tác động của `Multiplicative ℕ` lên `R`. Chứng minh quy tắc $x a = \varphi(a) x$ bằng các bổ đề `C_mul_X_eq_monomial`, `monomial_zero_left` và `X_mul_monomial`.

```lean
import Mathlib.Algebra.SkewPolynomial.Basic
open SkewPolynomial

example {R : Type*} [Semiring R] [MulSemiringAction (Multiplicative ℕ) R] (a : R) :
    (X : SkewPolynomial R) * C a = C (φ a) * X := by
  sorry
```
:::

## Cùng trao đổi

- Trong chương này, các hệ số đứng ở bên trái. Những khẳng định nào của @sec:skpl-division và @sec:skpl-hilbert thay đổi nếu các hệ số đứng ở bên phải, và vì sao một tự đẳng cấu $\sigma$ làm cho lựa chọn này không gây hại?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $(x + y)^3 = x^3 + y^3$ khi $y x = q x y$ và $q^3 = 1 \neq q$, bằng các từ của @eq:skpl-gauss-words.
