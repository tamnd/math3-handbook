---
title: Bài tập
source: content/G4-manifolds/08-forms-on-manifolds/exercises.md
source_hash: "9874de1e"
translator: agent
reviewed_by: ""
---

::: exercise exr:dfm-wedge-compute {level=1}
Tính các tích ngoài sau trên $\mathbb{R}^3$ và trên $\mathbb{R}^4$ bằng @eq:dfm-wedge và các quy tắc của @sec:dfm-alternating.

1. $(dx + dy) \wedge (dx - dy)$.
2. $(dx + 2 \, dy + dz) \wedge (dy - dz)$.
3. $(dx \wedge dy + dz \wedge dw) \wedge (dx \wedge dy + dz \wedge dw)$ trên $\mathbb{R}^4$ với các tọa độ $(x, y, z, w)$.
:::

::: exercise exr:dfm-wedge-eval {level=1}
Cho $\alpha = dx \wedge dy + 3 \, dy \wedge dz$ trên $\mathbb{R}^3$, và cho $u = (1, 0, 2)$ và $v = (0, 1, 1)$.

1. Tính $\alpha(u, v)$ bằng @eq:dfm-wedge-det.
2. Tìm vectơ $n$ sao cho $\alpha(u, v) = n \cdot (u \times v)$ với mọi $u$ và $v$, và dùng nó để kiểm tra giá trị ở phần 1.
3. Tìm hai vectơ $u$, $v$ không song song với $\alpha(u, v) = 0$. Mọi mặt phẳng như vậy có điểm chung gì?
:::

::: exercise exr:dfm-interior {level=1}
Tính các phép nhân trong sau bằng @eq:dfm-interior-covectors.

1. $i_X(dx \wedge dy)$ với $X = \partial_x$, và với trường quay $X = -y \, \partial_x + x \, \partial_y$.
2. $i_X(dx \wedge dy \wedge dz)$ với $X = \partial_x$ và với $X = x \, \partial_x + y \, \partial_y + z \, \partial_z$.
3. Kiểm tra $i_X i_X (dx \wedge dy \wedge dz) = 0$ với trường thứ hai của phần 2.
:::

::: exercise exr:dfm-polar-pullback {level=1}
Cho $P(r, t) = (r \cos t, r \sin t)$. Tính $P^*(x \, dy - y \, dx)$, $P^*(x \, dx + y \, dy)$ và $P^*(dx \wedge dy)$ bằng các quy tắc của @sec:dfm-pullback. Kiểm tra kết quả cuối cùng bằng @prop:dfm-top-pullback.
:::

::: exercise exr:dfm-curl-grad {level=2}
Dùng @eq:dfm-grad-curl-div để chứng tỏ rằng $d(df) = 0$ với một hàm $f$ trên một tập mở của $\mathbb{R}^3$ chính là đẳng thức $\operatorname{curl} \operatorname{grad} f = 0$. Sau đó chứng tỏ rằng $d(d\omega) = 0$ với một $1$-dạng $\omega$ chính là đẳng thức $\operatorname{div} \operatorname{curl} F = 0$. Kiểm tra cả hai đẳng thức với $f = x^2 y z$ và với $F = (yz, xz^2, x^3)$.
:::

::: exercise exr:dfm-angle-not-exact {level=2}
Cho $d\theta = (x \, dy - y \, dx)/(x^2 + y^2)$ trên $\mathbb{R}^2 \setminus \{0\}$.

1. Chứng tỏ rằng $d\theta$ đóng.
2. Cho $c(s) = (0.2 + 1.3 \cos s, -0.1 + 0.9 \sin s)$ là vòng $A$ của @fig:dfm-angle. Giả sử $d\theta = df$ với một hàm $f$ nào đó. Chứng tỏ rằng $\int_0^{2\pi} (c^* d\theta) = 0$, và giải thích vì sao hình vẽ mâu thuẫn với điều này.
3. Vòng $B$ của hình vẽ nằm trong nửa mặt phẳng $x > 0$. Tìm một hàm $f$ trên nửa mặt phẳng đó với $df = d\theta$, và giải thích vì sao tích phân trên $B$ bằng $0$.
:::

::: exercise exr:dfm-sphere-stereo {level=2}
Bản đồ nam $\varphi_S(x, y, z) = (x, y)/(1 + z)$ của $S^2$ có ánh xạ ngược $\psi_S(w) = (2w_1, 2w_2, 1 - \lvert w \rvert^2)/(1 + \lvert w \rvert^2)$.

1. Tính $\psi_S^*\omega$ tại $w = 0$, trong đó $\psi_S(0)$ là cực bắc.
2. Chứng tỏ rằng $\psi_S^*\omega = 4 (1 + \lvert w \rvert^2)^{-2} \, dw_1 \wedge dw_2$ tại mọi điểm. Dùng ánh xạ chuyển $w = u/\lvert u \rvert^2$, @eq:dfm-area-stereo và @prop:dfm-top-pullback.
3. Giải thích sự đổi dấu giữa hai bản đồ.
:::

::: exercise exr:dfm-cartan-functions {level=2}
1. Kiểm tra công thức Cartan @eq:dfm-cartan cho một hàm $f$ và cho vi phân $df$ của nó.
2. Cho $X = -y \, \partial_x + x \, \partial_y$ trên $\mathbb{R}^2$. Tính $\mathcal{L}_X(x \, dy)$ bằng công thức Cartan và bằng @eq:dfm-lie-coordinates.
3. Tính $\mathcal{L}_X(dx \wedge dy)$ với cùng trường đó, và nói xem kết quả có ý nghĩa gì đối với dòng.
:::

::: exercise exr:dfm-pendulum {level=2}
Cho $H = \frac12 p^2 - \cos q$ trên mặt trụ $T^*S^1$ với $\omega = dq \wedge dp$.

1. Tính $X_H$ từ @eq:dfm-hamiltonian, và kiểm tra $X_H H = 0$.
2. Chứng tỏ rằng $H = 2k^2 - 1$ trên đường cong $q = 2 \arcsin(k \sin s)$, $p = 2k \cos s$ với $0 < k < 1$, và rằng $H = 1$ trên $p = \pm 2 \cos(q/2)$.
3. Tìm các không điểm của $X_H$ trên mặt trụ, và giá trị của $H$ tại mỗi không điểm.
4. Trên $S^2$ với dạng diện tích, tìm $X_H$ với $H = x$.
:::

::: exercise exr:dfm-torus-forms {level=2}
Trên mặt xuyến $T^2$ với các góc $(\theta, \varphi)$, ánh xạ $F(\theta, \varphi) = (2\theta + \varphi, \theta + \varphi)$ được xác định tốt.

1. Tính $F^*d\theta$, $F^*d\varphi$ và $F^*(d\theta \wedge d\varphi)$.
2. Chứng tỏ rằng $a \, d\theta + b \, d\varphi$ chỉ khớp khi $a = b = 0$. Dùng các đường tròn $\varphi = 0$ và $\theta = 0$.
3. $F^*d\theta$ có khớp không? $F$ có phải là một vi phôi không?
:::

::: exercise exr:dfm-prove-d {level=3}
Bài tập này cho một chứng minh thứ hai của phần tồn tại trong @thm:dfm-exterior-derivative, và một cách kiểm tra @prop:dfm-invariant-formula.

1. Với một bản đồ $(U, \varphi)$, định nghĩa $d_\varphi \omega = \varphi^* \, d\big( (\varphi^{-1})^* \omega \big)$ trên $U$, với $d$ của N2 trên $\varphi(U)$. Dùng @thm:pullback-commutes-d để chứng tỏ rằng $d_\varphi \omega = d_{\tilde\varphi} \omega$ trên phần giao của hai bản đồ.
2. Chứng tỏ rằng vế phải của @eq:dfm-invariant-formula là $C^\infty(M)$-tuyến tính theo $Y$: nó không thay đổi khi thay $Y$ bởi $fY$, ngoại trừ thừa số $f$.
3. Giải thích vì sao phần 2 và tính phản đối xứng theo $X$, $Y$ cho thấy vế phải là một $2$-dạng.
:::

::: exercise exr:dfm-prove-cartan {level=3}
1. Kiểm tra công thức Cartan cho $f \, dg$ trực tiếp từ các quy tắc của $\mathcal{L}_X$, @eq:dfm-interior-antiderivation và $d^2 = 0$.
2. Chứng tỏ rằng $\mathcal{L}_X i_Y - i_Y \mathcal{L}_X = i_{[X, Y]}$ trên các dạng. Trước hết kiểm tra trên các hàm và trên các dạng $df$, sau đó dùng việc cả hai vế đều có tính địa phương và đều là phản đạo hàm bậc $-1$.
3. Chứng tỏ rằng $\mathcal{L}_X \mathcal{L}_Y - \mathcal{L}_Y \mathcal{L}_X = \mathcal{L}_{[X, Y]}$ trên các dạng.
:::

::: exercise exr:dfm-gauge {level=3}
Cho $A = -\phi \, dt + A_x \, dx + A_y \, dy + A_z \, dz$ trên $\mathbb{R}^4$, và $F = dA$.

1. Tính $dA$, và đọc ra $B = \operatorname{curl} \vec{A}$ và $E = -\nabla \phi - \partial_t \vec{A}$.
2. Dùng $d(dA) = 0$ và @prop:dfm-maxwell để chứng tỏ rằng $E$ và $B$ này thỏa hai phương trình Maxwell thuần nhất. Bạn đã dùng những đẳng thức nào của giải tích vectơ?
3. Chứng tỏ rằng $A + df$ cho cùng $E$ và $B$, và viết ra sự thay đổi của $\phi$ và $\vec{A}$.
4. Tìm một thế cho các trường hằng $E = (0, 0, 1)$ và $B = (0, 0, 2)$.
:::

::: exercise exr:dfm-canonical-nondegenerate {level=3}
1. Cho $\tilde{q}$ là một bản đồ thứ hai của $M$, và $\tilde{p}$ là các động lượng của bản đồ chính tắc của $T^*M$ mà nó sinh ra. Chứng tỏ rằng $\tilde{p}_j = \sum_i p_i \, \partial q^i / \partial \tilde{q}^j$, và kiểm tra trực tiếp $\sum_j \tilde{p}_j \, d\tilde{q}^j = \sum_i p_i \, dq^i$.
2. Cho $\omega$ là một $2$-dạng trên một không gian vectơ có số chiều $2n$. Chứng tỏ rằng nếu $\omega^n \ne 0$, thì $\omega$ không suy biến.
3. Dùng phần 2 và @eq:dfm-canonical để cho một chứng minh thứ hai rằng $-d\lambda$ không suy biến.
:::

::: exercise exr:dfm-cartan1899 {level=4 source=cartan1899}
Bài toán Pfaff hỏi số hàm ít nhất mà qua đó một $1$-dạng có thể viết được. Bài báo năm 1899 của Cartan đã giải bài toán này bằng đạo hàm ngoài. Một dạng $\alpha = f \, dg$ cần hai hàm.

1. Chứng tỏ rằng $\alpha \wedge d\alpha = 0$ khi $\alpha = f \, dg$.
2. Cho $\alpha = dz - p \, dx$ trên $\mathbb{R}^3$ với các tọa độ $(x, z, p)$. Tính $d\alpha$ và $\alpha \wedge d\alpha$, và kết luận rằng $\alpha$ không có dạng $f \, dg$ trên bất kỳ tập mở nào.
3. Tìm các hàm sao cho $\alpha = dg_1 + f \, dg_2$.
4. Đọc các mục đầu của [@cartan1899]. Cartan viết dạng dẫn xuất của một biểu thức Pfaff như thế nào?
:::

::: exercise exr:dfm-maxwell1865 {level=4 source=maxwell1865}
Cho $E = (\cos(z - t), 0, 0)$ và $B = (0, \cos(z - t), 0)$.

1. Kiểm tra $dF = 0$ và $d{\star}F = 0$ với dạng trường của chúng, bằng @eq:dfm-maxwell-df và @eq:dfm-minkowski-star.
2. Chứng tỏ rằng trong một miền với $\rho = 0$ và $J = 0$, mỗi thành phần của $E$ thỏa phương trình sóng $\partial_t^2 E = \Delta E$. Dùng $\operatorname{curl} \operatorname{curl} = \nabla \operatorname{div} - \Delta$.
3. Trong [@maxwell1865], Phần VI, Maxwell dẫn ra các sóng như vậy và so sánh tốc độ của chúng với tốc độ ánh sáng. Ông so sánh những con số nào?
:::

::: exercise exr:dfm-compute {level=2 compute=true}
Gói `examples/G4/forms` lưu một dạng trên $\mathbb{R}^n$ như một ánh xạ từ các tập chỉ số đến các đa thức (@alg:dfm-exterior-algebra, @alg:dfm-d).

1. Dựng $w = x_1 x_2 \, dx_3 + x_4^2 \, dx_1$ trên $\mathbb{R}^4$ bằng `NewForm` và `Plus`, và in ra `w.D()` và `w.D().D()`. Kiểm tra kết quả thứ nhất bằng tay.
2. Dùng `RandomForm` để thử $d \circ d = 0$ trên $200$ dạng ngẫu nhiên có bậc từ $0$ đến $3$ trên $\mathbb{R}^4$, với các hệ số có bậc không quá $4$.
3. Dùng `Lie`, `Interior` và `D` để thử công thức Cartan trên $100$ dạng ngẫu nhiên có bậc từ $0$ đến $4$, với các trường đa thức ngẫu nhiên.
4. Tính $\omega \wedge \omega$ với $\omega = dx_1 \wedge dx_3 + dx_2 \wedge dx_4$, và so sánh nó với @eq:dfm-canonical.
:::

::: exercise exr:dfm-lean {level=2 lean=true}
Trong Mathlib, một $k$-dạng trên một không gian định chuẩn $E$ là một ánh xạ `E → E [⋀^Fin k]→L[ℝ] ℝ` vào các ánh xạ thay phiên liên tục, và `extDeriv` là đạo hàm ngoài của nó. Chứng minh rằng $d \circ d = 0$ với một dạng lớp $C^2$.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) (hω : ContDiff ℝ 2 ω) :
    extDeriv (extDeriv ω) = 0 := by
  sorry
```
:::

::: lean exr:dfm-lean
:::
