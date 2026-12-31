---
title: "Bài tập"
source: content/A18-noncommutative-rings/01-weyl-algebra/exercises.md
source_hash: "3446d626"
translator: agent
reviewed_by: ""
---

::: exercise exr:weya-normal-cube {level=1}
Viết $\partial^3 x$ và $\partial x^3$ theo thứ tự chuẩn trong $A_1(k)$. Kiểm tra cả hai đáp số: tác động mỗi vế lên $x^2$ trong $k[x]$.
:::

::: exercise exr:weya-bracket-square {level=1}
Cho $f \in k[x]$. Dùng @lem:weya-brackets và @eq:weya-leibniz để chỉ ra rằng $[\partial^2, f(x)] = 2 f'(x)\, \partial + f''(x)$ trong $A_1(k)$.
:::

::: exercise exr:weya-euler-falling {level=1}
Cho $E = x \partial$ trong $A_1(k)$. Chỉ ra rằng $E(E - 1) = x^2 \partial^2$. Sau đó dùng @ex:weya-euler-cube để chỉ ra rằng $E(E - 1)(E - 2) = x^3 \partial^3$.
:::

::: exercise exr:weya-bernstein-count {level=1}
Liệt kê các đơn thức $x^a \partial^b$ của $A_2(k)$ nằm trong $B_2$. Kiểm tra rằng có $\binom{6}{4}$ đơn thức như vậy, như @prop:weya-graded khẳng định.
:::

::: exercise exr:weya-dpow-xpow {level=2}
Cho $k$ là một trường bất kỳ. Chỉ ra rằng với mọi số nguyên $a, b \geq 0$, trong $A_1(k)$,

$$ \partial^a x^b = \sum_{j=0}^{\min(a, b)} j! \binom{a}{j} \binom{b}{j}\, x^{b-j} \partial^{a-j} . $$

Dùng đẳng thức đó để viết $\partial^3 x^3$ theo thứ tự chuẩn.
:::

::: exercise exr:weya-kx-module {level=2}
Cho $A_1(k)$ tác động lên $k[x]$ qua ánh xạ $\theta$ của @prop:weya-operators. Chỉ ra rằng $k[x]$ là một $A_1(k)$-môđun đơn khi $k$ có đặc số $0$. Khi $k$ có đặc số $p$, chỉ ra rằng $x^p k[x]$ là một môđun con khác $0$ và khác $k[x]$.
:::

::: exercise exr:weya-fourier {level=2}
Chỉ ra rằng có một tự đẳng cấu $\varphi$ của $A_1(k)$ với $\varphi(x) = \partial$ và $\varphi(\partial) = -x$. Chỉ ra rằng $\varphi$ có cấp $4$ khi đặc số của $k$ khác $2$, và có cấp $2$ khi đặc số bằng $2$.
:::

::: exercise exr:weya-gauge {level=2}
Cho $f \in k[x]$. Chỉ ra rằng có một tự đẳng cấu $\psi_f$ của $A_1(k)$ với $\psi_f(x) = x$ và $\psi_f(\partial) = \partial + f(x)$. Chỉ ra rằng $\psi_g \circ \psi_f = \psi_{f+g}$, và tìm nghịch đảo của $\psi_f$.
:::

::: exercise exr:weya-units {level=2}
Cho $k$ là một trường bất kỳ. Chỉ ra rằng các phần tử khả nghịch của $A_n(k)$ là các hằng số khác không.
:::

::: exercise exr:weya-xp-ideal {level=2}
Cho $k$ có đặc số $p > 0$. Chỉ ra rằng $A_n x_1^p$ là một iđêan hai phía của $A_n(k)$, và rằng nó khác $0$ và khác $A_n(k)$.
:::

::: exercise exr:weya-keller-char-p {level=2}
Cho $k$ là một bao đóng đại số của trường $\mathbb{F}_p$, và cho $f(t) = t + t^p$. Chỉ ra rằng $f'(t) = 1$, nhưng ánh xạ $f \colon k \to k$ không là đơn ánh. Vậy $f$ không có nghịch đảo đa thức. Giải thích vì sao @def:weya-two-conjectures đòi hỏi đặc số $0$.
:::

::: exercise exr:weya-alpoege-compute {level=2 compute=true}
Cho $F$ là ánh xạ của @prop:weya-alpoege-map. Dùng các hàm `Alpoege`, `Jacobian`, `Det3` và `Eval` của `examples/A18/weyl`, hoặc một chương trình bất kỳ có số học hữu tỷ chính xác.

1. Tìm bậc toàn phần của mỗi $F_j$, và kiểm tra rằng $\det J_F = -2$ như một đa thức.
2. Kiểm tra rằng $F$ biến ba điểm của @prop:weya-alpoege-map thành $(-\tfrac14, 0, 0)$.
3. Với `Dual` và `ApplyDer`, tìm các đạo hàm $D_1, D_2, D_3$ của @eq:weya-new-relation cho $F$ này. Kiểm tra rằng $D_i(F_j) = \delta_{ij}$, và rằng $D_i$ tác động lên các hệ số của $D_j$ bằng $D_j$ tác động lên các hệ số của $D_i$.
:::

::: exercise exr:weya-cyclic {level=3}
Cho $M = A_1 / A_1 x$, một $A_1(k)$-môđun trái, và cho $e_b$ là lớp của $\partial^b$.

1. Chỉ ra rằng các phần tử $\partial^b x^a$ lập thành một cơ sở của $A_1(k)$. Dùng phản tự đẳng cấu $\tau$ của @sec:weya-noetherian.
2. Chỉ ra rằng $e_0, e_1, e_2, \dots$ lập thành một cơ sở của $M$, và tìm $\partial e_b$ và $x e_b$.
3. Chỉ ra rằng $M$ là môđun đơn khi $k$ có đặc số $0$.
:::

::: exercise exr:weya-hasse {level=3}
Cho $k$ là một trường bất kỳ. Với $c \geq 0$, cho $\partial^{(c)}$ là ánh xạ tuyến tính của $k[x]$ với $\partial^{(c)}(x^m) = \binom{m}{c} x^{m-c}$, hiểu là $0$ khi $m < c$.

1. Chỉ ra rằng $[\partial^{(c)}, x] = \partial^{(c-1)}$ với $c \geq 1$. Suy ra rằng $\partial^{(c)} \in D_c(k[x])$.
2. Chỉ ra rằng $c!\, \partial^{(c)} = \theta(\partial^c)$.
3. Cho $k$ có đặc số $p$. Chỉ ra rằng $\partial^{(p)}$ không nằm trong $\theta(A_1(k))$.
:::

::: exercise exr:weya-not-fg {level=4}
Cho $k$ có đặc số $p > 0$, cho $S = k[x]$, và cho $q = p^r$ với $r \geq 1$.

1. Với $\varphi \in \operatorname{End}_k(S)$ và $s \in S$, chỉ ra rằng $[\varphi, s^q]$ là kết quả của $q$ lần áp dụng ánh xạ $\psi \mapsto [\psi, s]$ vào $\varphi$.
2. Suy ra rằng mỗi phần tử của $D_m(S)$ với $m < q$ giao hoán với phép nhân với $x^q$.
3. Chỉ ra rằng ánh xạ $\partial^{(q)}$ của @exr:weya-hasse không giao hoán với $x^q$.
4. Chỉ ra rằng $D(S)$ không hữu hạn sinh như một vành, và cũng không hữu hạn sinh như một $k$-đại số.
:::

::: exercise exr:weya-lean {level=2 lean=true}
Trong Mathlib, `Polynomial.derivative` là đạo hàm trên `K[X]`, và `LinearMap.mulLeft K X` là phép nhân với `X`. Chứng minh hệ thức $\partial x - x \partial = 1$ của @eq:weya-product-rule, trước hết trên một đa thức, rồi như một đồng nhất thức của các ánh xạ tuyến tính.

```lean
open Polynomial

example {K : Type*} [CommRing K] (f : K[X]) :
    derivative (X * f) - X * derivative f = f := by
  sorry

example {K : Type*} [CommRing K] :
    (derivative : K[X] →ₗ[K] K[X]) ∘ₗ LinearMap.mulLeft K (X : K[X])
      - LinearMap.mulLeft K (X : K[X]) ∘ₗ derivative = LinearMap.id := by
  sorry
```

Vì sao hệ thức này đúng trên mọi vành giao hoán, trong khi @prop:weya-operators cần đặc số $0$ để có tính đơn ánh?
:::
