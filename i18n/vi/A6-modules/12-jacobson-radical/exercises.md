---
title: Bài tập
source: content/A6-modules/12-jacobson-radical/exercises.md
source_hash: "088e1ec9"
translator: agent
reviewed_by: ""
---

::: exercise exr:jrad-z360 {level=1}
Cho $R = \mathbb{Z}/360$.

1. Tìm $J(R)$, số phần tử của nó, và số $m$ nhỏ nhất sao cho $J(R)^m = 0$.
2. Viết $R/J(R)$ thành một tích các trường.
:::

::: exercise exr:jrad-kx3 {level=1}
1. Tìm căn của $k[x]/(x^3)$ và các lũy thừa của nó.
2. Tìm căn của $k[x]/(x^3 - x)$. Đáp án phụ thuộc vào đặc số của $k$.
:::

::: exercise exr:jrad-one-minus {level=1}
1. Cho $x = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$ trên $\mathbb{Q}$. Tìm $(1 - x)^{-1}$ bằng chuỗi hình học, và kiểm tra tích.
2. Cho $u$ là một phần tử khả nghịch và $x$ là một phần tử lũy linh với $ux = xu$. Chứng minh rằng $u + x$ khả nghịch.
3. Chứng minh rằng phần 2 không đúng nếu thiếu $ux = xu$: lấy $u = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ và $x = -E_{12}$ trong $M_2(\mathbb{Q})$.
:::

::: exercise exr:jrad-which {level=1}
Tìm căn Jacobson của $\mathbb{Q}[x]$, của $\mathbb{Z}[x]$, của $k[[x]] \times k$ và của $M_2(\mathbb{F}_2)$.
:::

::: exercise exr:jrad-product {level=2}
1. Chứng minh rằng $J(R \times S) = J(R) \times J(S)$.
2. Dùng phần 1 và $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$ để tìm lại $J(\mathbb{Z}/72)$.
:::

::: exercise exr:jrad-matrix {level=2}
1. Chứng minh rằng $J(M_n(R)) = M_n(J(R))$. (Gợi ý: với $A \in M_n(J(R))$, hãy xóa hàng đầu tiên và cột đầu tiên của $1 - A$ bằng các phép biến đổi hàng và cột. Với bao hàm còn lại, xét $E_{1i} X E_{j1}$.)
2. Tìm $J(M_2(\mathbb{Z}/4))$ và $J(M_2(k[[x]]))$.
:::

::: exercise exr:jrad-semilocal-fractions {level=2}
Cho $R$ là vành các phân số $a/b$ với $\gcd(b, 6) = 1$.

1. Tìm các phần tử khả nghịch và các iđêan tối đại của $R$, và chứng minh rằng $J(R) = 6R$ và $R/J(R) \cong \mathbb{Z}/6$.
2. Chứng minh rằng $R$ không địa phương. So sánh $J(R)$ với $J(\mathbb{Z})$, đối với vành con $\mathbb{Z} \subset R$.
:::

::: exercise exr:jrad-kxy {level=2}
Cho $R = k[[x, y]]$ và $\mathfrak{m} = (x, y)$.

1. Chứng minh rằng mọi tập sinh tối tiểu của $\mathfrak{m}$ có hai phần tử, nên $\mathfrak{m}$ không là iđêan chính.
2. Chứng minh rằng $x + y^2$ và $y + x^3$ sinh ra $\mathfrak{m}$.
3. $\{x, y, x + y\}$ có phải là một tập sinh tối tiểu không? Những tập con hai phần tử nào của nó sinh ra $\mathfrak{m}$?
:::

::: exercise exr:jrad-nakayama-fails {level=2}
1. Chứng minh rằng nếu $J = J(R)$ lũy linh, chẳng hạn nếu $R$ là Artin trái, thì $JM = M$ kéo theo $M = 0$ với mọi môđun $M$, dù hữu hạn sinh hay không.
2. Cho $I$ là một iđêan trái của một vành $R$ sao cho $IM = M$ kéo theo $M = 0$ với mỗi môđun trái hữu hạn sinh $M$. Chứng minh rằng $I \subseteq J(R)$.
:::

::: exercise exr:jrad-lift-z {level=2}
1. Trong $\mathbb{Z}/100$ với $N = (10)$, hãy nâng các lũy đẳng $5$ và $6$ của $\mathbb{Z}/10$ bằng @alg:jrad-lift. Chứng minh rằng hai lũy đẳng nâng được trực giao và có tổng bằng $1$, và ghép chúng với $\mathbb{Z}/100 \cong \mathbb{Z}/4 \times \mathbb{Z}/25$.
2. Trong $\mathbb{Z}/1000$, hãy nâng lũy đẳng $5$ của $\mathbb{Z}/10$. Trước khi tính, hãy chặn số bước bằng các lũy thừa của $5^2 - 5$.
:::

::: exercise exr:jrad-klein {level=3}
Cho $R = \mathbb{F}_2[C_4]$ và $R' = \mathbb{F}_2[C_2 \times C_2]$, trong đó $C_2 \times C_2 = \{1, g, h, gh\}$.

1. Đặt $a = 1 + g$ và $b = 1 + h$. Chứng minh rằng $R'$ là địa phương, với $J(R')$ sinh bởi $a$, $b$ và $ab$, rằng $J(R')^2 = \mathbb{F}_2 ab$ và rằng $J(R')^3 = 0$.
2. Đếm các iđêan của $R$ và của $R'$, kể cả $0$ và toàn bộ vành. Suy ra $R \not\cong R'$, mặc dù cả hai đều có số chiều $4$ và một môđun đơn.
:::

::: exercise exr:jrad-commutative-artinian {level=3}
1. Chứng minh rằng một vành Artin giao hoán là một tích hữu hạn các vành địa phương. (Gợi ý: nâng các lũy đẳng của $R/J(R)$.)
2. Viết $R = k[x]/(x^2(x - 1))$ thành một tích các vành địa phương. Bắt đầu từ lũy đẳng $x$ của $R/J(R)$, và nâng nó bằng một bước của @alg:jrad-lift.
:::

::: exercise exr:jrad-lift-conjugate {level=3}
1. Cho $R$ giao hoán, $N$ là một iđêan nil, và $e$, $f$ là các lũy đẳng với $e - f \in N$. Chứng minh rằng $e = f$. (Gợi ý: tính $(e - f)^3$.)
2. Chứng minh rằng các lũy đẳng $E_{11} + bE_{12}$ của $T_2(k)$ liên hợp với $E_{11}$.
3. Cho $e$, $f$ là các lũy đẳng của một vành $R$ bất kỳ với $e - f \in J(R)$. Chứng minh rằng $u = ef + (1 - e)(1 - f)$ là một phần tử khả nghịch với $eu = uf$, và suy ra $Re \cong Rf$.
:::

::: exercise exr:jrad-triangular-ring {level=3}
1. Cho $R$ là một vành bất kỳ. Chứng minh rằng $J(T_2(R))$ là tập các ma trận $\begin{bmatrix} a & b \\ 0 & c \end{bmatrix}$ với $a, c \in J(R)$.
2. Tìm $J(T_2(\mathbb{Z}))$ và $J(T_2(\mathbb{Z}/4))$, và số $m$ nhỏ nhất sao cho $J(T_2(\mathbb{Z}/4))^m = 0$.
:::

::: exercise exr:jrad-jacobson1945 {level=4 source=jacobson1945}
Căn của [@jacobson1945] được định nghĩa trong các vành không nhất thiết có $1$. Nó dùng phép toán $x \circ y = x + y - xy$.

1. Chứng minh rằng $\circ$ có tính kết hợp với phần tử trung hòa $0$, và rằng $1 - x \circ y = (1 - x)(1 - y)$ trong một vành có $1$.
2. Gọi $x$ là tựa chính quy trái khi $y \circ x = 0$ với một $y$ nào đó. Trong một vành có $1$, chứng minh rằng điều này đúng khi và chỉ khi $1 - x$ có nghịch đảo trái. Suy ra $J(R)$ là iđêan trái lớn nhất mà mọi phần tử của nó đều tựa chính quy trái.
3. Trong vành $2\mathbb{Z}$, vành không có $1$, tìm các phần tử $x$ sao cho $y \circ x = 0$ với một $y \in 2\mathbb{Z}$ nào đó. Chứng minh rằng iđêan lớn nhất gồm các phần tử như vậy là $0$.
:::

::: exercise exr:jrad-hopkins1939 {level=4 source=hopkins1939}
Hopkins cũng nghiên cứu các vành không nhất thiết có $1$. Bài tập này cho thấy @thm:jrad-hopkins-levitzki cần phần tử $1$.

1. Trang bị cho $\mathbb{Z}(p^\infty)$ phép nhân $ab = 0$. Chứng minh rằng đây là một vành không có $1$, Artin trái và không Noether trái.
2. Trên $R' = \mathbb{Z} \times \mathbb{Z}(p^\infty)$, định nghĩa $(m, a)(n, b) = (mn, mb + na)$. Chứng minh rằng $R'$ là một vành có $1$, và $0 \times \mathbb{Z}(p^\infty)$ là một iđêan có bình phương bằng $0$. Chứng minh rằng $R'$ không Artin trái và cũng không Noether trái.
3. Cho $R$ là một vành Artin trái có $1$. Chứng minh rằng $R$ không có iđêan trái $I \cong \mathbb{Z}(p^\infty)$ nào mà mọi nhóm con của nó đều là iđêan trái.
:::

::: exercise exr:jrad-compute {level=2 compute=true}
Dùng `CyclicFp`, `GroupFp`, `RadicalFp` và `LayersFp` của `examples/A6/radical`, hoặc một chương trình của riêng bạn theo @alg:jrad-radical.

1. Liệt kê số chiều của các tầng $J^i/J^{i+1}$ của $\mathbb{F}_p[C_n]$ với $p = 2$ và $n \leq 12$, với $p = 3$ và $n \leq 7$, và với $p = 5$ và $n \leq 5$. So sánh chúng với @prop:jrad-group-algebra.
2. Với những $n \leq 12$ nào thì chuỗi căn của $\mathbb{F}_2[C_n]$ có đúng hai tầng?
3. Tìm các tầng của $\mathbb{F}_2[C_2 \times C_2]$, $\mathbb{F}_3[C_2 \times C_2]$, $\mathbb{F}_2[S_3]$ và $\mathbb{F}_3[S_3]$.
:::

::: exercise exr:jrad-lean {level=2 lean=true}
Trong Mathlib, `IsNilpotent x` nói rằng $x^m = 0$ với một $m$ nào đó. Chứng minh rằng $1 - x$ khả nghịch khi $x$ lũy linh, như trong phần 1 của @prop:jrad-unit-criterion.

```lean
example {R : Type*} [Ring R] {x : R} (hx : IsNilpotent x) : IsUnit (1 - x) := by
  sorry
```
:::
