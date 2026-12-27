---
title: "Bài tập"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/exercises.md
source_hash: "013acf4c"
translator: agent
reviewed_by: ""
---

::: exercise exr:hflw-three-fields {level=1}
Trong các trường $(1 + \cos 2\pi y)\,\partial_x$, $\sin(2\pi x)\,\partial_y$ và $\sin(2\pi y)\,\partial_y$ trên $T^2$, những trường nào là symplectic, và những trường nào là Hamilton? Tìm các hàm và các lớp.
:::

::: exercise exr:hflw-linear-bracket {level=1}
Với $a \in \mathbb{R}^{2n}$ cho $f_a(z) = a \cdot z$. Chứng tỏ rằng $\{f_a, f_b\} = \omega_0(a, b)$. Chứng tỏ rằng các hàm $f_a + c$ với $c \in \mathbb{R}$ tạo thành một đại số Lie. Những phần tử nào của nó có móc bằng $0$ với mọi phần tử khác?
:::

::: exercise exr:hflw-rotation-center {level=1}
Tìm một hàm trên $\mathbb{R}^2$ có dòng tại thời điểm $1$ là phép quay ngược chiều kim đồng hồ một góc $\alpha$ quanh điểm $c$.
:::

::: exercise exr:hflw-sphere-linear {level=1}
Trên $S^2$ với dạng diện tích của nó, cho $F(u) = n \cdot u$ và $G(u) = m \cdot u$. Tìm $X_F$ và $\{F, G\}$.
:::

::: exercise exr:hflw-normalization {level=2}
1. Chứng tỏ rằng hai hàm $H_t$ và $K_t$ có cùng dòng khi và chỉ khi $H_t - K_t$ là hằng địa phương với mỗi $t$.
2. Cho $M$ liên thông. Điều kiện nào chọn ra đúng một hàm cho mỗi dòng Hamilton nếu $M$ là đa tạp đóng, và điều kiện nào nếu $M$ không compact?
:::

::: exercise exr:hflw-simply-connected {level=2}
Cho $M$ đóng và đơn liên. Chứng tỏ rằng mỗi phép đẳng luân qua các vi phôi symplectic là một dòng Hamilton, và $\operatorname{Symp}_0(M) = \operatorname{Ham}(M)$.
:::

::: exercise exr:hflw-casimir-symplectic {level=2}
Cho $f$ là một hàm trên một đa tạp symplectic với $\{f, g\} = 0$ với mọi $g$. Chứng tỏ rằng $f$ là hằng địa phương. Chỉ thử các hàm $g$ có giá compact thì có đủ không?
:::

::: exercise exr:hflw-double-speed {level=2}
Cho $H$ có giá compact. Hàm nào có dòng $\varphi_H^{2t}$ với $0 \le t \le \frac12$? Tìm một hàm trên $[0, 1] \times M$ có ánh xạ cuối $\varphi_H \circ \varphi_H$, trước hết với $H$ không phụ thuộc vào $t$ rồi với mọi $H$.
:::

::: exercise exr:hflw-dehn-twist {level=2}
Cho $D(x, y) = (x + y, y)$ trên $T^2$.

1. Chứng tỏ rằng $D$ là một vi phôi symplectic và không đẳng luân với ánh xạ đồng nhất. Vậy nó không có thông lượng.
2. Chứng tỏ rằng cùng công thức đó trên $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ là ánh xạ cuối của một dòng. Vì sao dòng này không hạ xuống $T^2$?
:::

::: exercise exr:hflw-half-disc {level=2}
Cho $C \subset S^2$ là một đường cong đóng trơn là biên của một đĩa đóng có diện tích $2\pi$. Chứng tỏ rằng $\varphi(C) \cap C \ne \emptyset$ với mỗi vi phôi symplectic $\varphi$ của $S^2$. Chứng tỏ rằng một phép quay dời chỏm $h \ge h_0$ với $h_0 > 0$ ra khỏi chính nó.
:::

::: exercise exr:hflw-affine-group {level=2}
Đại số Lie của nhóm các ánh xạ $x \mapsto ux + v$ với $u > 0$ có một cơ sở $A, B$ với $[A, B] = B$. Cho $a, b$ là các hàm tuyến tính mà $A, B$ xác định trên $\mathfrak{g}^*$. Tìm móc Lie-Poisson, hạng tại mỗi điểm, dạng symplectic với $b > 0$, và mọi hàm Casimir.
:::

::: exercise exr:hflw-so3-casimir {level=2}
Chứng tỏ rằng các hàm Casimir của móc @eq:hflw-so3 là các hàm trơn chỉ phụ thuộc vào $|\eta|$.
:::

::: exercise exr:hflw-conjugate {level=3}
Cho $df_x \ne 0$ tại một điểm $x$ của một đa tạp symplectic. Chứng tỏ rằng có một hàm $g$ ở gần $x$ với $\{f, g\} = 1$. Chứng tỏ rằng $f = p$ trên $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ không có hàm $g$ nào như vậy trên cả hình trụ.
:::

::: exercise exr:hflw-annulus {level=3}
Trên $M = \mathbb{R}/\mathbb{Z} \times \mathbb{R}$ với $\omega = dq \wedge dp$ cho $\varphi_t(q, p) = (q + tf(p), p)$, trong đó $f$ có giá compact. Chứng tỏ rằng $\varphi_1 \in \operatorname{Ham}(M)$ kéo theo $\int f\,dp = 0$. Để làm điều này, hãy tính diện tích mà cung $q = 0$, $|p| \le R$ quét trong một phép đẳng luân, và chứng tỏ rằng nó chỉ phụ thuộc vào ánh xạ cuối.
:::

::: exercise exr:hflw-torus-pairs {level=3}
1. Chứng tỏ rằng với $x_1 \ne x_2$ và $y_1 \ne y_2$ trong $T^2$ có một $\varphi \in \operatorname{Ham}(T^2)$ với $\varphi(x_i) = y_i$.
2. Cho $\tau$ là một phép tịnh tiến của $T^2$ và $F$ là một tập hữu hạn. Chứng tỏ rằng có một $\varphi \in \operatorname{Ham}(T^2)$ trùng với $\tau$ ở gần $F$. Vì sao điều này không mâu thuẫn với @thm:hflw-torus-translation?
:::

::: exercise exr:hflw-small-period {level=4 source=busenbergfishermartelli1986}
1. Cho $X$ là một trường trên $\mathbb{R}^m$ với $|X(x) - X(y)| \le L|x - y|$. Chứng tỏ rằng mỗi quỹ đạo đóng không phải là một điểm có chu kỳ $T \ge 2\pi/L$. Với một hàm tuần hoàn có trung bình $0$, trước hết hãy chứng minh $\int_0^T |y|^2\,dt \le \bigl( \frac{T}{2\pi} \bigr)^2 \int_0^T |y'|^2\,dt$.
2. Trên $\mathbb{R}^4$ cho $H = \pi\bigl( \frac{|z_1|^2}{a_1} + \frac{|z_2|^2}{a_2} \bigr)$ với $0 < a_1 \le a_2$. Chứng tỏ rằng mức $H = 1$ không có quỹ đạo đóng nào với chu kỳ nhỏ hơn $a_1$, và $a_1$ là một chu kỳ.
3. Cho $a_1/a_2$ vô tỉ. Mức này có bao nhiêu quỹ đạo đóng?
:::

::: exercise exr:hflw-rigid-orbits {level=2 compute=true}
Công thức trung điểm ẩn thay $\eta' = X(\eta)$ bằng $\eta_{k+1} - \eta_k = \delta\,X\bigl( \frac12(\eta_k + \eta_{k+1}) \bigr)$. Chứng tỏ rằng với vật rắn, công thức này giữ nguyên $|\eta|^2$ và $H$. Viết một chương trình cho các mômen $1, 2, 3$, và kiểm tra cả hai tích phân đầu với sai số đến $10^{-10}$ qua $20000$ bước. Tìm chu kỳ của quỹ đạo đi qua $(\varepsilon, \sqrt{1 - \varepsilon^2}, 0)$ với $\varepsilon = 0.1, 0.01, 0.001$.
:::

::: exercise exr:hflw-lean-jacobi {level=2 lean=true}
Trên $\mathbb{R}^3$ các hàm tuyến tính $x, y, z$ có móc $\{x, y\}(\eta) = \eta \cdot (x \times y)$. Chứng minh đồng nhất thức Jacobi cho chúng.

```lean
example (η x y z : Fin 3 → ℝ) :
    η ⬝ᵥ (x ⨯₃ (y ⨯₃ z) + y ⨯₃ (z ⨯₃ x) + z ⨯₃ (x ⨯₃ y)) = 0 := by
  sorry
```
:::
