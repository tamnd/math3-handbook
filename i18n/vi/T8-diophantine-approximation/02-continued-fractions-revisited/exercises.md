---
title: "Bài tập"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/exercises.md
source_hash: "ff8f0653"
translator: agent
reviewed_by: ""
---

::: exercise exr:dcfr-matrix-product {level=1}
Viết $[2; 3, 4]$ dưới dạng một tích của ba ma trận. Đọc giá trị của nó và phân số hội tụ ngay trước nó từ tích này.
:::

::: exercise exr:dcfr-root-three {level=1}
Tính hằng số xấp xỉ của $\sqrt3$.
:::

::: exercise exr:dcfr-neighbors {level=1}
Tìm ba bộ ba kề của $(1, 5, 13)$ trong cây các bộ ba Markov.
:::

::: exercise exr:dcfr-seven-points {level=1}
Tìm độ dài của các cung với $\xi = \sqrt2 - 1$ và $N = 7$, và số lần mỗi độ dài xuất hiện.
:::

::: exercise exr:dcfr-hurwitz {level=2}
Đặt $S_n = x_{n+1} + q_{n-1}/q_n$. Chứng tỏ rằng trong ba số liên tiếp $S_{n-1}, S_n, S_{n+1}$ với $n \geq 1$, ít nhất một số lớn hơn $\sqrt5$. Từ đó suy ra lần nữa rằng $1/k(\xi) \geq \sqrt5$.
:::

::: exercise exr:dcfr-negative {level=2}
Chứng tỏ rằng $\xi$ và $-\xi$ tương đương, và tìm các thương riêng của $-\xi$ từ các thương riêng của $\xi$.
:::

::: exercise exr:dcfr-root-thirteen {level=2}
Chứng tỏ rằng phổ Lagrange chứa $\sqrt{13}$.
:::

::: exercise exr:dcfr-coprime {level=2}
Chứng tỏ rằng hai phần tử của một bộ ba Markov không có ước chung nào lớn hơn $1$.
:::

::: exercise exr:dcfr-edges {level=2}
Cho $F_n$ là các số Fibonacci, và cho $P_0 = 0$, $P_1 = 1$, $P_{n+1} = 2P_n + P_{n-1}$. Chứng tỏ rằng $(1, F_{2n-1}, F_{2n+1})$ và $(2, P_{2n-1}, P_{2n+1})$ là các bộ ba Markov với $n \geq 1$, không kể thứ tự.
:::

::: exercise exr:dcfr-first-integral {level=2}
Tính $A_1$ và $A_2$ trong @eq:dcfr-integrals. Từ $A_2$, suy ra rằng $\frac{19}{7} < e < 2.7265$.
:::

::: exercise exr:dcfr-square {level=2}
Cho $\xi^2$ vô tỉ. Chứng tỏ rằng $\mu(\xi) \leq 2\mu(\xi^2)$.
:::

::: exercise exr:dcfr-moebius {level=2}
Cho $\xi$ vô tỉ, và cho $a, b, c, d$ là các số nguyên với $ad - bc \neq 0$. Chứng tỏ rằng $\frac{a\xi+b}{c\xi+d}$ có cùng số mũ vô tỉ với $\xi$.
:::

::: exercise exr:dcfr-e-quotient {level=2}
Chứng tỏ rằng $\frac{e+1}{e-1} = [2; 6, 10, 14, \dots]$. Trước hết, suy ra $A_{n+1} = (4n+2)A_n + A_{n-1}$ từ @eq:dcfr-e-recurrences.
:::

::: exercise exr:dcfr-third {level=3}
Chứng tỏ rằng phần tử thứ ba của phổ Lagrange là $\sqrt{221}/5$, và rằng nó chỉ ứng với các số tương đương với $[\overline{2; 2, 1, 1}]$.
:::

::: exercise exr:dcfr-uncountable {level=3}
Chứng tỏ rằng có một tập không đếm được các số có hằng số xấp xỉ $\frac13$. Hãy ngăn cách các khối $2, 2$ bằng những dãy số $1$ ngày càng dài.
:::

::: exercise exr:dcfr-prime-power {level=4 source=zhang2007}
Cho $m = p^n$ là một số Markov với $p$ nguyên tố và $n \geq 1$. Chứng tỏ rằng $m$ là phần tử lớn nhất của đúng một bộ ba Markov. Với hai bộ ba $(a, b, m)$ và $(a', b', m)$, hãy xét $(ab')^2 - (a'b)^2$ và $(aa')^2 - (bb')^2$ theo môđun $m^2$.
:::

::: exercise exr:dcfr-table {level=2 compute=true}
Lập bảng $1/k(\sqrt d)$ với các số $d \leq 50$ không chính phương bằng @prop:dcfr-period. Dự đoán một công thức và chứng minh nó.
:::

::: exercise exr:dcfr-lean {level=2 lean=true}
Chứng minh trong Lean bước xuống thang của cây các bộ ba Markov.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

example (x y z : ℤ) (hx : 0 < x) (hxy : x < y) (hyz : y < z)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 3 * x * y * z) :
    x ^ 2 + y ^ 2 + (3 * x * y - z) ^ 2 = 3 * x * y * (3 * x * y - z) ∧
      0 < 3 * x * y - z ∧ 3 * x * y - z < y := by
  sorry
```
:::
