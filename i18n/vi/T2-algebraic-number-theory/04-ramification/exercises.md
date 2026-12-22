---
title: "Bài tập"
source: content/T2-algebraic-number-theory/04-ramification/exercises.md
source_hash: "04735884"
translator: agent
reviewed_by: ""
---

::: exercise exr:ramk-sqrt-5 {level=1}
Tìm các nguyên tố của $\mathbb{Z}[\sqrt{-5}]$ trên $2$, $3$ và $5$ bằng @thm:ramk-kummer-dedekind. Cho biết $e$ và $f$ của mỗi nguyên tố.
:::

::: exercise exr:ramk-sqrt-10 {level=1}
Phân tích $(7)$ và $(13)$ trong vành các số nguyên của $\mathbb{Q}(\sqrt{10})$. Các nhân tử của $(13)$ có là iđêan chính không?
:::

::: exercise exr:ramk-zeta-7 {level=1}
Chứng tỏ rằng $2$ có bậc thặng dư $3$ trong $\mathbb{Q}(\zeta_7)$, bằng @thm:ramk-cyclotomic và cũng bằng cách phân tích $\Phi_7(x)$ modulo $2$.
:::

::: exercise exr:ramk-sqrt-23 {level=1}
Những số nguyên tố nào phân nhánh trong $\mathbb{Q}(\sqrt{-23})$? Các số $2$, $3$ và $5$ phân tích như thế nào ở đó?
:::

::: exercise exr:ramk-cbrt7 {level=2}
Chứng tỏ rằng $\mathbb{Z}[\sqrt[3]{7}]$ là vành các số nguyên của $\mathbb{Q}(\sqrt[3]{7})$. Phân tích $2$, $3$, $5$ và $7$ trong đó.
:::

::: exercise exr:ramk-cbrt10 {level=2}
Cho $\theta = \sqrt[3]{10}$, $K = \mathbb{Q}(\theta)$ và $b = (1 + \theta + \theta^2)/3$. Khi đó $\mathcal{O}_K = \mathbb{Z}[b]$ (@ex:nfld-power-basis). Tìm đa thức tối tiểu của $b$, và phân tích $(3)$. Số $3$ có phân nhánh hoàn toàn không, như phân tích của $x^3 - 10$ modulo $3$ gợi ra?
:::

::: exercise exr:ramk-tower {level=2}
Chứng minh @cor:ramk-tower.
:::

::: exercise exr:ramk-composite {level=2}
Cho $K$ và $L$ là các trường số, và cho $p$ phân rã hoàn toàn trong $K$ và trong $L$. Chứng tỏ rằng $p$ phân rã hoàn toàn trong $KL$.
:::

::: exercise exr:ramk-i-sqrt5 {level=2}
Những số nguyên tố nào phân rã hoàn toàn trong $\mathbb{Q}(i, \sqrt5)$? Với các số nguyên tố khác $e$, $f$ và $g$ là gì, và vì sao không số nguyên tố nào trơ?
:::

::: exercise exr:ramk-eisenstein {level=2}
Cho $K$ có bậc $n$, và cho $p$ là một số nguyên tố.

1. Cho $K = \mathbb{Q}(a)$, trong đó đa thức tối tiểu của $a$ là Eisenstein tại $p$. Chứng tỏ rằng $p$ phân nhánh hoàn toàn trong $K$.
2. Cho $p\mathcal{O}_K = \mathfrak{p}^n$, và cho $a \in \mathfrak{p}$ với $a \notin \mathfrak{p}^2$. Chứng tỏ rằng $K = \mathbb{Q}(a)$, và đa thức tối tiểu của $a$ là Eisenstein tại $p$.
:::

::: exercise exr:ramk-decomposition {level=3}
Chứng minh @prop:ramk-decomposition. Với phần 1, cho $\bar a$ sinh ra $\ell^\times$. Chọn $a \in \mathcal{O}_L$ trong lớp $\bar a$ và nằm trong $\sigma\mathfrak{P}$ với mọi $\sigma \notin D$, và xét đa thức $\prod_{\sigma \in G}(x - \sigma(a))$ modulo $\mathfrak{P}$.
:::

::: exercise exr:ramk-unramified {level=3}
Cho $K = \mathbb{Q}(\sqrt{-5})$ và $L = K(i)$.

1. Chứng tỏ rằng không nguyên tố nào của $K$ phân nhánh trong $L$, mà không dùng @cor:ramk-tower.
2. Với các nguyên tố của $K$ trên $2, 3, 5, 7, 11$ và $29$, kiểm tra rằng một nguyên tố phân rã hoàn toàn trong $L$ khi và chỉ khi nó là một iđêan chính.
:::

::: exercise exr:ramk-frobenius-23 {level=3}
Cho $L$ là trường phân rã của $x^3 - x - 1$, với biệt thức $-23$ của đa thức.

1. Tìm độ dài các chu trình của các phần tử Frobenius với các số nguyên tố $p \leq 31$ khác $23$. Với mỗi số đó cho biết $f$ và $g$ trong $L$.
2. Chứng tỏ rằng $f$ là số chẵn khi và chỉ khi $p$ không là một bình phương modulo $23$.
3. Tìm $e$, $f$ và $g$ trong $L$ với $p = 23$.
:::

::: exercise exr:ramk-three-quadratics {level=3}
Chứng tỏ rằng $(x^2 - 13)(x^2 - 17)(x^2 - 221)$ có một nghiệm modulo mọi số nguyên tố và không có nghiệm hữu tỉ. Giải thích điều đó bằng các nhóm phân rã của $\mathbb{Q}(\sqrt{13}, \sqrt{17})$.
:::

::: exercise exr:ramk-infinitely-many {level=3}
Cho $K$ là một trường số. Chứng tỏ, không dùng định lý Chebotarev, rằng vô hạn số nguyên tố phân rã hoàn toàn trong $K$. (Xét các ước nguyên tố của các giá trị $f(m)$ với một phần tử sinh của bao đóng Galois.)
:::

::: exercise exr:ramk-root-everywhere {level=4 source=berendbilu1996}
Cho $f(x) \in \mathbb{Z}[x]$ là một đa thức có một nghiệm modulo mọi số nguyên tố và không có nghiệm trong $\mathbb{Q}$.

1. Chứng tỏ rằng $(x^2 + x + 1)(x^3 - 2)$ là một ví dụ.
2. Chứng tỏ rằng mọi phần tử của nhóm Galois của $f$ cố định một nghiệm của $f$. Bạn có thể dùng định lý Chebotarev.
3. Chứng tỏ rằng bậc của $f$ ít nhất là $5$. (Một đa thức bất khả quy bậc $n \geq 2$ bị loại bởi bổ đề Burnside.)
:::

::: exercise exr:ramk-compute-23 {level=2 compute=true}
Đếm các dạng phân rã của các số nguyên tố $p < 10000$, $p \neq 23$, trong trường của một nghiệm của $x^3 - x - 1$. So sánh các tỉ lệ với định lý Chebotarev, và liệt kê năm số nguyên tố đầu tiên phân rã hoàn toàn.
:::

::: exercise exr:ramk-lean {level=2 lean=true}
Chứng minh bằng Lean rằng iđêan $(5)$ của $\mathbb{Z}[i]$ là tích của các iđêan $(2 + i)$ và $(2 - i)$, và hai iđêan này khác nhau.

```lean
import Mathlib

example :
    Ideal.span {(5 : GaussianInt)} =
        Ideal.span {(⟨2, 1⟩ : GaussianInt)} *
          Ideal.span {(⟨2, -1⟩ : GaussianInt)} ∧
      Ideal.span {(⟨2, 1⟩ : GaussianInt)} ≠
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} := by
  sorry
```
:::
