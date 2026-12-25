---
title: "Bài tập"
source: content/G8-riemannian-geometry/04-curvature/exercises.md
source_hash: "56aa4353"
translator: agent
reviewed_by: ""
---

::: exercise exr:rcur-sphere-line {level=1}
Tìm độ cong thiết diện của mặt phẳng có vectơ pháp tuyến đơn vị $\nu$ trong $S^2 \times \mathbb{R}$. Những giá trị nào xuất hiện?
:::

::: exercise exr:rcur-sphere-ricci {level=1}
Tính $\operatorname{Ric}$ và $\operatorname{scal}$ của $S^n(r)$. Với $r$ nào thì $\operatorname{Ric} = g$?
:::

::: exercise exr:rcur-r-fourth {level=1}
Tính $K$ của $dr^2 + r^4 d\theta^2$ với $r > 0$. Mêtric này có mở rộng trơn đến $r = 0$ không?
:::

::: exercise exr:rcur-ball-scal {level=1}
Khai triển tỉ số thể tích $\frac{3}{2} r^{-3} (r - \sin r \cos r)$ của @ex:rcur-balls đến $r^4$, và đọc ra độ cong vô hướng của $S^3$.
:::

::: exercise exr:rcur-pair-symmetry {level=2}
Cho một dạng $4$-tuyến tính $R$ có các tính chất 1 và 2 của @prop:rcur-symmetries. Chứng minh tính chất 3 bằng đại số. (Viết tính chất 2 cho bốn thứ tự vòng của $X, Y, Z, W$, rồi cộng lại.)
:::

::: exercise exr:rcur-einstein-three {level=2}
Chứng minh rằng một mêtric Einstein có số chiều $3$ có độ cong hằng.
:::

::: exercise exr:rcur-product {level=2}
Cho $M = M_1 \times M_2$ với mêtric tích.

1. Biểu diễn $R$, $\operatorname{Ric}$ và $\operatorname{scal}$ của $M$ qua các đại lượng tương ứng của các nhân tử.
2. Khi nào $M$ là đa tạp Einstein?
3. Một tích của hai đa tạp có số chiều dương có thể có $K > 0$ không?
:::

::: exercise exr:rcur-torus-four {level=2}
Mặt xuyến $x(s, t) = (\cos s, \sin s, \cos t, \sin t)$ nằm trong $\mathbb{R}^4$. Tính $\mathrm{II}$ và $\vec{H}$, và tìm $K$ từ @eq:rcur-gauss-sectional.
:::

::: exercise exr:rcur-so-three {level=2}
1. Chứng minh rằng mỗi mêtric song bất biến trên $SU(2)$ có độ cong hằng.
2. Tính $K$ với mêtric $\frac{1}{2} \operatorname{tr}(A^{\mathsf{T}} B)$ trên $SO(3)$. Thể tích của nó bằng bao nhiêu?
:::

::: exercise exr:rcur-zero-weyl {level=3}
Cho $n \ge 4$. Chứng minh rằng $W = 0$ với $S^n$, $\mathbb{H}^n$ và $S^1 \times S^{n-1}$, và cả với $S^2 \times \mathbb{H}^2$. Chứng minh rằng $W \ne 0$ với $S^2 \times S^2$.
:::

::: exercise exr:rcur-motions {level=3}
Các phép dời hình $w \mapsto e^{i\varphi} w + z$ của $\mathbb{C}$ tạo thành một nhóm với các tọa độ $(x + iy, \varphi) = (z, \varphi)$.

1. Chứng minh rằng $E_1 = \cos\varphi \, \partial_x + \sin\varphi \, \partial_y$, $E_2 = -\sin\varphi \, \partial_x + \cos\varphi \, \partial_y$ và $E_3 = \partial_\varphi$ là bất biến trái. Chứng minh rằng mêtric nhận chúng làm khung trực chuẩn là phẳng.
2. Với $c > 0$, cho $E_1, \frac{1}{c} E_2, E_3$ là trực chuẩn. Tính $\operatorname{Ric}$. Với $c$ nào thì mêtric là phẳng?
:::

::: exercise exr:rcur-heisenberg {level=3}
Trên $\mathbb{R}^3$, lấy tích $(x, y, z)(x', y', z') = (x + x', y + y', z + z' + \frac{1}{2}(xy' - yx'))$ và mêtric của @ex:rcur-heisenberg-discs.

1. Chứng minh rằng mêtric này là bất biến trái, và tìm một khung trực chuẩn với $[E_1, E_2] = E_3$ và mọi móc Lie khác bằng $0$.
2. Tính các độ cong thiết diện của các mặt phẳng của khung này và $\operatorname{Ric}$. Những dấu nào xuất hiện?
3. Chứng minh rằng các đường thẳng $t \mapsto (at, bt, 0)$ là đường trắc địa.
:::

::: exercise exr:rcur-flat-hypersurface {level=3}
Cho $n \ge 2$. Chứng minh rằng không có đa tạp phẳng compact nào có số chiều $n$ là một đa tạp con của $\mathbb{R}^{n+1}$ với mêtric cảm sinh. (Hãy xét một điểm xa $0$ nhất.)
:::

::: exercise exr:rcur-warped-einstein {level=3}
Cho $g = dr^2 + f(r)^2 g_N$ có số chiều $n$, với $f'' = -kf$ trong đó $k$ là một hằng số.

1. Chứng minh rằng $f'^2 + kf^2$ là hằng, và $g$ là mêtric Einstein nếu $\operatorname{Ric}_N = (n-2)(f'^2 + kf^2) \, g_N$.
2. Tìm một mêtric Einstein có số chiều $5$ với $\operatorname{Ric} = 4g$ mà không có độ cong hằng.
:::

::: exercise exr:rcur-milnor {level=4 source=milnor1976}
Milnor nghiên cứu độ cong của các mêtric bất biến trái [@milnor1976]. Cho $e_1, e_2, e_3$ là một khung trực chuẩn bất biến trái trên một nhóm có số chiều $3$ với $[e_2, e_3] = \lambda_1 e_1$, $[e_3, e_1] = \lambda_2 e_2$, $[e_1, e_2] = \lambda_3 e_3$. Đặt $\mu_i = \frac{1}{2}(\lambda_1 + \lambda_2 + \lambda_3) - \lambda_i$.

1. Chứng minh rằng $K(e_1, e_2) = \mu_3(\mu_1 + \mu_2) - \mu_1 \mu_2$ và $\operatorname{Ric}(e_1, e_1) = 2 \mu_2 \mu_3$, rằng các công thức có được bằng hoán vị vòng quanh cũng đúng, và rằng $\operatorname{Ric}(e_i, e_j) = 0$ với $i \ne j$.
2. Chứng minh rằng dấu của ba số $\operatorname{Ric}(e_i, e_i)$ là một trong các bộ sau, không kể thứ tự: $(+, +, +)$, $(+, -, -)$, $(+, 0, 0)$, $(-, 0, 0)$ hoặc $(0, 0, 0)$.
3. Những bộ nào trong số này xuất hiện khi $\lambda_1, \lambda_2, \lambda_3 > 0$, tức là trường hợp của $SU(2)$?
4. Tìm các số $\lambda_i$ cho hai trường hợp còn lại.
:::

::: exercise exr:rcur-chern {level=4 source=chern1944}
Chern chứng minh định lý Gauss-Bonnet trong mọi số chiều chẵn bằng một dạng trên đa tạp các vectơ tiếp xúc đơn vị [@chern1944]. Hãy làm điều này với một mặt compact có định hướng $M$. Cho $\pi \colon UM \to M$ là phân thớ các vectơ đơn vị, và cho $Je$ là vectơ có được khi quay $e$ một góc $+90^\circ$.

1. Với một đường cong $e(t)$ trong $UM$, đặt $\alpha(e') = \langle D_t e, Je \rangle$. Chứng minh rằng đây là một $1$-dạng trơn trên $UM$ với $d\alpha = -\pi^*(K \, dA)$, và tích phân của nó trên mỗi thớ là $2\pi$.
2. Cho $X$ là một trường đơn vị trơn trên $M$ bỏ đi các điểm $p_1, \dots, p_k$. Lấy tích phân của $X^* \alpha$ trên các đường tròn nhỏ quanh $p_j$, và cho bán kính tiến về $0$.
3. Suy ra @eq:rcur-index-sum với các trường trơn.
:::

::: exercise exr:rcur-schwarzschild {level=2 compute=true}
Với $m > 0$, lấy $\frac{dr^2}{1 - 2m/r} + r^2 ds^2$ trên $r > 2m$, với $ds^2$ trên $S^2$. Gói chương trình có mêtric này dưới tên `Schwarzschild`.

1. Tính $\operatorname{Ric}$ và $\operatorname{scal}$ với $m = 1$ tại mười điểm, và đoán các công thức.
2. Chứng minh các công thức đó bằng @prop:rcur-warped.
:::

::: exercise exr:rcur-lean {level=2 lean=true}
Chứng minh @exr:rcur-pair-symmetry trong Lean, với một hàm của bốn vectơ.

```lean
example {V : Type*} (R : V → V → V → V → ℝ)
    (h₁ : ∀ x y z w, R x y z w = -R y x z w) (h₂ : ∀ x y z w, R x y z w = -R x y w z)
    (h₃ : ∀ x y z w, R x y z w + R y z x w + R z x y w = 0) (x y z w : V) :
    R x y z w = R z w x y := by
  sorry
```
:::
