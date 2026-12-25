---
title: "Bài tập"
source: content/G12-lie-groups/05-haar-measure/exercises.md
source_hash: "b9e4d542"
translator: agent
reviewed_by: ""
---

::: exercise exr:lhaa-real-complex {level=1}
Tìm một độ đo Haar của các nhóm nhân $\mathbb{R} \setminus \{0\}$ và $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:lhaa-other-coordinates {level=1}
Viết các ánh xạ $ax + b$ với $a \ne 0$ thành $x \mapsto a(x + s)$. Tìm một độ đo Haar trái và một độ đo Haar phải trong các tọa độ $(a, s)$.
:::

::: exercise exr:lhaa-gl {level=1}
Chứng minh với $n = 2$, bằng các ma trận $4 \times 4$ của $x \mapsto gx$ và $x \mapsto xg$, rằng $|\det x|^{-2} \, dx$ bất biến từ cả hai phía. Số mũ với $GL(n, \mathbb{C})$ là gì?
:::

::: exercise exr:lhaa-traces {level=1}
Tìm trung bình của $\operatorname{tr} g$ và của $(\operatorname{tr} g)^2$ trên $SO(3)$ từ mật độ của góc.
:::

::: exercise exr:lhaa-triangular {level=2}
Cho $G$ là nhóm các ma trận tam giác trên $n \times n$ có đường chéo dương $t_1, \dots, t_n$. Tìm $\Delta_G$, một độ đo Haar trái và một độ đo Haar phải.
:::

::: exercise exr:lhaa-small-angle {level=2}
Tìm xác suất để một phép quay ngẫu nhiên có góc nhiều nhất $t$. Chứng minh rằng nó khoảng $t^3/(6\pi)$ khi $t$ nhỏ, và giải thích số này bằng @eq:lhaa-exp-density. Tìm trung vị của góc.
:::

::: exercise exr:lhaa-line-measure {level=2}
Chứng minh rằng mỗi độ đo Radon bất biến trên tập các đường thẳng của $\mathbb{R}^2$ là một bội của $dp \, d\varphi$. $|p| \, dp \, d\varphi$ có bất biến không?
:::

::: exercise exr:lhaa-perfect {level=2}
Cho các hoán tử sinh ra nhóm Lie $G$. Chứng minh rằng $G$ đơn modula. Chứng minh điều tương tự với một $G$ liên thông có $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$.
:::

::: exercise exr:lhaa-unique-product {level=2}
Cho $\mathfrak{g} \ne 0$ là một đại số Lie compact chỉ có các iđêan $0$ và $\mathfrak{g}$. Chứng minh rằng tích vô hướng bất biến là duy nhất sai khác một hằng số nhân. Tìm hằng số nhân giữa $-\kappa(X, Y)$ và $-\operatorname{tr}(XY)$ trên $\mathfrak{su}(2)$.
:::

::: exercise exr:lhaa-su2-mass {level=2}
Tìm tổng khối lượng $2\pi^2$ của $SU(2)$, trong mêtric của $S^3$, từ @prop:lhaa-exp-density. Nó khớp như thế nào với số $8\pi^2$ của @ex:lhaa-so3-exp?
:::

::: exercise exr:lhaa-first-coordinate {level=2}
Cho $u$ là một vectơ đơn vị ngẫu nhiên trong $\mathbb{R}^n$. Tìm mật độ của $u_1$ với $n = 2, 3, 4$. Với số nào trong đó thì $u_1$ phân phối đều?
:::

::: exercise exr:lhaa-fixed-point {level=3}
Cho một nhóm Lie compact $G$ tác động liên tục lên một tập lồi compact khác rỗng $C \subseteq \mathbb{R}^N$, sao cho $g(sx + (1 - s)y) = s\,gx + (1 - s)\,gy$ với $0 \le s \le 1$. Chứng minh rằng $G$ có một điểm bất động trong $C$. Suy ra lại @thm:lhaa-averaging.
:::

::: exercise exr:lhaa-spheres {level=3}
Chứng minh rằng $S^n$ có cấu trúc của một nhóm Lie chỉ với $n = 0, 1, 3$. Cho $n \ge 2$.

1. Chứng minh rằng $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$. Gợi ý: một $1$-dạng bất biến trái bằng $0$ trên mọi móc thì đóng.
2. Chứng minh rằng $\langle [X, Y], Z \rangle$, với một tích vô hướng bất biến, cho một $3$-dạng $\varphi \ne 0$ bất biến từ cả hai phía.
3. Chứng minh rằng một dạng bất biến từ cả hai phía thì đóng. Gợi ý: dùng $g \mapsto g^{-1}$.
4. Chứng minh rằng $\varphi$ không khớp, và kết luận.
:::

::: exercise exr:lhaa-finite-quotient {level=3}
Cho $H$ là một nhóm con đóng đơn modula của $G$, sao cho $G/H$ có một độ đo Radon bất biến $\lambda$ với $0 < \lambda(G/H) < \infty$. Chứng minh rằng $G$ đơn modula. Điều này nói gì về các nhóm con rời rạc của nhóm các ánh xạ $ax + b$?
:::

::: exercise exr:lhaa-crofton {level=4 source=crofton1868}
Cho $c \colon [0, L] \to \mathbb{R}^2$ là một đường cong khả vi liên tục với $|c'| = 1$, và cho $n(p, \varphi)$ là số các $s$ với $c(s) \in \ell(p, \varphi)$.

1. Chứng minh rằng $\int_0^\pi\int_{\mathbb{R}} n(p, \varphi) \, dp \, d\varphi = 2L$.
2. Cho $B$ là một tập lồi compact có điểm trong, với biên là một đường cong đóng như vậy, không có điểm kép. Chứng minh rằng các đường thẳng gặp $B$ có độ đo $L$.
3. Cho $B_1 \subseteq B_2$ là hai tập như vậy. Chứng minh rằng $L_1 \le L_2$.
:::

::: exercise exr:lhaa-unitary-moments {level=4 source=collinssniady2006}
Cho $u$ ngẫu nhiên trong $U(n)$ với phân phối $\mu_{U(n)}$. Tìm trung bình của các tích sau.

1. $u_{ij}$ và $u_{ij}\overline{u_{kl}}$.
2. $|u_{11}|^4$, và $|u_{11}|^2|u_{12}|^2$ với $n \ge 2$. Gợi ý: xoay hai cột đầu tiên một góc $45^\circ$.
3. $|u_{11}|^2|u_{22}|^2$ và $u_{11}u_{22}\overline{u_{12}u_{21}}$ với $n \ge 2$.
:::

::: exercise exr:lhaa-two-laws {level=2 compute=true}
Lấy 100,000 phép quay ngẫu nhiên theo mỗi phân phối trong hai phân phối của Mục 5.1, và tìm góc trung bình. Sau đó nhân mỗi phép quay với phép xoay $h$ góc $90^\circ$ quanh trục thẳng đứng, và tìm lại góc trung bình.
:::

::: exercise exr:lhaa-lean {level=1 lean=true}
Chứng minh trong Lean rằng $dx/x$ trên các số dương bất biến dưới phép nhân với $c > 0$.

```lean
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open MeasureTheory Set

example (f : ℝ → ℝ) {c : ℝ} (hc : 0 < c) :
    ∫ x in Ioi 0, f (c * x) * x⁻¹ = ∫ x in Ioi 0, f x * x⁻¹ := by
  sorry
```
:::

::: lean exr:lhaa-lean
:::
