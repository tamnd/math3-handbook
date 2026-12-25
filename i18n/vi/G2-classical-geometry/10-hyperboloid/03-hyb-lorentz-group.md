---
title: Nhóm Lorentz
source: content/G2-classical-geometry/10-hyperboloid/03-hyb-lorentz-group.md
source_hash: "2e4ee4ff"
translator: agent
reviewed_by: ""
---

Các chuyển động của mặt cầu là các ma trận trực giao. Các chuyển động của $\mathbf{H}^2$ là các ma trận giữ nguyên dạng Lorentz và tầng trên. Trong mục này ta chứng minh điều đó, và ta viết mỗi chuyển động thành tích của các phép phản xạ, như trong @sec:sph-isometries.

::: definition def:hyb-lorentz-group (Nhóm Lorentz)
**Nhóm Lorentz** $\mathrm{O}(2,1)$ là tập các ma trận thực $3 \times 3$ $A$ với $A^{\mathsf{T}} J A = J$. Tập con $\mathrm{O}^+(2,1)$ của nó gồm các ma trận $A$ trong $\mathrm{O}(2,1)$ với $A(\mathbf{H}^2) = \mathbf{H}^2$.
:::

::: lean def:hyb-lorentz-group
:::

Điều kiện này nói rằng $\langle A x, A y \rangle = \langle x, y \rangle$ với mọi $x$ và $y$. Nó cho $\det A = \pm 1$ và $A^{-1} = J A^{\mathsf{T}} J$, nên $\mathrm{O}(2,1)$ là một nhóm con của $\mathrm{GL}(3, \mathbb{R})$ (@def:grp-general-linear). Một ma trận thuộc nhóm này khi và chỉ khi các cột $c_i$ của nó thỏa $\langle c_i, c_j \rangle = \langle e_i, e_j \rangle$.

::: lemma lem:hyb-keep-sheet (Giữ nguyên tầng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $A$ thuộc $\mathrm{O}(2,1)$. Nếu $A$ biến một điểm của $\mathbf{H}^2$ vào $\mathbf{H}^2$, thì $A(\mathbf{H}^2) = \mathbf{H}^2$. Vậy $A$ thuộc $\mathrm{O}^+(2,1)$ khi và chỉ khi $a_{33} > 0$.
:::

::: proof
Cho $p$ và $A p$ nằm trong $\mathbf{H}^2$, và cho $x$ nằm trong $\mathbf{H}^2$. Khi đó $\langle A x, A x \rangle = -1$ và $\langle A x, A p \rangle = \langle x, p \rangle < 0$. Theo phần 2 của @thm:hyb-reverse-cauchy-schwarz, $A x$ nằm trong $\mathbf{H}^2$. Điều tương tự đúng với $A^{-1}$. Với khẳng định cuối, lấy $p = e_3$, ảnh của nó có tọa độ cuối là $a_{33}$.
:::

Hai họ ma trận làm ví dụ:
$$R_\theta = \begin{pmatrix} \cos \theta & -\sin \theta & 0 \\ \sin \theta & \cos \theta & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad B_t = \begin{pmatrix} \cosh t & 0 & \sinh t \\ 0 & 1 & 0 \\ \sinh t & 0 & \cosh t \end{pmatrix}.$$
Các cột của $B_t$ thỏa $\langle c_1, c_1 \rangle = \cosh^2 t - \sinh^2 t = 1$, $\langle c_3, c_3 \rangle = -1$ và $\langle c_1, c_3 \rangle = 0$, nên $B_t$ thuộc $\mathrm{O}^+(2,1)$. Nó biến $e_3$ thành $p(t)$, và các công thức cộng cho $B_s B_t = B_{s + t}$. Vật lý gọi $B_t$ là một phép tăng tốc (boost).

::: lemma lem:hyb-transitive (Nhóm đưa mỗi điểm tới mỗi điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nhóm $\mathrm{O}^+(2,1)$ tác động trên $\mathbf{H}^2$ (@def:act-action), và quỹ đạo của $e_3$ là toàn bộ $\mathbf{H}^2$. Nhóm con ổn định của $e_3$ là nhóm các ma trận khối $\operatorname{diag}(Q, 1)$ với $Q$ thuộc $\mathrm{O}(2)$.
:::

::: proof
Cho $x$ nằm trong $\mathbf{H}^2$ và $r = d(e_3, x)$, sao cho $x_3 = \cosh r$ và $(x_1, x_2) = \sinh r \, (\cos \phi, \sin \phi)$ với một góc $\phi$. Khi đó $x = R_\phi B_r e_3$. Nếu $A e_3 = e_3$, thì với $y$ trong $e_3^{\perp}$, $\langle A y, e_3 \rangle = \langle A y, A e_3 \rangle = 0$. Vậy $A$ biến mặt phẳng $x_3 = 0$ thành chính nó, nơi dạng là tích vô hướng, và tác động trên đó bởi một ma trận trực giao $Q$ (@def:orthogonal-matrix).
:::

## Các phép đẳng cự

::: definition def:hyb-isometry (Phép đẳng cự hyperbolic)
Một **phép đẳng cự hyperbolic** là một ánh xạ $f : \mathbf{H}^2 \to \mathbf{H}^2$ với $d(f(x), f(y)) = d(x, y)$ với mọi $x$ và $y$.
:::

::: lean def:hyb-isometry
:::

Vì $\cosh$ đơn ánh trên $[0, \infty)$, một ánh xạ $f$ là một phép đẳng cự khi và chỉ khi nó giữ nguyên dạng của mỗi cặp điểm. Mỗi ma trận của $\mathrm{O}^+(2,1)$ cho một phép đẳng cự.

::: definition def:hyb-reflection (Phép phản xạ hyperbolic)
Cho $n$ là một pháp vectơ đơn vị. **Phép phản xạ hyperbolic** qua $L_n$ là ánh xạ
$$r_n(x) = x - 2 \langle x, n \rangle n.$$
:::

::: lean def:hyb-reflection
:::

Đây là @def:sph-reflection với dạng Lorentz thay cho tích vô hướng. Ma trận của nó là $I - 2 n n^{\mathsf{T}} J$, như với một phép phản xạ Householder (@def:householder-reflection). Khai triển để kiểm tra rằng nó giữ nguyên dạng:
$$\langle r_n x, r_n y \rangle = \langle x, y \rangle - 4 \langle x, n \rangle \langle y, n \rangle + 4 \langle x, n \rangle \langle y, n \rangle \langle n, n \rangle = \langle x, y \rangle.$$
Nó giữ cố định $n^{\perp}$ và do đó giữ cố định các điểm của $L_n$, và nó thuộc $\mathrm{O}^+(2,1)$ theo @lem:hyb-keep-sheet. Nó biến $n$ thành $-n$, nên $r_n^2 = I$ và $\det r_n = -1$.

::: lemma lem:hyb-swap (Phép phản xạ đổi chỗ hai điểm) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $x \ne y$ là hai điểm của $\mathbf{H}^2$. Khi đó $x - y$ có kiểu không gian, và với $n = (x - y) / \sqrt{\langle x - y, x - y \rangle}$, phép phản xạ $r_n$ đổi chỗ $x$ và $y$. Một điểm $z$ thỏa $d(z, x) = d(z, y)$ khi và chỉ khi nó nằm trên $L_n$.
:::

::: proof
Ta có $\langle x - y, x - y \rangle = -2 - 2 \langle x, y \rangle = 2(\cosh d(x, y) - 1) > 0$, và $\langle x, x - y \rangle$ bằng một nửa đại lượng đó. Vậy $2 \langle x, n \rangle n = x - y$ và $r_n(x) = y$. Vì $r_n^2 = I$, cũng có $r_n(y) = x$. Cuối cùng, $d(z, x) = d(z, y)$ nghĩa là $\langle z, x - y \rangle = 0$.
:::

Vậy $L_n$ là đường trung trực của đoạn thẳng từ $x$ tới $y$ (@fig:hyb-reflection).

::: figure fig:hyb-reflection {fig=g2-hyb-reflection width=0.62}
Các điểm $x = p(1.2)$ và $y = p(-0.4)$ trong mặt phẳng $x_2 = 0$. Gương của phép phản xạ đổi chỗ chúng là mặt phẳng $\langle v, x - y \rangle = 0$. Nó gặp hình vẽ theo đường thẳng qua $0$ và trung điểm $m = p(0.4)$, là ảnh gương của đường thẳng chứa $x - y$ qua đường ánh sáng $x_3 = x_1$.
:::

::: theorem thm:hyb-isometries (Các phép đẳng cự của mặt phẳng hyperbolic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi phép đẳng cự hyperbolic $f$, có đúng một ma trận $A$ trong $\mathrm{O}^+(2,1)$ với $f(x) = A x$ với mọi $x$ trong $\mathbf{H}^2$. Vậy các phép đẳng cự tạo thành một nhóm, đẳng cấu với $\mathrm{O}^+(2,1)$.
:::

::: proof
Chọn ba điểm độc lập tuyến tính $p_i$ của $\mathbf{H}^2$, chẳng hạn $e_3$, $B_1 e_3$ và $R_{\pi/2} B_1 e_3$. Cho $P$ có các cột $p_i$ và $P'$ có các cột $f(p_i)$. Vì $f$ giữ nguyên dạng, $P'^{\mathsf{T}} J P' = P^{\mathsf{T}} J P$, và định thức của nó là $-\det(P)^2 \ne 0$. Vậy $P'$ khả nghịch. Đặt $A = P' P^{-1}$. Khi đó
$$A^{\mathsf{T}} J A = P^{-\mathsf{T}} (P'^{\mathsf{T}} J P') P^{-1} = J,$$
và $A p_1$ nằm trong $\mathbf{H}^2$, nên $A$ thuộc $\mathrm{O}^+(2,1)$. Phép đẳng cự $g = A^{-1} \circ f$ giữ cố định mỗi $p_i$. Với $x$ trong $\mathbf{H}^2$, $\langle g(x), p_i \rangle = \langle g(x), g(p_i) \rangle = \langle x, p_i \rangle$ với mỗi $i$. Dạng không suy biến, nên $g(x) = x$. Một ma trận được xác định bởi các giá trị của nó trên một cơ sở, nên $A$ duy nhất.
:::

Như trên mặt cầu (@thm:sph-isometries), định lý không giả thiết rằng $f$ tuyến tính.

::: theorem thm:hyb-three-reflections (Ba phép phản xạ) {lean="none: chứng minh cần mô tả các phép đẳng cự bằng ma trận của nhóm Lorentz, mà thư viện này chưa phát biểu"}
Mỗi phép đẳng cự hyperbolic là tích của nhiều nhất ba phép phản xạ hyperbolic.
:::

::: proof
Cho $A$ thuộc $\mathrm{O}^+(2,1)$. Nếu $A e_3 \ne e_3$, cho $r_1$ là phép phản xạ đổi chỗ $A e_3$ và $e_3$ (@lem:hyb-swap), nếu không thì $r_1 = I$. Khi đó $r_1 A$ giữ cố định $e_3$, nên nó tác động trên mặt phẳng $x_3 = 0$ bởi một ma trận trực giao $Q$. Một phép quay của mặt phẳng này là tích của hai phép phản xạ qua các đường thẳng qua $0$, và phép phản xạ qua đường thẳng có pháp vectơ đơn vị $(c, s)$ là $r_n$ với $n = (c, s, 0)$. Vậy $r_1 A$ là tích của nhiều nhất hai phép phản xạ, và $A = r_1 (r_1 A)$.
:::

Đây là chứng minh của @thm:sph-three-reflections với $e_3$ thay cho cực bắc. @sec:hyb-compute biến nó thành một chương trình.

::: check chk:hyb-lorentz-group
1. $J$ có thuộc $\mathrm{O}(2,1)$ không? Nó có thuộc $\mathrm{O}^+(2,1)$ không?
2. Viết ma trận của phép phản xạ với $n = (0, 1, 0)$, và tích của nó với phép phản xạ với $n = (1, 0, 0)$.
3. Tìm pháp vectơ đơn vị của phép phản xạ đổi chỗ $e_3$ và $(\sinh 2, 0, \cosh 2)$.
:::
