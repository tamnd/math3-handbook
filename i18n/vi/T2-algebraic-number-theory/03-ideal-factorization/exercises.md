---
title: "Bài tập"
source: content/T2-algebraic-number-theory/03-ideal-factorization/exercises.md
source_hash: "cab4f8fd"
translator: agent
reviewed_by: ""
---

::: exercise exr:idfn-norm-three {level=1}
Cho $\mathfrak{p}_3 = (3, 1 + \sqrt{-5})$ trong $\mathbb{Z}[\sqrt{-5}]$. Chứng tỏ rằng chuẩn của nó là $3$. Tìm dạng chuẩn Hermite của $\mathfrak{p}_3^2$, và một phần tử sinh của iđêan này.
:::

::: exercise exr:idfn-minus-six {level=1}
Cho $\mathfrak{a} = (2, \sqrt{-6})$ và $\mathfrak{b} = (3, \sqrt{-6})$ trong $\mathbb{Z}[\sqrt{-6}]$.

1. Chứng tỏ rằng $\mathfrak{a}^2 = (2)$ và $\mathfrak{a}$ không phải là iđêan chính.
2. Dùng $\mathfrak{a}$ và $\mathfrak{b}$ để giải thích hai cách phân tích $6 = 2 \cdot 3 = -(\sqrt{-6})^2$.
:::

::: exercise exr:idfn-prime-norm {level=1}
Chứng tỏ rằng một iđêan của $\mathcal{O}_K$ có chuẩn là một số nguyên tố thì là một iđêan nguyên tố. Có phải chuẩn của mọi nguyên tố của $K$ đều là một số nguyên tố không?
:::

::: exercise exr:idfn-gauss-four {level=1}
Tìm mọi iđêan có chuẩn $4$ trong $\mathbb{Z}[i]$, và mọi iđêan có chuẩn $5$.
:::

::: exercise exr:idfn-primes {level=2}
Chứng minh @prop:idfn-primes. Bạn có thể dùng @exr:nfld-infinitely-many-primes.
:::

::: exercise exr:idfn-norm-inside {level=2}
Chứng tỏ rằng $\operatorname{N}\mathfrak{a} \in \mathfrak{a}$ với mọi iđêan khác không $\mathfrak{a}$ của $\mathcal{O}_K$. Có phải $\operatorname{N}\mathfrak{a}$ luôn là số nguyên dương nhỏ nhất trong $\mathfrak{a}$ không?
:::

::: exercise exr:idfn-finite {level=2}
Chứng minh @prop:idfn-finite bằng @exr:idfn-norm-inside.
:::

::: exercise exr:idfn-pid-gcd {level=2}
Cho $R$ là một miền iđêan chính, và cho $(a, b) = (g)$ với $a, b \in R$.

1. Chứng tỏ rằng $g$ là một ước chung lớn nhất của $a$ và $b$, và $g = ra + sb$ với $r, s \in R$.
2. Chứng tỏ rằng $2$ và $1 + \sqrt{-5}$ có ước chung lớn nhất $1$ trong $\mathbb{Z}[\sqrt{-5}]$, nhưng $1$ không có dạng $2r + (1 + \sqrt{-5})s$.
:::

::: exercise exr:idfn-prime-to-six {level=2}
Tìm một iđêan của $\mathbb{Z}[\sqrt{-5}]$ trong lớp của $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$ có chuẩn nguyên tố cùng nhau với $6$. Phần tử $\lambda \in \mathbb{Q}(\sqrt{-5})$ nào đưa $\mathfrak{p}_2$ đến nó?
:::

::: exercise exr:idfn-minus-13 {level=2}
Chứng tỏ rằng các nghiệm nguyên duy nhất của $y^2 + 13 = x^3$ là $(17, 70)$ và $(17, -70)$. Dùng việc $\operatorname{Cl}(\mathbb{Q}(\sqrt{-13}))$ có cấp $2$ (@prop:idfn-class-26).
:::

::: exercise exr:idfn-units-modulo {level=3}
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$.

1. Chứng tỏ rằng $\mathcal{O}_K/\mathfrak{a}$ có $\operatorname{N}\mathfrak{a}\prod_{\mathfrak{p} \mid \mathfrak{a}}\bigl(1 - \frac{1}{\operatorname{N}\mathfrak{p}}\bigr)$ phần tử khả nghịch.
2. Phát biểu điều tương tự của định lý Euler $a^{\varphi(m)} \equiv 1 \pmod m$ cho các iđêan.
3. $\mathbb{Z}[\sqrt{-5}]/(6)$ có bao nhiêu phần tử khả nghịch?
:::

::: exercise exr:idfn-class-prime-to {level=3}
Cho $\mathfrak{b}$ là một iđêan khác không của $\mathcal{O}_K$. Chứng tỏ rằng mỗi lớp của $\operatorname{Cl}(K)$ chứa một iđêan của $\mathcal{O}_K$ nguyên tố cùng nhau với $\mathfrak{b}$.
:::

::: exercise exr:idfn-minus-14 {level=3}
Làm việc trong $\mathbb{Z}[\sqrt{-14}]$, trong đó $81 = 3^4 = (5 + 2\sqrt{-14})(5 - 2\sqrt{-14})$.

1. Chứng tỏ rằng $3$ và $5 \pm 2\sqrt{-14}$ là bất khả quy. Vậy $81$ có các cách phân tích có độ dài $4$ và $2$.
2. Cho $\mathfrak{p} = (3, 1 + \sqrt{-14})$. Chứng tỏ rằng $\mathfrak{p}^4 = (5 + 2\sqrt{-14})$, và tìm cấp của $[\mathfrak{p}]$.
:::

::: exercise exr:idfn-extension {level=3}
Chứng minh @lem:idfn-extension. Gợi ý: với $x \in \mathfrak{a}\mathcal{O}_L \cap K$ hãy xét $x\mathfrak{a}^{-1}$.
:::

::: exercise exr:idfn-gcd {level=3}
Cho $a, b \in \mathcal{O}_K$, không cùng bằng $0$, và giả sử một lũy thừa nào đó của iđêan $(a, b)$ là iđêan chính. Điều này đúng với mọi $a, b$ khi $\operatorname{Cl}(K)$ hữu hạn.

1. Chứng tỏ rằng có một trường số $L \supseteq K$ và $g, r, s \in \mathcal{O}_L$ sao cho $g$ chia hết $a$ và $b$ trong $\mathcal{O}_L$ và $g = ra + sb$.
2. Chứng tỏ rằng mọi ước chung của $a$ và $b$ trong $\mathcal{O}_L$ chia hết $g$.
3. Tìm $r$ và $s$ với $a = 2$, $b = 1 + \sqrt{-5}$ và $g = \sqrt 2$.
:::

::: exercise exr:idfn-carlitz-converse {level=4 source=carlitz1960}
Giả sử mỗi lớp của $\operatorname{Cl}(K)$ chứa một nguyên tố của $K$.

1. Cho $c \in \operatorname{Cl}(K)$ có cấp hữu hạn $m \geq 3$. Dùng một nguyên tố trong $c$ và một nguyên tố trong $c^{-1}$ để tìm một số nguyên có các cách phân tích có độ dài $2$ và $m$.
2. Cho $\operatorname{Cl}(K)$ có nhiều hơn hai phần tử, tất cả đều có $c^2 = 1$. Tìm một số nguyên có các cách phân tích có độ dài $2$ và $3$.
3. Suy ra với $\operatorname{Cl}(K)$ hữu hạn: nếu $\mathcal{O}_K$ là một miền nửa giai thừa, thì $\operatorname{Cl}(K)$ có nhiều nhất hai phần tử.
4. Tìm một số nguyên hữu tỉ có các cách phân tích có độ dài $2$ và $6$ trong $\mathbb{Z}[\sqrt{-26}]$.
:::

::: exercise exr:idfn-compute {level=2 compute=true}
Viết một chương trình cho các iđêan của các trường bậc hai ảo. Tìm mọi iđêan có chuẩn nhiều nhất $50$ trong vành các số nguyên của $\mathbb{Q}(\sqrt{-23})$ và xếp chúng vào các lớp. Có bao nhiêu lớp, và mỗi lớp có bao nhiêu iđêan? Những số $m \leq 50$ nào là chuẩn của các iđêan, nhưng không phải là chuẩn của các phần tử?
:::

::: exercise exr:idfn-lean {level=2 lean=true}
Chứng minh rằng iđêan $(a)$ của $\mathbb{Z}[i]$ có chuẩn $x^2 + y^2$ với $a = x + yi$. Thư viện có `Ideal.absNorm_span_singleton` cho chuẩn của một iđêan chính và `Algebra.norm_eq_matrix_det` cho chuẩn dưới dạng một định thức trong một cơ sở. Cơ sở $1, i$ được cho sẵn.

```lean
import Mathlib.RingTheory.Ideal.Norm.AbsNorm
import Mathlib.NumberTheory.Zsqrtd.GaussianInt
import Mathlib.RingTheory.DedekindDomain.PID

/-- The basis `1, i` of the Gaussian integers. -/
noncomputable def basisOneI : Module.Basis (Fin 2) ℤ GaussianInt :=
  .ofEquivFun
    { toFun := fun z => ![z.re, z.im]
      invFun := fun v => ⟨v 0, v 1⟩
      map_add' := fun x y => by ext i; fin_cases i <;> simp
      map_smul' := fun c x => by ext i; fin_cases i <;> simp
      left_inv := fun x => by simp
      right_inv := fun v => by ext i; fin_cases i <;> simp }

example (a : GaussianInt) :
    Ideal.absNorm (Ideal.span {a}) = (a.re ^ 2 + a.im ^ 2).natAbs := by
  sorry
```
:::
