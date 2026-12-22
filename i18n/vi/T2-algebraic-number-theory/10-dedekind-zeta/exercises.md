---
title: "Bài tập"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/exercises.md
source_hash: "02232d66"
translator: agent
reviewed_by: ""
---

::: exercise exr:dzet-gauss-ten {level=1}
Viết mười hệ số đầu tiên của $\zeta_K(s)$ với $K = \mathbb{Q}(i)$, và nêu một iđêan cho mỗi chuẩn xuất hiện.
:::

::: exercise exr:dzet-eisenstein {level=1}
Tính thặng dư của $\zeta_K(s)$ tại $s = 1$ với $K = \mathbb{Q}(\sqrt{-3})$.
:::

::: exercise exr:dzet-minus-seven {level=1}
Tính $h(-7)$ từ @thm:dzet-finite-formula.
:::

::: exercise exr:dzet-euler-five {level=1}
Tìm nhân tử của $\zeta_K(s)$ tại $p = 5$ với $K = \mathbb{Q}(\sqrt[3]2)$. Sau đó tìm các nhân tử tại $2$ và tại $7$.
:::

::: exercise exr:dzet-half-plane {level=2}
Chứng minh @prop:dzet-half-plane.

1. Cho $\sigma = \operatorname{Re} s > 0$. Chứng tỏ rằng $\lvert m^{-s} - (m+1)^{-s}\rvert \leq \lvert s\rvert\int_m^{m+1}x^{-\sigma-1}\,dx$.
2. Viết $\sum_{m=M+1}^{N}a_mm^{-s}$ theo các số $A(m)$, tìm một cận cho nó với $\sigma > b$, và chứng minh phần 1.
3. Áp dụng phần 1 cho các hệ số $a_mm^{-s_0}$ để chứng minh phần 2.
:::

::: exercise exr:dzet-euler {level=2}
Chứng minh @prop:dzet-euler. So sánh tích theo các iđêan nguyên tố có chuẩn nhiều nhất là $X$ với tổng theo các iđêan có chuẩn nhiều nhất là $X$.
:::

::: exercise exr:dzet-minus-163 {level=2}
Cho $K = \mathbb{Q}(\sqrt{-163})$. Mọi số nguyên tố $p < 41$ quán tính trong $K$, và $h_K = 1$. Viết mười hai số hạng đầu tiên của chuỗi $L(1, \chi_{-163})$, và tìm tổng của nó. Vì sao thặng dư của $\zeta_K$ nhỏ như vậy?
:::

::: exercise exr:dzet-quadratic {level=2}
Cho $K$ là một trường bậc hai có biệt thức $d$. Chứng minh rằng $\zeta_K(s) = \zeta(s)L(s, \chi_d)$ với $\operatorname{Re} s > 1$.
:::

::: exercise exr:dzet-disc {level=2}
Cho $N(t)$ là số các điểm của $\mathbb{Z}^2$ trong đĩa $x^2 + y^2 \leq t^2$. Chứng tỏ rằng $\lvert N(t) - \pi t^2\rvert \leq 7t$ với $t \geq 1$. Đặt một hình vuông đơn vị có tâm tại mỗi điểm.
:::

::: exercise exr:dzet-zeta-eight {level=2}
Những số nguyên tố nào phân rã hoàn toàn trong $\mathbb{Q}(\zeta_8)$? Cho năm số nhỏ nhất và mật độ. Chứng tỏ rằng mỗi số nguyên tố lẻ khác phân rã trong đúng một trong các trường $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt{-2})$.
:::

::: exercise exr:dzet-half-sum {level=3}
Chứng minh @eq:dzet-half-sum với một biệt thức cơ bản $d < -4$. Với $d$ lẻ, viết tổng của mọi $a\chi_d(a)$ theo hai cách, với các cặp $a$, $\lvert d\rvert - a$ và với các cặp $2a$, $\lvert d\rvert - 2a$. Với $d$ chẵn, trước hết chứng tỏ rằng $\chi_d(a + \lvert d\rvert/2) = -\chi_d(a)$ với $a$ lẻ.
:::

::: exercise exr:dzet-residues {level=3}
Cho $p > 3$ là một số nguyên tố với $p \equiv 3 \pmod 4$. Chứng tỏ rằng giữa $0$ và $p/2$ có nhiều thặng dư bậc hai hơn phi thặng dư bậc hai. Chứng tỏ rằng hiệu chia hết cho $3$ nếu $p \equiv 3 \pmod 8$.
:::

::: exercise exr:dzet-bauer {level=3}
Chứng minh @cor:dzet-bauer. Trước hết chứng tỏ rằng một số nguyên tố phân rã hoàn toàn trong trường hợp thành $KL$ khi và chỉ khi nó phân rã hoàn toàn trong $K$ và trong $L$.
:::

::: exercise exr:dzet-no-root {level=3}
Cho $f \in \mathbb{Z}[x]$ là một đa thức monic bất khả quy có bậc ít nhất là $2$. Chứng tỏ rằng với vô hạn số nguyên tố $p$, đa thức $f$ không có nghiệm modulo $p$. Dùng @lem:dzet-degree-one và các số nguyên tố phân rã hoàn toàn.
:::

::: exercise exr:dzet-cube-coefficients {level=3}
Cho $a_m$ là số các iđêan có chuẩn $m$ trong $\mathbb{Z}[\sqrt[3]2]$. Tìm $a_{p^k}$ với mọi số nguyên tố $p$ và $k \geq 0$. Sau đó tính $a_1, \dots, a_{12}$ và $a_{775}$, và kiểm tra $I_K(10) = 9$.
:::

::: exercise exr:dzet-perlis {level=4 source=perlis1977}
Cho $\alpha = \sqrt[8]3$ và $\beta = \sqrt[8]{48} = \sqrt2\,\alpha$ là các số thực dương, và cho $K = \mathbb{Q}(\alpha)$ và $L = \mathbb{Q}(\beta)$.

1. Chứng tỏ rằng $16$ là một lũy thừa bậc tám modulo mọi số nguyên tố lẻ. Suy ra rằng các nguyên tố trên $p$ trong $K$ và trong $L$ có cùng các bậc thặng dư với $p \nmid 6$.
2. Chứng tỏ rằng $K$ và $L$ có một nguyên tố trên $3$ và một nguyên tố trên $2$, tất cả đều có bậc thặng dư $1$. Với $2$ và $L$, cho $b = \sqrt[4]3$, $M = \mathbb{Q}(b)$ và $\pi = b - 1$, và chứng tỏ rằng $L = M(\sqrt u)$ với $u = 2b/\pi^4 \equiv 1 + \pi \pmod{\pi^2}$.
3. Chứng tỏ rằng $\zeta_K = \zeta_L$ và rằng $K$ và $L$ không đẳng cấu.
:::

::: exercise exr:dzet-compute-hr {level=2 compute=true}
Viết một chương trình tìm $I_K(10^5)$ và từ đó tìm một xấp xỉ của $h_KR_K$, cho các trường của các nghiệm của $x^3 - 2$, $x^3 - x - 1$, $x^3 + x^2 - 2x - 1$ và $x^3 - x^2 - 3x - 3$. Biệt thức của chúng là $-108$, $-23$, $49$ và $-300$, và lần nào $\mathbb{Z}[a]$ cũng là vành các số nguyên. Trường cuối cùng là $\mathbb{Q}(\sqrt[3]{10})$ của @ex:nrmd-cube-root-10. So sánh với các số điều chỉnh của Chương 7.
:::

::: exercise exr:dzet-lean {level=2 lean=true}
Trong Mathlib, định lý `riemannZeta_residue_one` nói rằng $(s - 1)\zeta(s) \to 1$ khi $s \to 1$. Vậy thặng dư của $\zeta(s)$ tại $1$ là $1$. Dùng nó để chứng tỏ trong Lean rằng $\zeta(s)^2$ có một cực điểm cấp $2$ ở đó.

```lean
import Mathlib.NumberTheory.LSeries.RiemannZeta

open Filter Topology in
example : Tendsto (fun s : ℂ => (s - 1) ^ 2 * riemannZeta s ^ 2)
    (𝓝[≠] 1) (𝓝 1) := by
  sorry
```
:::
