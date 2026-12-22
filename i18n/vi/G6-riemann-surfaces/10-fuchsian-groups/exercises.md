---
title: "Bài tập"
source: content/G6-riemann-surfaces/10-fuchsian-groups/exercises.md
source_hash: "96d794c2"
translator: agent
reviewed_by: ""
---

::: exercise exr:fuch-types-examples {level=1}
Tìm kiểu và các điểm bất động trong $H \cup \mathbb{R} \cup \{ \infty \}$ của $z \mapsto 2z$, $z \mapsto z + 1$, $z \mapsto - \frac{1}{z}$ và $z \mapsto \frac{z}{3z + 1}$.
:::

::: exercise exr:fuch-area-examples {level=1}
Tìm diện tích của tam giác có các góc $\frac{\pi}{2}$, $\frac{\pi}{3}$, $\frac{\pi}{7}$, của một lục giác có sáu góc vuông, và của một tứ giác có mọi đỉnh ở vô cực.
:::

::: exercise exr:fuch-gamma-zero-two {level=1}
Tìm chỉ số của $\Gamma_0(2)$ trong $\operatorname{PSL}(2, \mathbb{Z})$, các đại diện của các lớp kề của nó, các số $\nu_2, \nu_3, \nu_\infty$, và giống của $X_0(2)$.
:::

::: exercise exr:fuch-signature-examples {level=1}
1. Mặt $y^2 = x^5 - 1$ có tự đẳng cấu $(x, y) \mapsto (\zeta x, - y)$ cấp $10$, với $\zeta = e^{2 \pi i/5}$. Nó chỉ cố định điểm ở vô cực. Chứng tỏ rằng thương có ký hiệu $(0; 2, 5, 10)$, và so sánh các diện tích.
2. Đường cong Fermat bậc $d \geq 4$ có một nhóm gồm $6d^2$ tự đẳng cấu với ký hiệu $(0; 2, 3, 2d)$. Kiểm tra các diện tích.
:::

::: exercise exr:fuch-abelian {level=2}
Chứng tỏ rằng mỗi nhóm Fuchs abel đều cyclic. Từ đó suy ra một lần nữa rằng xuyến không phải là hyperbolic.
:::

::: exercise exr:fuch-reduce-hand {level=2}
1. Đưa $z = 0.3 + 0.1i$ về $F$ bằng $S$ và $T$, và tìm một ma trận $M$ với $Mz = i$.
2. Tìm phần tử cấp $2$ trong $\operatorname{PSL}(2, \mathbb{Z})$ cố định $z$.
:::

::: exercise exr:fuch-regular-polygon {level=2}
1. Chứng tỏ rằng một $n$-giác đều với góc $\alpha$ tồn tại trong $\mathbb{D}$ đúng khi $0 < \alpha < \frac{(n - 2) \pi}{n}$.
2. Với $n = 4g$ và $\alpha = \frac{2 \pi}{n}$, tìm tâm của các đường tròn như trong @ex:fuch-octagon, và tìm diện tích.
:::

::: exercise exr:fuch-prime-level {level=2}
Cho $p \geq 5$ là số nguyên tố, $p = 12k + r$ với $r \in \{ 1, 5, 7, 11 \}$. Tìm giống của $X_0(p)$, và mọi số nguyên tố $p$ mà với nó giống bằng $0$. Tính giống với $p = 11$.
:::

::: exercise exr:fuch-level-two {level=2}
Chứng tỏ rằng $X(2)$ có giống $0$ và ba điểm nhọn, và $\Gamma(2)$ không có phần tử eliptic. Từ đó suy ra rằng $H$ là không gian phủ phổ dụng của $\mathbb{C} \setminus \{ 0, 1 \}$, như trong chứng minh của định lý Picard.
:::

::: exercise exr:fuch-compact-quotient {level=2}
Giả sử $H/\Gamma$ compact.

1. Chứng tỏ rằng $\Gamma$ không có phần tử parabolic.
2. Giả sử $\Gamma$ không có phần tử eliptic. Chứng tỏ rằng có $\delta > 0$ với $d(z, gz) \geq \delta$ với mọi $z \in H$ và mọi $g \neq 1$ trong $\Gamma$.
:::

::: exercise exr:fuch-prove-dirichlet {level=3}
Chứng minh dạng sau của @thm:fuch-dirichlet cho một tâm $p$ có nhóm con ổn định cấp $m > 1$. Tập $D_p$ đóng và lồi, các ảnh của nó phủ $H$, và một điểm trong của $D_p$ nằm trong $gD_p$ đúng khi $g \in \Gamma_p$. Làm thế nào để có một miền cơ bản từ $D_p$?
:::

::: exercise exr:fuch-finite-index {level=3}
Giả sử $H/\Gamma$ compact với ký hiệu $(h; m_1, \dots, m_r)$. Cho $\Gamma'$ là một nhóm con có chỉ số $n$ trong $\Gamma$ không có phần tử eliptic.

1. Tìm giống của $H/\Gamma'$ từ các diện tích.
2. Chứng tỏ rằng mỗi $m_i$ chia hết $n$. Tìm lại giống từ ánh xạ $H/\Gamma' \to H/\Gamma$. Với một nhóm con chuẩn tắc $\Gamma'$, đây là công thức nào của Chương 2?
:::

::: exercise exr:fuch-prime-principal {level=3}
Cho $p \geq 5$ là số nguyên tố. Chứng tỏ rằng $\Gamma(p)$ không có phần tử eliptic, và $X(p)$ có giống $1 + \frac{(p^2 - 1)(p - 6)}{24}$. Tính giống với $p = 5, 7, 11$.
:::

::: exercise exr:fuch-second-area {level=3}
1. Chứng tỏ rằng $\frac{\pi}{21}$ và $\frac{\pi}{12}$ là hai diện tích nhỏ nhất của các nhóm Fuchs có thương compact. Những ký hiệu nào cho các diện tích đó?
2. Giả sử một mặt compact có giống $g \geq 2$ có nhiều hơn $48(g - 1)$ tự đẳng cấu. Chứng tỏ rằng nó có $84(g - 1)$ tự đẳng cấu.
:::

::: exercise exr:fuch-klein-modular {level=4 source=elkies1999}
Chứng tỏ rằng $X(7)$ là đường bậc bốn Klein. Bạn có thể dùng việc $G = \operatorname{PSL}(2, \mathbb{F}_7)$ là nhóm đơn. Bạn cũng cần Chương 8.

1. Chứng tỏ rằng $G$ tác động trên $X(7)$, và $X(7)$ không siêu eliptic. Vậy theo @prop:acrv-genus-three, nó là một đường bậc bốn phẳng trơn $F = 0$, và $G$ tác động bằng các ánh xạ tuyến tính của ba tọa độ.
2. Cho $A$ và $B$ là các ánh xạ ứng với các phần tử $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$. Chứng tỏ rằng $BAB^{-1} = A^2$. Tìm các tọa độ $x, y, z$ với $B \colon x \mapsto y \mapsto z \mapsto x$ mà trong đó $A$ là ma trận chéo.
3. Tìm mọi $F$ có thể có.
:::

::: exercise exr:fuch-pants {level=4 source=teichmuller1940}
Ta dựng các mặt của @fig:fuch-pants.

1. Cho $a, b, c > 0$. Lấy một đoạn có độ dài $t$ trên một đường trắc địa. Trên các đường vuông góc tại hai đầu mút của nó, đi các khoảng cách $a$ và $b$ về cùng một phía. Tại đó, vẽ các đường vuông góc $L$ và $M$ với các đường này. Chứng tỏ rằng với mọi $t$ đủ lớn, các đường trắc địa $L$ và $M$ có một đường vuông góc chung. Chứng tỏ thêm rằng đường vuông góc chung đó có độ dài $c$ với một $t$ nào đó. Vậy có một lục giác có sáu góc vuông với ba cạnh xen kẽ là $a, b, c$.
2. Dán hai lục giác như vậy thành một chiếc quần, và dán hai chiếc quần thành một mặt có giống $2$. Vì sao nó là một mặt Riemann với một mêtric hyperbolic?
3. Chứng tỏ rằng có không đếm được các mặt có giống $2$ đôi một không song chỉnh hình với nhau.
:::

::: exercise exr:fuch-compute {level=2 compute=true}
Dùng hàm `Genus` của gói `fuchsian`.

1. Liệt kê các $N \leq 50$ mà với chúng $X_0(N)$ có giống $0$, $1$, $2$, $3$, $4$ và $5$.
2. Viết một hàm tính $\mu$, $\nu_2$, $\nu_3$ và $\nu_\infty$ từ các thừa số nguyên tố của $N$, bằng $\mu = N \prod (1 + \frac{1}{p})$, số nghiệm của $x^2 + 1 = 0$ và của $x^2 - x + 1 = 0$ trong $\mathbb{Z}/N$, và $\nu_\infty = \sum_{d \mid N} \varphi(\gcd(d, N/d))$. So sánh nó với `Genus`.
:::

::: exercise exr:fuch-lean {level=2 lean=true}
Chứng minh trong Lean rằng mỗi điểm của $H$ có một ảnh trong miền modula, và mọi điểm của miền này có phần ảo ít nhất là $\frac{\sqrt{3}}{2}$. Khẳng định thứ nhất có trong Mathlib.

```lean
import Mathlib.NumberTheory.Modular

open scoped MatrixGroups
open UpperHalfPlane

example (z : ℍ) : ∃ g : SL(2, ℤ), g • z ∈ ModularGroup.fd := by
  sorry

example (z : ℍ) (hz : z ∈ ModularGroup.fd) : 3 / 4 ≤ z.im ^ 2 := by
  sorry
```
:::
