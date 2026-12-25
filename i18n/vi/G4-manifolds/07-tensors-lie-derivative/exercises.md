---
title: Bài tập
source: content/G4-manifolds/07-tensors-lie-derivative/exercises.md
source_hash: "4a92b872"
translator: agent
reviewed_by: ""
---

::: exercise exr:tlie-dtheta-components {level=1}
Cho $\eta = x \, dy - y \, dx$ trên $\mathbb{R}^2$. Tìm các thành phần của $\eta$ trong tọa độ cực $(r, t)$, với $x = r\cos t$ và $y = r\sin t$. Tính $\eta(X)$ cho trường quay $X = -y \, \partial_x + x \, \partial_y$ và cho trường co giãn $x \, \partial_x + y \, \partial_y$. $\eta$ có phải là vi phân của một hàm không?
:::

::: exercise exr:tlie-equator-length {level=1}
Dùng mêtric tròn @eq:tlie-round-metric trong bản đồ chiếu nổi để tính độ dài của đường cong $c(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$. Đó là đường cong nào trên $S^2$? Sau đó tính độ dài của $c_\rho(t) = (\rho\cos t, \rho\sin t)$, và tìm $\rho$ cho độ dài lớn nhất.
:::

::: exercise exr:tlie-lie-function {level=1}
Cho $X = x \, \partial_x + 2y \, \partial_y$ trên $\mathbb{R}^2$ và $f = x^2 y$. Tìm dòng của $X$, tính $\theta_t^* f = f \circ \theta_t$, và kiểm tra rằng đạo hàm của nó tại $t = 0$ là $Xf$. Sau đó tính $\theta_t^*(dx \otimes dy)$ và $\mathcal{L}_X(dx \otimes dy)$.
:::

::: exercise exr:tlie-polar-metric {level=1}
Trên mặt phẳng bỏ đi một tia, mêtric Euclid là $dr^2 + r^2 \, dt^2$ theo @eq:tlie-polar-metric.

1. Tìm các đẳng cấu nhạc trong các tọa độ này: tính $(\partial_r)^\flat$, $(\partial_t)^\flat$, $(dr)^\sharp$ và $(dt)^\sharp$.
2. Dùng @eq:tlie-gradient-coordinates để chứng minh rằng $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$.
3. Tính $\operatorname{grad} t$, và so sánh nó với công thức của gradient Euclid của góc.
:::

::: exercise exr:tlie-round-stereo {level=2}
Bản đồ nam $\varphi_S$ của $S^2$ có $\varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \mathbf{u}/|\mathbf{u}|^2$.

1. Chứng minh rằng mêtric tròn trong bản đồ nam lại là $4(dw_1^2 + dw_2^2)/(1 + |\mathbf{w}|^2)^2$. Dùng phép đối xứng $(x, y, z) \mapsto (x, y, -z)$ của $S^2$.
2. Kiểm tra kết quả bằng công thức đổi thành phần @eq:tlie-change-of-components cho phép nghịch đảo $\mathbf{w} = \mathbf{u}/|\mathbf{u}|^2$.
:::

::: exercise exr:tlie-torus-metric {level=2}
Cho $\mathbf{x}(u, v) = ((a + b\cos v)\cos u, (a + b\cos v)\sin u, b\sin v)$ với $a > b > 0$.

1. Suy ra mêtric @eq:tlie-torus-metric của mặt xuyến tròn xoay.
2. Diện tích của một miền trong một bản đồ là $\int \sqrt{\det(g_{ij})} \, du \, dv$. Chứng minh rằng mặt xuyến có diện tích $4\pi^2 ab$.
3. Tính độ dài của đường tròn ngoài $v = 0$, của đường tròn trong $v = \pi$ và của các đường tròn $u = \text{const}$.
:::

::: exercise exr:tlie-angle-closed {level=2}
Cho $\omega$ và $\iota$ như trong @prop:tlie-angle-form, và cho $c(t) = (\cos t, \sin t)$ với $t \in [0, 2\pi]$.

1. Chứng minh rằng mỗi trường đối vectơ trơn $\eta$ trên $S^1$ bằng $h \, \iota^*\omega$ với một hàm trơn $h$ duy nhất trên $S^1$.
2. Đặt $k = \frac{1}{2\pi} \int_c \eta$. Chứng minh rằng $\eta - k \, \iota^*\omega = df$ với một hàm trơn $f$ nào đó trên $S^1$.
3. Kết luận rằng $\eta$ bằng $df$ với một $f$ trơn khi và chỉ khi $\int_c \eta = 0$.
:::

::: exercise exr:tlie-bracket-translation {level=2}
1. Cho $X = \partial_x$ trên $\mathbb{R}^n$, với dòng $\theta_t(\mathbf{x}) = \mathbf{x} + t\mathbf{e}_1$. Chứng minh rằng $(\theta_t^* Y)(\mathbf{x}) = Y(\mathbf{x} + t\mathbf{e}_1)$ với mỗi trường $Y$, nên $\mathcal{L}_X Y = \partial Y/\partial x$. Kiểm tra điều này bằng $[X, Y] = DY \cdot X - DX \cdot Y$.
2. Cho $X = -y \, \partial_x + x \, \partial_y$ và $Y = \partial_x$ trên $\mathbb{R}^2$, như trong @fig:tlie-lie-derivative. Tính $\theta_t^* Y$, lấy đạo hàm tại $t = 0$, và so sánh với $[X, Y]$.
:::

::: exercise exr:tlie-sphere-gradient {level=2}
Cho $h(x, y, z) = z$ trên mặt cầu tròn $S^2$. Viết $h$ trong bản đồ chiếu nổi $\varphi_N$, và dùng @eq:tlie-gradient-coordinates để chứng minh rằng $\operatorname{grad} h = u \, \partial_u + v \, \partial_v$. Kiểm tra kết quả bằng @prop:tlie-gradient-height tại cực nam.
:::

::: exercise exr:tlie-metric-exists {level=3}
Cho $M$ là một đa tạp compact.

1. Dùng định lý Whitney (@thm:pou-whitney) để nhúng $M$ vào một $\mathbb{R}^N$ nào đó, và chứng minh rằng mêtric cảm sinh là một mêtric Riemann trên $M$.
2. Chứng minh rằng các mêtric Riemann trên một đa tạp bất kỳ tạo thành một nón lồi: nếu $g_1$ và $g_2$ là các mêtric và $s, t \ge 0$ không đồng thời bằng $0$, thì $s g_1 + t g_2$ là một mêtric.
3. Tập mọi trường $2$-tensor đối xứng nửa xác định dương tại mỗi điểm có đóng với phép cộng không? Tập mọi trường $2$-tensor đối xứng không suy biến có đóng với phép cộng không?
:::

::: exercise exr:tlie-sphere-distance {level=3}
Cho $\mathbf{p}, \mathbf{q} \in S^2$. Chứng minh rằng $d_g(\mathbf{p}, \mathbf{q}) = \arccos(\mathbf{p} \cdot \mathbf{q})$ với mêtric tròn.

1. Cung đường tròn lớn từ $\mathbf{p}$ đến $\mathbf{q}$ có độ dài này, nên $d_g(\mathbf{p}, \mathbf{q}) \le \arccos(\mathbf{p} \cdot \mathbf{q})$.
2. Cho $f(\mathbf{x}) = \arccos(\mathbf{p} \cdot \mathbf{x})$ trên $S^2 \setminus \{\pm\mathbf{p}\}$. Chứng minh rằng $\lvert \operatorname{grad} f \rvert_g = 1$.
3. Với một đường cong trơn từng khúc $\gamma$ từ $\mathbf{p}$ đến $\mathbf{q}$, chứng minh rằng $L_g(\gamma) \ge f(\mathbf{q}) - f(\mathbf{p})$. Cẩn thận tại các thời điểm $\gamma$ đi qua $\pm\mathbf{p}$.
:::

::: exercise exr:tlie-killing-stereo {level=3}
Trong bản đồ chiếu nổi, mêtric tròn là $g = \lambda \, (du^2 + dv^2)$ với $\lambda = 4/D^2$ và $D = 1 + u^2 + v^2$. Cho $X = uv \, \partial_u + \frac12 (1 - u^2 + v^2) \, \partial_v$, chính là $L_x$ trong bản đồ này.

1. Chứng minh rằng $DX = \begin{pmatrix} v & u \\ -u & v \end{pmatrix}$ và $X\lambda = -8v/D^2$.
2. Chứng minh rằng với một mêtric $\lambda \bar{g}$, phương trình Killing @eq:tlie-killing-equation là $(X\lambda) \, \delta_{ij} + \lambda (\partial_i X^j + \partial_j X^i) = 0$.
3. Kết luận rằng $X$ là một trường Killing, không dùng @thm:tlie-killing-sphere.
:::

::: exercise exr:tlie-tori-not-isometric {level=3}
Chứng minh rằng xuyến dẹt @eq:tlie-flat-torus và mặt xuyến tròn xoay @eq:tlie-torus-metric không đẳng cự, với mọi $a > b > 0$.

1. Chứng minh rằng mỗi điểm của xuyến dẹt có một lân cận đẳng cự với một tập mở của $\mathbb{R}^2$.
2. Dùng Theorema Egregium (@thm:egr-theorema-egregium) để chứng minh rằng mặt xuyến tròn xoay không có lân cận như vậy quanh một điểm của đường tròn ngoài $v = 0$.
3. Giải thích vì sao cùng lập luận đó không dùng được cho các đường tròn $v = \pm\pi/2$.
:::

::: exercise exr:tlie-killing-bracket {level=3}
Cho $X$ và $Y$ là các trường vectơ trơn và $A$ là một trường tensor hiệp biến trơn.

1. Dùng @eq:tlie-lie-formula và đồng nhất thức Jacobi của @thm:vff-bracket-jacobi để chứng minh rằng $\mathcal{L}_{[X, Y]} A = \mathcal{L}_X \mathcal{L}_Y A - \mathcal{L}_Y \mathcal{L}_X A$.
2. Kết luận rằng móc của hai trường Killing là một trường Killing.
3. Kiểm tra kết quả cho các trường Killing $\partial_x$ và $-y \, \partial_x + x \, \partial_y$ của $\mathbb{R}^2$.
:::

::: exercise exr:tlie-riemann {level=4 source=riemann1868}
Đọc bài giảng của Riemann *Ueber die Hypothesen, welche der Geometrie zu Grunde liegen* [@riemann1868], trình bày năm 1854 và được in sau khi ông mất. Riemann mô tả một đa tạp $n$ chiều như thế nào? Ông đề xuất đo độ dài của một đường như thế nào, và vì sao ông chọn căn bậc hai của một dạng toàn phương theo các vi phân? Ông nói gì về độ đo độ cong, và ông cần bao nhiêu số tại mỗi điểm?
:::

::: exercise exr:tlie-killing {level=4 source=killing1892}
Đọc các phần trong *Ueber die Grundlagen der Geometrie* của Killing [@killing1892] về các chuyển động của một không gian có phần tử độ dài toàn phương. Các chuyển động vô cùng bé thỏa mãn hệ phương trình nào, và hệ đó liên hệ thế nào với @eq:tlie-killing-equation? Sau đó chứng minh cận sau. Trên một $n$-đa tạp Riemann liên thông, chứng minh rằng một trường Killing $X$ với $X(p) = 0$ và $DX(p) = 0$ trong một bản đồ tại $p$ thì bằng $0$. Kết luận rằng các trường Killing tạo thành một không gian có số chiều không quá $n(n + 1)/2$. Làm theo chứng minh của @prop:tlie-killing-plane: các đạo hàm cấp hai của $X$ được xác định bởi $X$ và $DX$.
:::

::: exercise exr:tlie-compute {level=2 compute=true}
Gói `examples/G4/metric` có `Length`, `ImageLength`, `LieFormula` và `LieFlow`, với các mêtric `RoundStereo` và `Euclid`.

1. Đường cong $c(t) = (\cos t, \frac12 \sin t)$, $0 \le t \le 2\pi$, là một elip trong bản đồ chiếu nổi. Tính độ dài của nó trên $S^2$ bằng `Length`, và độ dài của đường gấp khúc qua các ảnh $\psi(c(t_k))$ trong $\mathbb{R}^3$ bằng `ImageLength`. Hai kết quả có khớp nhau không?
2. Hai cách hội tụ nhanh đến mức nào? Tìm hệ số mà sai số giảm đi khi số bước tăng gấp đôi.
3. Tính phần tử lớn nhất của $\mathcal{L}_X g$ cho mêtric tròn trên lưới của $[-2, 2]^2$ với bước $0.5$, cho $X = L_x$ và cho trường co giãn $u \, \partial_u + v \, \partial_v$. Dùng cả `LieFormula` lẫn `LieFlow`. Trường nào là trường Killing?
:::

::: exercise exr:tlie-lean {level=2 lean=true}
Trong Mathlib, `Bundle.RiemannianMetric E` là một họ các tích trong `g.inner b` trên các thớ `E b` của một phân thớ vectơ. Mỗi tích trong là một ánh xạ song tuyến tính liên tục, đối xứng và xác định dương. Hai trường kỹ thuật đòi hỏi rằng nó cho tôpô của thớ. Chứng minh rằng hai lần một mêtric Riemann là một mêtric Riemann.

```lean
example {B : Type*} [TopologicalSpace B] {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    {E : B → Type*} [TopologicalSpace (Bundle.TotalSpace F E)]
    [∀ b, TopologicalSpace (E b)] [∀ b, AddCommGroup (E b)] [∀ b, Module ℝ (E b)]
    [∀ b, IsTopologicalAddGroup (E b)] [∀ b, ContinuousConstSMul ℝ (E b)]
    [FiberBundle F E] [VectorBundle ℝ F E] (g : Bundle.RiemannianMetric E) :
    ∃ g' : Bundle.RiemannianMetric E, ∀ b (v w : E b), g'.inner b v w = 2 * g.inner b v w := by
  sorry
```
:::

::: lean exr:tlie-lean
:::
