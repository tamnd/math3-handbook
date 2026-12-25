---
title: "Bài tập"
source: content/T2-algebraic-number-theory/01-number-fields/exercises.md
source_hash: "51491078"
translator: agent
reviewed_by: ""
---

::: exercise exr:nfld-golden {level=1}
Chứng tỏ rằng $(1 + \sqrt 5)/2$ là một số nguyên đại số còn $(1 + \sqrt 3)/2$ thì không. Cho đa thức tối tiểu của mỗi số.
:::

::: exercise exr:nfld-inverse {level=1}
Tìm nghịch đảo của $1 + \sqrt[3]{2}$ trong cơ sở $1, \sqrt[3]{2}, \sqrt[3]{4}$ của $\mathbb{Q}(\sqrt[3]{2})$.
:::

::: exercise exr:nfld-signature-fourth {level=1}
Viết ra bốn phép nhúng của $\mathbb{Q}(\sqrt[4]{2})$ và tìm ký số của nó.
:::

::: exercise exr:nfld-norm-six {level=1}
Liệt kê mọi số nguyên của $\mathbb{Q}(\sqrt{-2})$ có chuẩn không quá $6$. Vẽ chúng trong mặt phẳng.
:::

::: exercise exr:nfld-minpoly {level=2}
Chứng minh @prop:nfld-minimal-polynomial bằng bổ đề Gauss. Cho $\alpha$ là một nghiệm của một đa thức monic $g \in \mathbb{Z}[x]$, và cho $g = m_\alpha h$ trong $\mathbb{Q}[x]$.

1. Chứng tỏ rằng có các số nguyên dương $c$ và $e$ sao cho $cm_\alpha$ và $eh$ là các đa thức nguyên bản trong $\mathbb{Z}[x]$.
2. Dùng A4, @thm:pring-gauss-lemma, để chứng tỏ rằng $ce = 1$.
:::

::: exercise exr:nfld-square-root {level=2}
Cho $a$ là một số nguyên của một trường số $K$, và cho $u$ là một nghiệm của $x^2 - a$ trong một mở rộng của $K$.

1. Chứng tỏ rằng $u$ là một số nguyên đại số.
2. Tìm đa thức tối tiểu của $u$ với $a = 1 + \sqrt 2$, và ký số của $\mathbb{Q}(u)$.
3. Cho $u \in K$ với $u^2 \in \mathcal{O}_K$. Chứng tỏ rằng $u \in \mathcal{O}_K$. Điều tương tự có đúng với $2u$ thay cho $u^2$ không?
:::

::: exercise exr:nfld-roots-sqrt2-i {level=2}
Tìm mọi căn của đơn vị trong $\mathbb{Q}(\sqrt 2, i)$.
:::

::: exercise exr:nfld-infinitely-many-primes {level=2}
Cho $K$ là một trường số.

1. Chứng tỏ rằng mọi iđêan nguyên tố khác không của $\mathcal{O}_K$ chứa đúng một số nguyên tố.
2. Chứng tỏ rằng $\mathcal{O}_K$ có vô hạn iđêan nguyên tố khác không. Dùng A7, @thm:intx-lying-over.
3. Chứng tỏ rằng mọi iđêan nguyên tố khác không của $\mathcal{O}_K$ là tối đại. Dùng @cor:nfld-ideal-rank.
:::

::: exercise exr:nfld-subring {level=2}
Cho $S$ là một vành con của một trường số $K$ mà hữu hạn sinh như một nhóm abel.

1. Chứng tỏ rằng $S \subseteq \mathcal{O}_K$. Vậy $\mathcal{O}_K$ là vành con lớn nhất của $K$ hữu hạn sinh như một nhóm.
2. Chứng tỏ rằng $\mathbb{Z}[\tfrac12]$ không hữu hạn sinh như một nhóm, mà không dùng phần 1.
:::

::: exercise exr:nfld-denominator {level=2}
Cho $\alpha$ là một phần tử bậc $d$ của một trường số, và cho $cx^d + c_1x^{d-1} + \dots + c_d$ là đa thức nguyên bản trong $\mathbb{Z}[x]$ có nghiệm $\alpha$ và $c > 0$.

1. Chứng tỏ rằng $c\alpha$ là một số nguyên đại số.
2. Cho $m$ là số nguyên dương nhỏ nhất sao cho $m\alpha$ là một số nguyên đại số. Chứng tỏ rằng $m \mid c$ và $c \mid m^d$.
3. Tìm $c$ và $m$ với $\alpha = 1/\sqrt 8$.
:::

::: exercise exr:nfld-roots-of-unity {level=3}
Chứng minh tính hữu hạn trong @prop:nfld-roots-of-unity mà không dùng @thm:nfld-bounded.

1. Chứng tỏ rằng $\varphi(m) \geq \sqrt{m/2}$ với mọi $m \geq 1$. Hãy xét các lũy thừa của số nguyên tố trước.
2. Cho $K$ có bậc $n$. Chứng tỏ rằng mọi căn của đơn vị trong $K$ có cấp không quá $2n^2$, và rằng $w_K \leq 2n^2$.
3. $w_K$ có thể nhận những giá trị nào ở bậc $4$? Cho một trường với mỗi giá trị.
:::

::: exercise exr:nfld-two-cos {level=3}
Cho $\alpha$ là một số nguyên đại số mà mọi liên hợp đều thực và nằm trong $[-2, 2]$. Chứng tỏ rằng mọi liên hợp của $\alpha$ là $2\cos(r\pi)$ với một số hữu tỉ $r$. Gợi ý: hãy xét một nghiệm $\beta$ của $x^2 - \alpha x + 1$. Chứng tỏ cả điều ngược lại.
:::

::: exercise exr:nfld-plastic {level=3}
Cho $f(x) = x^3 - x - 1$.

1. Chứng tỏ rằng $f$ bất khả quy trên $\mathbb{Q}$ và có đúng một nghiệm thực $\rho$, và rằng $\rho > 1$.
2. Chứng tỏ rằng hai nghiệm còn lại nằm bên trong đường tròn đơn vị.
3. Chứng tỏ rằng khoảng cách từ $\rho^k$ đến số nguyên hữu tỉ gần nhất tiến đến $0$ khi $k \to \infty$.
:::

::: exercise exr:nfld-resultant-sum {level=3}
Cho $\alpha$ và $\beta$ là các số nguyên đại số với các đa thức tối tiểu $f$ và $g$. Dùng kết thức của A5, @prop:splf-resultant-sum.

1. Chứng tỏ rằng $\alpha + \beta$ là một nghiệm của một đa thức monic trong $\mathbb{Z}[y]$ có bậc $\deg f \cdot \deg g$. Điều này chứng minh lại rằng tổng của hai số nguyên là một số nguyên.
2. Tìm đa thức này với $\sqrt 2 + \sqrt[3]{2}$.
3. Cho một đa thức như vậy với $\alpha\beta$, dưới dạng một tích trên các nghiệm, và chứng minh rằng các hệ số của nó thuộc $\mathbb{Z}$.
:::

::: exercise exr:nfld-smallest-house {level=4 source=schinzelzassenhaus1965}
Cho $M_n$ là nhà nhỏ nhất lớn hơn $1$ của một số nguyên đại số bậc $n$.

1. Chứng tỏ rằng $M_n$ tồn tại và rằng $M_n \leq 2^{1/n}$.
2. Chứng tỏ rằng $M_1 = 2$ và $M_2 = \sqrt 2$.
3. Schinzel và Zassenhaus phỏng đoán rằng $M_n \geq 1 + c/n$ với một hằng số $c > 0$. Dimitrov đã chứng minh $M_n \geq 2^{1/(4n)}$ với $n > 1$ [@dimitrov2019]. Suy ra rằng $n(M_n - 1)$ nằm giữa hai hằng số dương với $n > 1$.
4. Tính $M_3$, và so sánh nó với $2^{1/3}$.
:::

::: exercise exr:nfld-four-squares {level=4 source=siegel1921}
Một phần tử $\alpha$ của một trường số $K$ là hoàn toàn dương nếu $\sigma(\alpha) > 0$ với mọi phép nhúng thực $\sigma$. Siegel đã chứng minh rằng mọi phần tử hoàn toàn dương của $K$ là một tổng của bốn bình phương các phần tử của $K$.

1. Chứng tỏ rằng một tổng khác không của các bình phương trong $K$ là hoàn toàn dương.
2. Chứng tỏ rằng $2 + \sqrt 2$ là hoàn toàn dương, rằng nó không phải là một tổng các bình phương trong $\mathbb{Z}[\sqrt 2]$, và rằng nó là một tổng của hai bình phương trong $\mathbb{Q}(\sqrt 2)$.
3. Chứng minh định lý Siegel với $K = \mathbb{Q}$ bằng T1, @thm:sqs-four-squares.
4. Đọc định lý với $K = \mathbb{Q}(i)$. Chứng tỏ rằng ở đó mọi phần tử là một tổng của hai bình phương.
:::

::: exercise exr:nfld-compute {level=2 compute=true}
Viết một chương trình cho @alg:nfld-bounded. Tìm mọi số nguyên đại số có bậc không quá $3$ với nhà không quá $3/2$. Có bao nhiêu số ở mỗi bậc, và nhà nào lớn hơn $1$ là nhỏ nhất?
:::

::: exercise exr:nfld-lean {level=2 lean=true}
Vành các số nguyên của `K` là `NumberField.RingOfIntegers K`, được viết là `𝓞 K`. Chứng minh rằng một số nguyên của $\mathbb{Q}$ là một phần tử của $\mathbb{Z}$. Thư viện biết rằng $\mathbb{Z}$ đóng nguyên, dưới tên `IsIntegrallyClosed.isIntegral_iff`.

```lean
import Mathlib.NumberTheory.NumberField.Basic

open NumberField in
example (x : 𝓞 ℚ) : ∃ n : ℤ, (x : ℚ) = n := by
  sorry
```
:::
