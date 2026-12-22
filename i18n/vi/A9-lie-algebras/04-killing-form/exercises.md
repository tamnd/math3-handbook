---
title: "Bài tập"
source: content/A9-lie-algebras/04-killing-form/exercises.md
source_hash: "1cfa4586"
translator: agent
reviewed_by: ""
---

::: exercise exr:kill-b2 {level=1}
Viết các ma trận của $\operatorname{ad} E_{11}$, $\operatorname{ad} E_{22}$ và $\operatorname{ad} E_{12}$ trên $\mathfrak{b}_2$ trong cơ sở $E_{11}$, $E_{22}$, $E_{12}$. Tính $\kappa$ từ chúng, và so sánh với @ex:kill-b2. Có phải $\operatorname{rad} \kappa = \operatorname{Rad} \mathfrak{b}_2$ không?
:::

::: exercise exr:kill-heisenberg {level=1}
1. Chứng minh rằng $\kappa = 0$ trên mọi đại số Lie lũy linh, chẳng hạn $\mathfrak{n}_3$.
2. Cho $L$ có cơ sở $t, u, v$ trên $\mathbb{C}$ với $[t, u] = u$, $[t, v] = iv$ và $[u, v] = 0$. Chứng minh rằng $\kappa = 0$, nhưng $L$ không lũy linh.
:::

::: exercise exr:kill-so3 {level=1}
Cho $L = k^3$ với móc là tích có hướng. Đây là $\mathfrak{so}_3$ khi đặc số của $k$ khác $2$. Dùng $u \times (v \times w) = v(u \cdot w) - w(u \cdot v)$ để chứng minh rằng $\kappa(u, v) = -2\, u \cdot v$. Tìm định thức trong cơ sở $e_1, e_2, e_3$.
:::

::: exercise exr:kill-invariant {level=2}
Cho $k$ có đặc số $0$, và cho $(\ ,\ )$ là một dạng song tuyến bất biến bất kỳ trên $\mathfrak{sl}_2$. Chứng minh rằng nó là $c\kappa$ với $c = \tfrac14(e, f)$. Vậy nó đối xứng. Tìm $c$ cho dạng vết của $k^2$.
:::

::: exercise exr:kill-perp {level=2}
Cho $(\ ,\ )$ là một dạng song tuyến bất biến, đối xứng và không suy biến trên $L$.

1. Chứng minh rằng $[L, L]^{\perp} = Z(L)$. Kiểm tra điều này cho $\operatorname{tr}(xy)$ trên $\mathfrak{gl}_n$ trong đặc số $0$.
2. Cho $U$ là không gian sinh bởi $h$ và $e$ trong $\mathfrak{sl}_2$ trên $\mathbb{C}$. Tìm $U^{\perp}$ đối với $\kappa$. Nó có phải là một iđêan không?
:::

::: exercise exr:kill-sl-n {level=2}
Đây là một chứng minh thứ hai cho phần 2 của @prop:kill-sl-n, trên $\mathbb{C}$.

1. Với một ma trận chéo $x \in \mathfrak{sl}_n$, tìm các trị riêng của $\operatorname{ad} x$, và chứng minh rằng $\kappa(x, x) = 2n\operatorname{tr}(x^2)$.
2. Chứng minh điều này với mọi $x \in \mathfrak{sl}_n$ có $n$ trị riêng phân biệt, rồi với mọi $x$. Suy ra mệnh đề.
:::

::: exercise exr:kill-gl-n {level=2}
Tìm căn của $\kappa$ trên $\mathfrak{gl}_n$ trên một trường có đặc số $0$, có đặc số lẻ $p$, và có đặc số $2$. Khi nào thì $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$?
:::

::: exercise exr:kill-real-forms {level=2}
1. Chứng minh rằng $\kappa$ trên $\mathfrak{sl}_n(\mathbb{R})$, $n \ge 2$, có ký số $(\tfrac12n(n + 1) - 1, \tfrac12n(n - 1))$.
2. Cho một chứng minh thứ hai rằng $\mathfrak{sl}_2(\mathbb{R}) \not\cong \mathfrak{so}_3$: chỉ một trong hai có một đại số con có số chiều $2$.
:::

::: exercise exr:kill-affine {level=2}
Cho $k \subseteq \mathbb{C}$. Cho $L$ là đại số các ma trận $3 \times 3$ với một khối $a \in \mathfrak{sl}_2$ ở góc trên bên trái, một cột $v \in k^2$ ở các vị trí $(1, 3)$ và $(2, 3)$, và các số không ở những chỗ khác. Chứng minh rằng $\kappa(x, y) = 5\operatorname{tr}(ab)$ khi $x$ và $y$ có các khối $a$ và $b$. Chứng minh rằng $\operatorname{rad} \kappa = \operatorname{Rad} L$ có số chiều $2$, và rằng $[L, L] = L$.
:::

::: exercise exr:kill-compute-sl3 {level=2 compute=true}
Dùng các hàm Go `StructureConstants` và `Gram` để tìm ma trận của $\kappa$ trên $\mathfrak{sl}_3$ trong cơ sở của @ex:kill-sl3. Kiểm tra rằng nó là $6\operatorname{tr}(xy)$, với định thức $-5038848$. Hạng của nó modulo $2$, $3$ và $5$ là bao nhiêu?
:::

::: exercise exr:kill-lean {level=2 lean=true}
Trong Mathlib, `killingForm K L` là $\kappa$, và `LieAlgebra.derivedSeries K L 1` là $[L, L]$. Chứng minh @cor:kill-solvable-killing bằng `LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero`.

```lean
import Mathlib

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L]
    (h : ∀ x : L, ∀ y ∈ LieAlgebra.derivedSeries K L 1, killingForm K L x y = 0) :
    LieAlgebra.IsSolvable L := by
  sorry
```
:::

::: exercise exr:kill-char-two {level=3}
Cho $K$ là một trường có đặc số $2$. Khi đó $\kappa = 0$ trên $\mathfrak{sl}_3$. Chứng minh rằng $\mathfrak{sl}_3$ là nửa đơn. Gợi ý: cho $x \neq 0$ nằm trong một iđêan abel. Chứng minh rằng $[x^2, y] = 0$ với mọi $y$, rồi rằng $x^2 = 0$, và đưa $x$ về $E_{12}$ bằng một phép liên hợp.
:::

::: exercise exr:kill-trace-lemma {level=3}
1. Chứng minh @lem:kill-trace-lemma với $y = \operatorname{diag}(\overline{a_1}, \dots, \overline{a_m})$ ở chỗ của $\operatorname{diag}(f(a_1), \dots, f(a_m))$.
2. Chứng minh rằng bổ đề cũng đúng cho một không gian vectơ $V$ trên một trường con $k$ của $\mathbb{C}$.
:::

::: exercise exr:kill-simple-ideals {level=3}
Cho $L$ nửa đơn trên $k \subseteq \mathbb{C}$, và cho $S$ là tổng của mọi iđêan đơn của $L$. Cho một chứng minh thứ hai của @thm:kill-simple-ideals: chứng minh rằng $S^{\perp} = 0$, và rằng tổng của các iđêan đơn là trực tiếp.
:::

::: exercise exr:kill-classical {level=3}
Đây là một cách thứ hai để có các hằng số của @prop:kill-classical, trên $\mathbb{C}$.

1. Trong $\mathfrak{so}_n$, $n \ge 3$, cho $M_{ab} = E_{ba} - E_{ab}$. Chứng minh rằng $\kappa(M_{12}, M_{12}) = -2(n - 2)$. Chứng minh rằng $\kappa(M_{ab}, M_{cd}) = 0$ với $\{a, b\} \neq \{c, d\}$, bằng phép liên hợp với một ma trận chéo gồm các dấu. Suy ra phần 1.
2. Trong $\mathfrak{sp}_{2n}$ cho $x = \operatorname{diag}(t_1, \dots, t_n, -t_1, \dots, -t_n)$. Tìm $\kappa(x, x)$ từ các trị riêng của $\operatorname{ad} x$.
:::

::: exercise exr:kill-derivations-inner {level=3}
Cho $L$ nửa đơn trên $k \subseteq \mathbb{C}$.

1. Cho $D \in \operatorname{Der} L$. Chứng minh rằng một $d \in L$ nào đó có $\kappa(d, x) = \operatorname{tr}(D \operatorname{ad} x)$ với mọi $x$. Đặt $E = D - \operatorname{ad} d$, và chứng minh rằng $\kappa(Ex, y) = 0$ với mọi $x$ và $y$. Vậy $D = \operatorname{ad} d$.
2. Cho $L$ là một iđêan của một đại số Lie $M$, và cho $C$ là tập các $m \in M$ với $[m, L] = 0$. Chứng minh rằng $M = L \oplus C$.
:::

::: exercise exr:kill-char-poly {level=4 source=killing1888}
Cho $L$ có số chiều $d$ trên $\mathbb{C}$, và viết $\det(T - \operatorname{ad} x) = \sum_i c_i(x)T^{d - i}$. Một đa thức $P$ trên $L$ là bất biến khi $\frac{d}{ds}P(x + s[y, x])$ bằng $0$ tại $s = 0$ với mọi $x, y \in L$.

1. Chứng minh rằng mọi $c_i$ là bất biến, và rằng $c_2(x) = -\tfrac12\kappa(x, x)$ khi $L = [L, L]$.
2. Trên $\mathfrak{sl}_3$ cho $\det(T - x) = T^3 + pT - q$. Chứng minh rằng $c_2 = 6p$, $c_4 = 9p^2$ và $c_6 = 4p^3 + 27q^2$. Chứng minh rằng $c_2$ và $c_6$ độc lập đại số.
:::

::: exercise exr:kill-cartan-thesis {level=4 source=cartan1894}
Cho $L \neq 0$ là một đại số Lie trên một trường bất kỳ, với $\kappa$ không suy biến.

1. Chứng minh rằng $I \cap I^{\perp}$ là một iđêan abel với mọi iđêan $I$ của $L$, và do đó nó bằng $0$.
2. Chứng minh định lý của Cartan rằng $L$ là tổng trực tiếp của các iđêan đơn.
3. So sánh với Mục 4.6. Bước nào ở đó cần đặc số $0$?
:::
