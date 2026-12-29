---
title: "Bài tập"
source: content/G26-convex-geometry/04-face-numbers/exercises.md
source_hash: "ea78029a"
translator: agent
reviewed_by: ""
---

::: exercise exr:fltc-prisms {level=1}
Tìm f-vectơ của hình lăng trụ, hình chóp và song chóp trên một đa giác có $m$ đỉnh, $m \ge 3$, và kiểm tra hệ thức Euler.
:::

::: exercise exr:fltc-cube-euler {level=1}
Chứng minh rằng hình lập phương $[0, 1]^d$ có $f_k = \binom{d}{k} 2^{d-k}$, và kiểm tra @thm:fltc-euler bằng @thm:binomial-theorem.
:::

::: exercise exr:fltc-cube-h {level=1}
Tìm h-vectơ của hình lập phương $[0, 1]^d$ với $\ell(x) = x_1 + \dots + x_d$.
:::

::: exercise exr:fltc-edges {level=1}
Với những số $E$ nào thì có một đa diện lồi có số chiều $3$ với $E$ cạnh?
:::

::: exercise exr:fltc-gale-six {level=1}
Liệt kê các mặt tối đa của $C(6, 3)$ bằng điều kiện chẵn Gale.
:::

::: exercise exr:fltc-compute-gale {level=2 compute=true}
Viết một chương trình đếm các tập thỏa mãn điều kiện chẵn Gale, và so sánh kết quả với $f_{d-1}(C(n, d))$ của @thm:fltc-upper-bound với $d \le 8$ và $n \le 14$.
:::

::: exercise exr:fltc-small-facet {level=2}
Chứng minh rằng mỗi đa diện lồi có số chiều $3$ có một mặt tối đa với nhiều nhất $5$ cạnh.
:::

::: exercise exr:fltc-vertex-figure {level=2}
Chứng minh rằng mỗi hình đỉnh của một đa diện đơn là một đơn hình. Chứng minh rằng một đa diện lồi có số chiều $3$ mà đồ thị của nó là $3$-chính quy thì là đa diện đơn.
:::

::: exercise exr:fltc-lean-h-to-f {level=2 lean=true}
Với một đa diện đơn, chứng minh rằng $\sum_k f_k (x - 1)^k = \sum_i h_i x^{d - i}$. Với $d = 3$, hãy phát biểu và chứng minh trong Lean các công thức biểu diễn $h_0, \dots, h_3$ theo $f_0, \dots, f_3$.
:::

::: exercise exr:fltc-simplicial-four {level=2}
Chứng minh rằng một đa diện đơn hình có số chiều $4$ có $f_3 = f_1 - f_0$ và $f_2 = 2(f_1 - f_0)$.
:::

::: exercise exr:fltc-permutahedron-h {level=2}
Chứng minh rằng $\Pi_n$ là đa diện đơn và $h_i(\Pi_n)$ là số các hoán vị của $1, \dots, n$ có đúng $i$ vị trí giảm. Kiểm tra rằng $h(\Pi_4) = (1, 11, 11, 1)$.
:::

::: exercise exr:fltc-octahedron {level=2}
Tìm hai thứ tự bóc vỏ theo đường thẳng của khối bát diện $\operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$, và một thứ tự các mặt tối đa của nó không phải là thứ tự bóc vỏ.
:::

::: exercise exr:fltc-eight {level=2}
Chứng minh rằng trong một đa diện lồi có số chiều $3$, số các đỉnh có bậc $3$ cộng với số các mặt tối đa là tam giác ít nhất bằng $8$.
:::

::: exercise exr:fltc-only-ds {level=3}
Chứng minh rằng mỗi hệ thức afin đúng cho h-vectơ của mọi đa diện đơn có số chiều $d$ đều suy ra từ $h_0 = 1$ và các hệ thức Dehn-Sommerville.
:::

::: exercise exr:fltc-stacked {level=3}
Bắt đầu từ một đơn hình có số chiều $d \ge 2$, và áp dụng @lem:fltc-stacking $n - d - 1$ lần. Chứng minh rằng kết quả là một đa diện đơn hình với $h = (1, n - d, \dots, n - d, 1)$.
:::

::: exercise exr:fltc-zero-one {level=3}
Cho các đỉnh của một đa diện lồi $P$ nằm trong $\{0, 1\}^d$. Chứng minh rằng $G(P)$ có đường kính nhiều nhất là $d$, và hình lập phương có đường kính $d$.
:::

::: exercise exr:fltc-facet-count {level=3}
Chứng minh rằng $C(n, d)$ có $\frac{n}{n - e} \binom{n - e}{e}$ mặt tối đa khi $d = 2e$, và có $2 \binom{n - e - 1}{e}$ mặt tối đa khi $d = 2e + 1$.
:::

::: exercise exr:fltc-centrally-symmetric {level=4 source=billerabjorner2017}
Một đa diện lồi $Q$ là đối xứng tâm nếu $Q = -Q$. Stanley đã chứng minh rằng một đa diện đơn hình đối xứng tâm có số chiều $d$ thỏa mãn $g_i \ge \binom{d}{i} - \binom{d}{i-1}$ với $1 \le i \le \lfloor d/2 \rfloor$ [@billerabjorner2017, Theorem 17.3.9]. Hãy suy ra rằng nó có ít nhất $2^d$ mặt tối đa.
:::

## Cùng trao đổi

1. Những bước nào của chương này cần một đa diện đơn, và những bước nào đúng cho mọi đa diện lồi?
2. Hãy giải thích cho một người bạn vì sao đồ thị của một hình lập phương xác định hình lập phương đó, và vì sao đồ thị của một đa diện cyclic có số chiều $4$ không xác định đa diện đó.

Dự án: mở rộng chương trình của @exr:fltc-compute-gale để liệt kê các mặt của $C(n, d)$ và tính h-vectơ của chúng.
