---
title: "Bài tập"
source: content/A7-commutative-algebra/03-noetherian-artinian/exercises.md
source_hash: "caa20dc3"
translator: agent
reviewed_by: ""
---

::: exercise exr:nart-zn-length {level=1}
Chứng minh rằng $\mathbb{Z}/n$ là Artin với $n \ge 1$, và độ dài của nó như một môđun trên chính nó là số thừa số nguyên tố của $n$, tính cả bội. Tìm $\ell(\mathbb{Z}/360)$.
:::

::: exercise exr:nart-cubic {level=1}
Chứng minh rằng $\mathbb{Q}[x]/(x^3 - x) \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}$, và tìm phần tử lũy đẳng của mỗi nhân tử dưới dạng một đa thức bậc không quá $2$.
:::

::: exercise exr:nart-chain {level=1}
Chứng minh rằng các iđêan của $k[x]/(x^n)$ là các $(x^i)$ với $0 \le i \le n$, và chúng lập thành một xích. Suy ra độ dài của vành này là $n$.
:::

::: exercise exr:nart-radical-power {level=2}
Chứng minh @prop:nart-radical-power. Nếu $a_1, \dots, a_m$ sinh ra $\operatorname{rad}(I)$ và $a_i^{n_i} \in I$, hãy chứng minh rằng $N = n_1 + \dots + n_m - m + 1$ thỏa mãn.
:::

::: exercise exr:nart-primes-maximal {level=2}
Hãy cho một chứng minh trực tiếp của @prop:nart-primes-maximal. Với $x \neq 0$ trong miền nguyên Artin $A/\mathfrak{p}$, dùng xích $(x) \supseteq (x^2) \supseteq \cdots$ để tìm $y$ với $x^n = x^{n + 1} y$, và chứng minh rằng $xy = 1$.
:::

::: exercise exr:nart-finite-algebra {level=2}
Chứng minh công thức @eq:nart-finite-algebra. Trước hết, hãy chứng minh rằng một môđun đơn trên một vành địa phương $(B, \mathfrak{n})$ đẳng cấu với $B/\mathfrak{n}$.
:::

::: exercise exr:nart-idempotents {level=2}
Chứng minh rằng một vành Artin có $r$ iđêan tối đại thì có đúng $2^r$ phần tử lũy đẳng. Suy lại số đếm của A4, @prop:rcrt-idempotents-zn, cho $\mathbb{Z}/n$. Cho tương ứng các phần tử lũy đẳng của $\mathbb{Z}/n$ với các tập số nguyên tố chia hết $n$.
:::

::: exercise exr:nart-embedded {level=2}
Cho $A = k[x, y]/(x^2, xy)$. Chứng minh rằng $A$ là Noether có số chiều $1$, và tìm một xích iđêan giảm không dừng.
:::

::: exercise exr:nart-square-zero {level=2}
Cho $A = k[x, y]/(x, y)^2$. Chứng minh rằng các iđêan của $A$ là $A$ và các $k$-không gian con của $\mathfrak{m} = (x, y)$. Liệt kê các iđêan khi $k = \mathbb{F}_2$, và tìm một dãy hợp thành của $A$.
:::

::: exercise exr:nart-product-primes {level=2}
Cho $A$ là vành Noether. Bằng quy nạp Noether, hãy chứng minh rằng mọi iđêan thực sự $I$ đều chứa một tích $\mathfrak{p}_1 \cdots \mathfrak{p}_n$ của các iđêan nguyên tố chứa $I$. Không dùng tôpô của Chương 1, hãy suy ra rằng $I$ có hữu hạn iđêan nguyên tố tối tiểu.
:::

::: exercise exr:nart-cohen {level=3}
Hoàn thành chứng minh của @thm:nart-cohen. Chứng minh rằng hợp của một xích gồm các iđêan không hữu hạn sinh thì không hữu hạn sinh, và chứng minh @eq:nart-cohen.
:::

::: exercise exr:nart-structure-unique {level=3}
Chứng minh tính duy nhất trong @thm:nart-structure. Nếu $A \cong B_1 \times \dots \times B_s$ với các vành địa phương $B_j$, hãy tìm các iđêan tối đại của $A$, và chứng minh rằng địa phương hóa tại iđêan thứ $j$ cho $B_j$.
:::

::: exercise exr:nart-powers {level=3}
Cho $A$ là vành Noether và $\mathfrak{m}$ là một iđêan tối đại. Chứng minh rằng $A/\mathfrak{m}^n$ là một vành địa phương Artin với mọi $n \ge 1$. Với $A = k[x_1, \dots, x_d]$ và $\mathfrak{m} = (x_1, \dots, x_d)$, hãy chứng minh rằng $\ell(A/\mathfrak{m}^n) = \binom{n + d - 1}{d}$.
:::

::: exercise exr:nart-finite-residue {level=3}
Chứng minh rằng một vành Artin có mọi trường thặng dư đều hữu hạn là một vành hữu hạn.
:::

::: exercise exr:nart-akizuki {level=4 source=akizuki1935}
Akizuki đã chứng minh rằng một vành giao hoán có đơn vị $1$ mà mọi xích iđêan giảm đều dừng là một vành Noether.

1. Cho $A$ là một vành Artin và $K$ là một iđêan khác không tối tiểu. Chứng minh rằng $K = (a)$ với mọi $a \neq 0$ trong $K$, và $K \cong A/\mathfrak{m}$ với một iđêan tối đại $\mathfrak{m}$ nào đó.
2. Cho $A$ là một vành Artin có đơn vị $1$ và $J$ là căn Jacobson của nó. Lấy $N$ với $J^N = J^{N + 1}$ và đặt $I = J^N$. Nếu $I \neq 0$, hãy chọn một iđêan $K$ tối tiểu với $IK \neq 0$. Chứng minh rằng $K = (a)$ là iđêan chính, rằng $Ia = (a)$, và đi tới mâu thuẫn với $a = ya$, $y \in J$.
3. A6, @exr:jrad-hopkins1939, chỉ ra rằng một vành không có đơn vị $1$ có thể là Artin mà không Noether. Phần 2 dùng đơn vị $1$ ở đâu?
:::

::: exercise exr:nart-hopkins {level=4 source=hopkins1939}
Hopkins và Levitzki đã chứng minh rằng một vành Artin trái, không nhất thiết giao hoán, là vành Noether trái [@levitzki1940].

1. Cho $k$ là một trường và $T$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên $k$. Tìm một dãy hợp thành của $T$ như một môđun trái trên chính nó, và độ dài của nó.
2. Chứng minh rằng các ma trận tam giác trên ngặt lập thành căn Jacobson của $T$, và bình phương của căn này bằng $0$.
3. Cho $R$ là một vành Artin trái với căn Jacobson $J$, sao cho $J^n = 0$ và $R/J$ là nửa đơn. Hãy giải thích vì sao chứng minh của @lem:nart-chain-length cho thấy $R$ có độ dài hữu hạn.
:::

::: exercise exr:nart-compute {level=2 compute=true}
Dùng @alg:nart-split-zn và @alg:nart-split-poly. Tách $\mathbb{Z}/360$ thành các nhân tử địa phương cùng các phần tử lũy đẳng của chúng. Sau đó kiểm tra rằng các phần tử lũy đẳng của $\mathbb{Q}[x]/(x^4 - 1)$ là $e_1 = \tfrac14 (x + 1)(x^2 + 1)$, $e_{-1} = -\tfrac14 (x - 1)(x^2 + 1)$ và $e_i = \tfrac12 (1 - x^2)$, cùng các tổng của chúng. Rút gọn chúng theo môđun $5$ và so sánh với kết quả cho $p = 5$. Điều gì xảy ra theo môđun $2$?
:::

::: exercise exr:nart-lean {level=2 lean=true}
Trong Mathlib, một vành có số chiều $0$ là một vành thỏa `Ring.KrullDimLE 0 R`. Hãy phát biểu @thm:nart-akizuki và chứng minh nó từ thư viện.

```lean
import Mathlib

example (R : Type*) [CommRing R] :
    IsArtinianRing R ↔ IsNoetherianRing R ∧ Ring.KrullDimLE 0 R := by
  sorry
```
:::

::: lean exr:nart-lean
:::
