---
title: "Bài tập"
source: content/T8-diophantine-approximation/07-siegels-lemma/exercises.md
source_hash: "ba25c025"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsie-exponents-four {level=1}
Tính năm số mũ của @sec:dsie-opening với $n = 4$. Những giá trị nào của $s$ cho giá trị nhỏ nhất của Siegel?
:::

::: exercise exr:dsie-one-equation {level=1}
Tìm một cơ sở của dàn các nghiệm nguyên của $3x + 5y + 7z = 0$, và kiểm tra @eq:dsie-covolume cho nó.
:::

::: exercise exr:dsie-index-two-terms {level=1}
Tính chỉ số của $x^2y + xy^3$ tại $(0, 0)$ với các trọng số $\frac12$ và $\frac14$, tức là với $d = (2, 4)$.
:::

::: exercise exr:dsie-liouville-constant {level=1}
Tính hằng số $c(\alpha)$ của @eq:dsie-liouville với $\alpha = \sqrt[3]{2}$. So sánh nó với $q^3\lvert\alpha - p/q\rvert$ cho $\frac11$ và $\frac54$.
:::

::: exercise exr:dsie-cross-product {level=2}
Cho $(a, b, c) \neq 0$ là các số nguyên với ước chung lớn nhất $g$. Dùng tích có hướng, chứng tỏ rằng các nghiệm nguyên của $ax + by + cz = 0$ lập thành một dàn có đối thể tích $\sqrt{a^2 + b^2 + c^2}/g$.
:::

::: exercise exr:dsie-index-power {level=2}
Chứng tỏ rằng $\operatorname{ind}(P^r) = r\operatorname{ind}P$. Tính chỉ số của $(x^3 - y^2)^5$ tại $(0, 0)$ với $d = (3, 2)$ và với $d = (1, 1)$.
:::

::: exercise exr:dsie-index-derivative {level=2}
Cho $P = 2x^3 + 2 - 3x^2y$, $\alpha = \sqrt[3]{2}$ và $d = (2, 1)$. Tính chỉ số của $P$ và của $\partial_{10}P$ tại $(\alpha, \alpha)$. Ở đây, dấu bằng có xảy ra trong quy tắc 3 của @prop:dsie-index-rules không?
:::

::: exercise exr:dsie-degree-five {level=2}
Cho $\alpha = \sqrt[5]{2}$, $\delta = \frac15$ và $m = 10$. Tính $k$, số ẩn và số phương trình trong @prop:dsie-thue-polynomial, và số mũ trong bổ đề Siegel.
:::

::: exercise exr:dsie-determinant-family {level=2}
Tính định thức $W$ cho các đa thức của @eq:dsie-two-parameters. Với những phân số $p_1/q_1$ nào thì $P$ và $\partial_{10}P$ có thể cùng triệt tiêu tại một điểm $(p_1/q_1, y)$?
:::

::: exercise exr:dsie-gap-five-halves {level=2}
Cho $\tau = \frac52$. Chứng tỏ rằng hai nghiệm khác nhau với $q \leq q'$ thỏa mãn $q' > \frac12q^{3/2}$. Có nhiều nhất bao nhiêu nghiệm có mẫu số nằm giữa $10$ và $10^6$?
:::

::: exercise exr:dsie-cubic {level=2}
Cho $m \neq 0$ là một số nguyên. Từ @thm:dsie-thue, suy ra rằng $x^3 - 2y^3 = m$ chỉ có hữu hạn nghiệm nguyên.
:::

::: exercise exr:dsie-degree-two {level=2}
Chứng tỏ rằng @thm:dsie-thue với $n = 2$ suy ra từ cận Liouville. Sau đó, cho $\alpha$ là số hữu tỉ. Bước nào của chứng minh thất bại, và những số mũ nào cho hữu hạn nghiệm?
:::

::: exercise exr:dsie-quadratic {level=2}
Chứng tỏ rằng $\lvert\sqrt2 - p/q\rvert > 1/((2\sqrt2 + 1)q^2)$ với mọi số nguyên $p$ và $q \geq 1$. So sánh hằng số này với $c(\sqrt2)$. Vì sao không thể làm cho số mũ $2$ nhỏ hơn?
:::

::: exercise exr:dsie-siegel-thue {level=2}
Chứng tỏ rằng số mũ của Siegel trong @sec:dsie-opening bằng số mũ của Thue với $3 \leq n \leq 6$ và nhỏ hơn với $n \geq 7$.
:::

::: exercise exr:dsie-quadratic-siegel {level=3}
Cho $K$ là một trường bậc hai thực với biệt thức $d_K$. Cho $1 \leq M < N$, $A \geq 1$, và cho các $a_{ij} \in \mathcal{O}_K$ có $\operatorname{house}(a_{ij}) \leq A$. Chứng tỏ rằng hệ $\sum_ja_{ij}x_j = 0$ với $1 \leq i \leq M$ có một nghiệm $x \in \mathcal{O}_K^N$, $x \neq 0$, với
$$ \operatorname{house}(x_j) \leq d_K^{N/(4(N-M))}(2NA)^{M/(N-M)} . $$
:::

::: exercise exr:dsie-loglog {level=3}
Cho $\alpha$ là số thực và $\tau > 2$. Chứng tỏ rằng có các số $c_1$ và $c_2$, chỉ phụ thuộc vào $\tau$, sao cho với $N \geq 4$, nhiều nhất $c_1 + c_2\log\log N$ nghiệm của @eq:dsie-tau có $q \leq N$.
:::

::: exercise exr:dsie-siegel-exponent {level=4}
Cho $1 \leq s < n$. Lấy $P = \sum_{h \leq s}P_h(x)y^h$ với $(x - \alpha)^m \mid P(x, \alpha)$. Giả sử có một đạo hàm $\partial_{j0}P$ với $j \leq s + \theta m$ không triệt tiêu tại $(p_1/q_1, p_2/q_2)$. Ở đây, $\theta$ không phụ thuộc vào $m$ và $p_2/q_2$, và $\theta \to 0$ khi $q_1 \to \infty$. Siegel chứng minh điều này bằng một định thức cỡ $s + 1$. Chứng tỏ rằng khi đó @eq:dsie-tau có hữu hạn nghiệm với $\tau > \frac n{s+1} + s$.
:::

::: exercise exr:dsie-lean {level=2 lean=true}
Định nghĩa chỉ số tại $(0, 0)$ trong Lean, và chứng minh rằng một đơn thức $cx^ay^b$ với $c \neq 0$ có chỉ số $\frac a{d_1} + \frac b{d_2}$.

```lean
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Order.WithBot

open MvPolynomial

noncomputable def ind (d₁ d₂ : ℚ) (P : MvPolynomial (Fin 2) ℚ) : WithTop ℚ :=
  P.support.inf fun s => ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ)

example (d₁ d₂ c : ℚ) (hc : c ≠ 0) (s : Fin 2 →₀ ℕ) :
    ind d₁ d₂ (monomial s c) = ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ) := by
  sorry
```
:::
