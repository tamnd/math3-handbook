---
title: "Bài tập"
source: content/G16-symplectic-geometry/08-contact-manifolds/exercises.md
source_hash: "b3d96c26"
translator: agent
reviewed_by: ""
---

::: exercise exr:cntc-first-form {level=1}
Chứng tỏ rằng $\alpha = dz + x \, dy$ là một dạng tiếp xúc trên $\mathbb{R}^3$. Tìm trường Reeb của nó, và tìm một ánh xạ tuyến tính kéo lùi $dz - p \, dq$ thành $\alpha$.
:::

::: exercise exr:cntc-torus-reeb {level=1}
Lấy dạng $\alpha_1$ của @ex:cntc-torus. Tìm các chu kỳ nhỏ nhất của các quỹ đạo Reeb trên các mặt xuyến $z = 0$, $z = \frac18$ và $z = \frac{1}{2\pi}$.
:::

::: exercise exr:cntc-constant-factor {level=1}
Cho $f \ne 0$ là một hằng số. $\xi$, trường Reeb, các chu kỳ của các quỹ đạo đóng của nó và dạng $\alpha \wedge (d\alpha)^n$ thay đổi như thế nào khi $\alpha$ được thay bằng $f\alpha$?
:::

::: exercise exr:cntc-two-points {level=1}
Cho hai điểm của $(\mathbb{R}^3, dz - p \, dq)$ có các giá trị $q$ khác nhau. Nối chúng bằng một đường cong Legendre mà hình chiếu front của nó là đồ thị của một đa thức có bậc nhiều nhất là $3$. Có thể làm gì nếu các giá trị $q$ bằng nhau?
:::

::: exercise exr:cntc-orientable {level=2}
Cho $\xi$ là một trường siêu phẳng trên một đa tạp có số chiều $4k + 3$, mà ở gần mỗi điểm là hạt nhân của một dạng tiếp xúc. Các dạng này không nhất thiết khớp với nhau. Chứng tỏ rằng đa tạp định hướng được.
:::

::: exercise exr:cntc-exact {level=2}
Chứng tỏ rằng một phép symplectic hóa không có đa tạp con symplectic đóng nào có số chiều dương. Vì sao dạng của nó không đi xuống được thương của $\mathbb{R} \times N$ theo $s \mapsto s + 1$?
:::

::: exercise exr:cntc-jet {level=2}
Cho $\beta$ là một 1-dạng và $u$ là một hàm trên $Q$. Chứng tỏ rằng $\{(x, \beta_x, u(x))\}$ là một đa tạp con Legendre của $J^1Q = T^*Q \times \mathbb{R}$ khi và chỉ khi $\beta = du$.
:::

::: exercise exr:cntc-sphere-field {level=2}
Cho $S$ là mặt cầu $|z| = r$ trong $\mathbb{C}^{n+1}$.

1. Tìm trường Reeb của $i_Z\omega_0$ trên $S$ với $Z = \frac12z$, và các chu kỳ của nó.
2. Chứng tỏ rằng $\sum_j p_j\partial_{p_j}$ là một trường Liouville. Nó có hoành với $S$ không?
:::

::: exercise exr:cntc-tube {level=2}
Cho $0 < \rho < c$. Chứng tỏ rằng $S = \{(\pi|z_1|^2 - c)^2 + |z_2|^2 = \rho^2\}$ trong $\mathbb{C}^2$ vi phôi với $S^1 \times S^2$ và có kiểu tiếp xúc. Dùng các tọa độ $J = \pi|z_1|^2 - c$ và góc $\theta_1$ của $z_1$ tính theo vòng.
:::

::: exercise exr:cntc-friction {level=2}
Cho $V$ là một hàm của $q$ và $c > 0$. Tìm các phương trình chuyển động cho hàm Hamilton tiếp xúc $h = -(\frac12p^2 + V(q) + cz)$ trên $(\mathbb{R}^3, dz - p \, dq)$. Giải thích ý nghĩa của chúng cho con lắc $V = -\cos q$. Dòng nhân $\alpha_0$ và $h$ với những thừa số nào?
:::

::: exercise exr:cntc-stabilize {level=2}
Thay một đoạn nhỏ không có điểm lùi của một hình chiếu front bằng một đoạn răng cưa với hai điểm lùi và không có điểm bắt chéo. Chứng tỏ rằng $\operatorname{tb}$ giảm $1$ và $\operatorname{rot}$ thay đổi $1$ hoặc $-1$. Đoạn răng cưa nào cho dấu nào?
:::

::: exercise exr:cntc-rot-one {level=2}
Mô tả hình chiếu front của một nút tầm thường Legendre với $\operatorname{rot} = 1$. Một nút như vậy có thể có $\operatorname{tb} = -1$ không?
:::

::: exercise exr:cntc-no-contact-type {level=3}
Trên $T^4$ cho $\omega = dx_1 \wedge dx_2 + dx_3 \wedge dx_4$, và cho $S = \{x_4 = 0\}$. Chứng tỏ rằng mọi đường đặc trưng của $S$ là đóng, và $S$ không có kiểu tiếp xúc.
:::

::: exercise exr:cntc-rational {level=3}
Chứng tỏ rằng mỗi quỹ đạo Reeb trên $\partial E(1, 2)$ là đóng. Một quỹ đạo có chu kỳ nhỏ nhất $1$, và mọi quỹ đạo khác có chu kỳ nhỏ nhất $2$. Chứng tỏ rằng $z_1/z_2^2$ cho một song ánh từ tập các quỹ đạo khác đó đến $\mathbb{C}$. Vì sao không áp dụng được @thm:cntc-boothby-wang sau một phép co giãn?
:::

::: exercise exr:cntc-nondegenerate {level=3}
Cho $\varphi_t$ là dòng Reeb. Một quỹ đạo đóng qua $x$ với một chu kỳ $T$ là *không suy biến* nếu $d\varphi_T$ không có giá trị riêng $1$ trên $\xi_x$. Chứng tỏ rằng với dạng của @ex:cntc-sphere trên $S^3$, không có quỹ đạo đóng nào là không suy biến. Sau đó chứng tỏ rằng với mỗi $\varepsilon > 0$ có một hàm $f$ với $|f - 1| < \varepsilon$ sao cho mọi quỹ đạo đóng của $f\alpha$, với mọi chu kỳ của chúng, là không suy biến.
:::

::: exercise exr:cntc-torus-covers {level=4 source=geiges2006}
Cho $\alpha_k$ là các dạng của @ex:cntc-torus.

1. Chứng tỏ rằng các nâng của mọi $\alpha_k$ lên $\mathbb{R}^3$ là chuẩn: có một vi phôi của $\mathbb{R}^3$ kéo lùi $dz - p \, dq$ thành dạng nâng đó.
2. Chứng tỏ rằng $\alpha_k$ là dạng kéo lùi của $\alpha_1$ qua một phủ của $T^3$ có $k$ lá.
3. Chứng tỏ rằng với $k \ne l$ không có vi phôi nào của $T^3$ kéo lùi $\alpha_l$ thành $\alpha_k$.
4. Giữa các cấu trúc $\ker\alpha_k$ và $\ker\alpha_l$ cũng không có vi phôi tiếp xúc nào, một định lý mà ta chỉ phát biểu. Vì sao phần 3 không chứng minh điều đó?
:::

::: exercise exr:cntc-closed-orbits {level=2 compute=true}
Chạy phép tìm kiếm của @sec:cntc-weinstein với $\varepsilon = 0.1$ và $\varepsilon = 0.05$ từ các đường tròn $z_1 = z_2$ và $z_2 = iz_1$. Dùng $400$ bước của phương pháp Runge-Kutta cho một chu kỳ, và dừng khi cả sáu phương trình đúng với sai số đến $10^{-10}$. Chênh lệch giữa chu kỳ và $1 - \varepsilon m$ giảm bao nhiêu lần?
:::

::: exercise exr:cntc-lean {level=2 lean=true}
Tại một điểm có tọa độ $p$, cho $a$ là giá trị của $\alpha = dz - p \, dq$ và $b$ là giá trị của $d\alpha$, trên các vectơ có các tọa độ $(q, p, z)$. Chứng minh rằng $\alpha \wedge d\alpha$ khác $0$ trên ba vectơ độc lập.

```lean
example (p : ℝ) (u v w : Fin 3 → ℝ)
    (h : (Matrix.of ![u, v, w]).det ≠ 0) :
    let a := fun x : Fin 3 → ℝ => x 2 - p * x 0
    let b := fun x y : Fin 3 → ℝ => x 0 * y 1 - x 1 * y 0
    a u * b v w - a v * b u w + a w * b u v ≠ 0 := by
  sorry
```
:::
