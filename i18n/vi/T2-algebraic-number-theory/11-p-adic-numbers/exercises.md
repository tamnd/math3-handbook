---
title: "Bài tập"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/exercises.md
source_hash: "025b19f1"
translator: agent
reviewed_by: ""
---

::: exercise exr:padl-digits {level=1}
Tìm các chữ số của $\frac72$ trong $\mathbb{Q}_5$.
:::

::: exercise exr:padl-sizes {level=1}
Tính $\lvert 50 \rvert_5$ và $\bigl\lvert \frac{3}{50} \bigr\rvert_5$.
:::

::: exercise exr:padl-squares-seven {level=1}
Những số nào trong các số $2$, $3$ và $5$ là bình phương trong $\mathbb{Q}_7$?
:::

::: exercise exr:padl-geometric {level=1}
Tìm tổng $\sum_{n \geq 0} 7^n$ trong $\mathbb{Q}_7$ và các chữ số của nó.
:::

::: exercise exr:padl-seventeen {level=2}
Chứng tỏ rằng $x^2 \equiv 17 \pmod{2^k}$ có đúng bốn nghiệm modulo $2^k$ với mọi $k \geq 3$.
:::

::: exercise exr:padl-factorials {level=2}
Chứng tỏ rằng $\sum_{n \geq 0} n \cdot n! = -1$ trong mọi $\mathbb{Q}_p$.
:::

::: exercise exr:padl-product {level=2}
Chứng minh @prop:padl-product.
:::

::: exercise exr:padl-squares {level=2}
Chứng minh @prop:padl-squares.
:::

::: exercise exr:padl-circle {level=2}
Chứng tỏ rằng $x^2 + y^2 = 3$ không có nghiệm trong $\mathbb{Q}_3$.
:::

::: exercise exr:padl-not-isomorphic {level=2}
Cho $p \neq q$ là các số nguyên tố. Chứng tỏ rằng các trường $\mathbb{Q}_p$ và $\mathbb{Q}_q$ không đẳng cấu. Gợi ý: tìm một số nguyên là bình phương chỉ trong một trong hai trường.
:::

::: exercise exr:padl-periodic {level=3}
Chứng minh @prop:padl-periodic.
:::

::: exercise exr:padl-equivalent {level=3}
Chứng minh rằng phần 3 của @prop:padl-equivalent kéo theo phần 1.
:::

::: exercise exr:padl-quadratic-extensions {level=3}
$\mathbb{Q}_p$ có bao nhiêu mở rộng bậc hai, sai khác đẳng cấu trên $\mathbb{Q}_p$?
:::

::: exercise exr:padl-density {level=3}
Cho $S$ là một tập hữu hạn các số nguyên tố. Chứng tỏ rằng $\mathbb{Z}$ trù mật trong $\prod_{p \in S}\mathbb{Z}_p$, và $\mathbb{Q}$ trù mật trong $\mathbb{R} \times \prod_{p \in S}\mathbb{Q}_p$. Ở đây $x$ thay cho $(x, \dots, x)$.
:::

::: exercise exr:padl-exponential {level=3}
Chứng tỏ rằng chuỗi $\sum x^n/n!$ hội tụ trong $\mathbb{Q}_p$ khi và chỉ khi $\lvert x \rvert_p < p^{-1/(p - 1)}$.
:::

::: exercise exr:padl-skolem {level=4 source=skolem1934a}
Cho $u_0, u_1, \dots$ là các số nguyên với $u_{m + d} = c_1u_{m + d - 1} + \dots + c_du_m$ với mọi $m \geq 0$, trong đó $c_1, \dots, c_d$ là các số nguyên và $c_d \neq 0$. Chứng tỏ rằng tập hợp mọi $m$ với $u_m = 0$ là hợp của một tập hữu hạn và hữu hạn tập $\{r, r + M, r + 2M, \dots\}$. Phương pháp này là của Skolem [@skolem1934a]. Gợi ý: viết $u_m = wA^mz$ với một ma trận $A$, và chọn $M$ sao cho $A^M$ là ma trận đơn vị modulo $p$.
:::

::: exercise exr:padl-compute {level=2 compute=true}
Tính $100$ chữ số đầu của nghiệm của $x^2 = 2$ trong $\mathbb{Z}_7$ đồng dư với $3$. Mỗi chữ số xuất hiện bao nhiêu lần?
:::

::: exercise exr:padl-lean {level=2 lean=true}
Chứng minh bất đẳng thức tam giác mạnh cho các số hữu tỉ từ các sự kiện về $v_p$. Trong Mathlib, giá trị tuyệt đối $p$-adic là `padicNorm`, và `padicValRat.min_le_padicValRat_add` nói rằng $v_p(x + y) \geq \min(v_p(x), v_p(y))$ nếu $x + y \neq 0$.

```lean
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.NumberTheory.Padics.PadicNorm

example (p : ℕ) [Fact p.Prime] (x y : ℚ) :
    padicNorm p (x + y) ≤ max (padicNorm p x) (padicNorm p y) := by
  sorry
```
:::
