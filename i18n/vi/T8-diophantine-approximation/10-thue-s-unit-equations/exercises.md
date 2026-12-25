---
title: "Bài tập"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/exercises.md
source_hash: "da9a81f9"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsun-six {level=1}
Tìm sáu nghiệm nguyên của $x^3 - 3xy^2 + y^3 = 1$ với $\lvert x\rvert, \lvert y\rvert \leq 3$. Chứng tỏ rằng ánh xạ $(x, y) \mapsto (-y, x - y)$ không làm thay đổi dạng này, và chia sáu nghiệm thành hai quỹ đạo có cỡ $3$.
:::

::: exercise exr:dsun-two {level=1}
Tìm mọi nghiệm của $x + y = 1$ trong các phần tử $\{2\}$-khả nghịch của $\mathbb{Q}$, không dùng T2.
:::

::: exercise exr:dsun-ms-triple {level=1}
Kiểm tra @thm:dsun-mason-stothers với $(t + 1)^2 - (t - 1)^2 = 4t$, và chứng tỏ rằng ở đây cận là một đẳng thức.
:::

::: exercise exr:dsun-reducible {level=2}
Chứng minh chi tiết hai trường hợp ngoại lệ của @prop:dsun-thue-condition. Với $F = cL^k$, trong đó $L$ là một dạng tuyến tính, và với $F = cQ^k$, trong đó $Q$ là một dạng toàn phương không xác định và bất khả quy trên $\mathbb{Q}$, hãy tìm một $m \neq 0$ có vô hạn nghiệm. Hãy đưa ra một dạng bậc ba khả quy nhận một giá trị khác không nào đó vô hạn lần, và chứng tỏ rằng mọi dạng bậc ba như vậy là một hằng số nhân với lập phương của một dạng tuyến tính.
:::

::: exercise exr:dsun-catalan-small {level=2}
Tìm mọi số nguyên $a, b \geq 0$ với $1 + 2^a = 3^b$, bằng các đồng dư theo môđun $3$ và $4$ và một phép phân tích thành thừa số.
:::

::: exercise exr:dsun-two-three-five {level=2}
Tìm mọi số nguyên $a, b, c \geq 1$ với $2^a + 3^b = 5^c$. Có thêm những nghiệm nào nếu ta cho phép $a, b, c \geq 0$?
:::

::: exercise exr:dsun-mod-nine {level=2}
Chứng tỏ rằng $x^3 - 2y^3 = 5$ không có nghiệm nguyên.
:::

::: exercise exr:dsun-six-images {level=2}
Cho $x$ là một nghiệm của $x + y = 1$ trong các phần tử $S$-khả nghịch của $K$, với $y = 1 - x$. Chứng tỏ rằng $1/x$, $1/(1 - x)$, $(x - 1)/x$ và $x/(x - 1)$ cũng cho nghiệm. Với những $x$ nào có ít hơn sáu giá trị khác nhau?
:::

::: exercise exr:dsun-golden {level=2}
Tìm mọi phần tử khả nghịch $u$ của $\mathbb{Z}[\frac{1 + \sqrt5}2]$ sao cho $1 - u$ là một phần tử khả nghịch. Hãy dùng chuẩn và vết.
:::

::: exercise exr:dsun-norm-two {level=2}
Cho $K$ là một trường số có một iđêan nguyên tố với chuẩn $2$. Chứng tỏ rằng không có phần tử khả nghịch $u$ nào của $\mathcal{O}_K$ sao cho $1 - u$ là một phần tử khả nghịch.
:::

::: exercise exr:dsun-davenport {level=2}
Cho $f, g \in \mathbb{C}[t]$ nguyên tố cùng nhau, với $f$ khác hằng số và $f^3 \neq g^2$. Chứng tỏ rằng $\deg(f^3 - g^2) \geq \frac12\deg f + 1$.
:::

::: exercise exr:dsun-degenerate {level=2}
Chứng tỏ rằng $x_1 + x_2 + x_3 + x_4 = 1$ có vô hạn nghiệm trong các phần tử $\{2\}$-khả nghịch của $\mathbb{Q}$, và mọi nghiệm trong đó, trừ hữu hạn nghiệm, có một tổng riêng bằng $0$.
:::

::: exercise exr:dsun-recurrence {level=2}
Cho $u_0 = 0$, $u_1 = 1$ và $u_{n+2} = 2u_{n+1} - 3u_n$. Chứng tỏ rằng giả thiết của @cor:dsun-recurrence đúng, và $u_n \neq 0$ với mọi $n \geq 1$.
:::

::: exercise exr:dsun-syzygy-two {level=3}
Kiểm tra phần (1) của @lem:dsun-syzygy với $N = 2$, và phần (3) với $N = 1$, dùng các dạng cho sau bổ đề.
:::

::: exercise exr:dsun-abc-fermat {level=3}
Giả sử giả thuyết abc đúng. Chứng tỏ rằng có một $n_0$ sao cho $x^n + y^n = z^n$ không có nghiệm nguyên dương với $n \geq n_0$, và với mỗi $n \geq 4$ chỉ có hữu hạn nghiệm thỏa mãn $\gcd(x, y) = 1$.
:::

::: exercise exr:dsun-from-units {level=4}
Suy ra @thm:dsun-thue từ @thm:dsun-s-unit, bằng đồng nhất thức Siegel @eq:dsun-siegel-identity [@evertsegyory2015].
:::

::: exercise exr:dsun-compute {level=2}
(Tính toán.) Tìm các nghiệm của $x + y = 1$ trong các phần tử $\{2, 3, 11\}$-khả nghịch của $\mathbb{Q}$ đến từ các phương trình $a + b = c$ với $c \leq 10^{12}$. Có bao nhiêu cặp, và phép tìm này chứng minh điều gì?
:::

::: exercise exr:dsun-lean {level=2 lean=true}
Dùng định lý Mason-Stothers ở dạng của Mathlib để chứng tỏ rằng một nghiệm của $a^3 + b^3 = c^3$ gồm các đa thức khác không, nguyên tố cùng nhau trên $\mathbb{Q}$ có $\deg a = 0$.

```lean
import Mathlib.NumberTheory.FLT.Polynomial

open Polynomial

example {a b c : ℚ[X]} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hab : IsCoprime a b) (heq : a ^ 3 + b ^ 3 = c ^ 3) : a.natDegree = 0 := by
  sorry
```
:::
