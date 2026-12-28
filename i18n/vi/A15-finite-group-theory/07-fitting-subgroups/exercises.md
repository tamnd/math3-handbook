---
title: "Bài tập"
source: content/A15-finite-group-theory/07-fitting-subgroups/exercises.md
source_hash: "98e789e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:gfit-dihedral {level=1}
Cho $n \ge 3$. Chứng minh rằng $F(D_n) = D_n$ nếu $n$ là một lũy thừa của 2, và rằng $F(D_n)$ là nhóm các phép quay với mọi $n$ khác.
:::

::: exercise exr:gfit-direct-product {level=1}
Chứng minh rằng $F(G \times H) = F(G) \times F(H)$ với các nhóm hữu hạn $G$ và $H$.
:::

::: exercise exr:gfit-two-core {level=1}
Tìm $O_2(S_4 \times S_3)$, $O_3(S_4 \times S_3)$ và cấp của $F(S_4 \times S_3)$.
:::

::: exercise exr:gfit-not-quasisimple {level=1}
Cho $G = A_5 \times \mathbb{Z}/2$. Chứng minh rằng $G/Z(G)$ là đơn, nhưng $G$ không phải là tựa đơn. Tìm thành phần của nó.
:::

::: exercise exr:gfit-subnormal-nilpotent {level=2}
Chứng minh rằng $F(G)$ chứa mỗi nhóm con á chuẩn tắc lũy linh của một nhóm hữu hạn $G$.
:::

::: exercise exr:gfit-star-quotients {level=2}
1. Chứng minh rằng một nhóm hữu hạn $G$ giải được khi và chỉ khi $F^*(H) = F(H)$ với mỗi thương $H$ của $G$.
2. Cho $G$ là nhóm gồm mọi ánh xạ $v \mapsto Av + b$ của $\mathbb{F}_5^2$ với $A \in \mathrm{SL}_2(5)$. Chứng minh rằng $F^*(G) = F(G)$, mặc dù $G$ không giải được.
:::

::: exercise exr:gfit-cyclic {level=2}
Cho $G$ là một nhóm giải được hữu hạn có nhóm con Fitting cyclic. Chứng minh rằng $G'$ là cyclic.
:::

::: exercise exr:gfit-perfect-center {level=2}
Cho $G$ là một nhóm hoàn hảo. Chứng minh rằng tâm của $G/Z(G)$ là $1$.
:::

::: exercise exr:gfit-wreath {level=2}
Cho $T$ là một nhóm đơn hữu hạn không abel và $k \ge 1$. Chứng minh rằng các thành phần của $T \wr S_k$ là $k$ nhân tử của nhóm cơ sở. Tìm $F^*(T \wr S_k)$.
:::

::: exercise exr:gfit-solvable-core {level=2}
Cho $G$ là một nhóm giải được hữu hạn và $p$ là một số nguyên tố. Chứng minh rằng $C_G(O_p(G)) \le O_p(G)$ khi và chỉ khi $O_{p'}(G) = 1$. Chiều nào trong hai chiều đúng với mọi nhóm hữu hạn?
:::

::: exercise exr:gfit-aut-a5 {level=2}
Chứng minh rằng phép liên hợp cho một đẳng cấu từ $S_5$ đến $\operatorname{Aut}(A_5)$.
:::

::: exercise exr:gfit-normal-fitting {level=2}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$. Chứng minh rằng $F(N) = N \cap F(G)$. Cho một ví dụ về một nhóm con $H$ không chuẩn tắc và có $F(H) \ne H \cap F(G)$.
:::

::: exercise exr:gfit-s6-classes {level=2}
Cho $\varphi$ là tự đẳng cấu của $S_6$ trong @thm:gfit-s6.

1. Liệt kê 11 lớp liên hợp của $S_6$ cùng với cấp của các phần tử của chúng và cỡ của chúng. Chứng minh rằng $\varphi$ có thể đổi chỗ hai lớp trong nhiều nhất ba cặp lớp.
2. Chứng minh rằng nó đổi chỗ hai lớp trong cả ba cặp.
:::

::: exercise exr:gfit-all-subnormal {level=2}
Cho $G$ là một nhóm hữu hạn mà trong đó mỗi nhóm con đều á chuẩn tắc. Chứng minh rằng $G$ lũy linh.
:::

::: exercise exr:gfit-involutions {level=3}
Cho $G$ là một nhóm hữu hạn sinh bởi một lớp liên hợp $K$ các phần tử cấp 2.

1. Giả sử $\langle x, y \rangle$ là một 2-nhóm với mọi $x, y \in K$. Chứng minh rằng $G$ là một 2-nhóm.
2. Chứng minh rằng chỉ cần giả sử cấp của $xy$ là một lũy thừa của 2 với mọi $x, y \in K$.
:::

::: exercise exr:gfit-complete {level=3}
Cho $T$ là một nhóm đơn hữu hạn không abel và $A = \operatorname{Aut}(T)$. Chứng minh rằng $Z(A) = 1$ và rằng mỗi tự đẳng cấu của $A$ là một tự đẳng cấu trong.
:::

::: exercise exr:gfit-transitive-six {level=4 compute=true}
Sai khác phép liên hợp trong $S_6$, có 16 nhóm con bắc cầu của $S_6$. Viết một chương trình tìm chúng, và tính $|F(G)|$ và $|F^*(G)|$ với mỗi nhóm trong số đó. Những nhóm nào là hầu đơn?
:::

::: exercise exr:gfit-lean {level=2 lean=true}
Cho $G$ là một nhóm cấp 36 với một nhóm con chuẩn tắc $M$ cấp 4 và một nhóm con chuẩn tắc $N$ cấp 9.

1. Chứng minh rằng $G$ lũy linh.
2. Chứng minh điều này trong Lean với Mathlib. Các nhóm $M$ và $N$ lũy linh vì chúng là các $p$-nhóm, và $M \times N \to G$, $(m, n) \mapsto mn$, là một đồng cấu toàn ánh.
:::
