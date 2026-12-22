---
title: "Bài tập"
source: content/G8-riemannian-geometry/01-riemannian-metrics/exercises.md
source_hash: "3793da76"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmet-sphere-matrix {level=1}
Tính ma trận $(g_{ij})$ của mêtric tròn trên $S^2$ trong tọa độ cầu $(\theta, \varphi) \mapsto (\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta)$. Chuyển sang tọa độ chiếu nổi $u + iv = \cot\frac{\theta}{2} \, e^{i\varphi}$ bằng @eq:rmet-change.
:::

::: exercise exr:rmet-three-circles {level=1}
Tính độ dài của đường tròn gồm các điểm cách một điểm cho trước một khoảng $1$, trong $S^2$, trong $\mathbb{R}^2$ và trong $\mathbb{H}^2$.
:::

::: exercise exr:rmet-saddle {level=1}
Đồ thị của $z = xy$ trong $\mathbb{R}^3$ cho một mêtric trên $\mathbb{R}^2$ qua ánh xạ $(x, y) \mapsto (x, y, xy)$. Tìm $(g_{ij})$ và mật độ $\sqrt{\det(g_{ij})}$.
:::

::: exercise exr:rmet-double-sine {level=1}
Mêtric $dr^2 + \sin^2(2r) \, d\theta^2$, $0 < r < \frac{\pi}{2}$, có trơn tại $r = 0$ không? Gần $r = 0$ nó giống mặt nón nào?
:::

::: exercise exr:rmet-inversion {level=2}
Cho $\iota(x) = \frac{x}{|x|^2}$ trên $\mathbb{R}^n \setminus \{0\}$, và gọi $\bar{g}$ là mêtric phẳng. Chứng minh rằng $\iota^*\bar{g} = |x|^{-4} \bar{g}$. Tìm một hàm $u$ trên $\mathbb{R}^n \setminus \{ 0 \}$ sao cho $\iota$ là một phép đẳng cự của $e^{2u}\bar{g}$.
:::

::: exercise exr:rmet-ball-volume {level=2}
Chứng minh rằng một hình cầu bán kính $r$ trong $\mathbb{H}^3$ có thể tích $\pi(\sinh 2r - 2r)$. So sánh nó với hình cầu trong $\mathbb{R}^3$ khi $r$ nhỏ và khi $r = 2$.
:::

::: exercise exr:rmet-lens-volume {level=2}
Chứng minh rằng không gian thấu kính $L(p, q)$, với mêtric của @sec:rmet-quotients, có thể tích $\frac{2\pi^2}{p}$. Suy ra rằng $L(p, q)$ và $L(p', q')$ không đẳng cự với nhau nếu $p \ne p'$.
:::

::: exercise exr:rmet-product-composition {level=2}
1. Cho $\pi_i \colon M_i \to N_i$, $i = 1, 2$, là các phép ngập Riemann. Chứng minh rằng $\pi_1 \times \pi_2$ là một phép ngập Riemann đối với các mêtric tích.
2. Cho $\pi \colon M \to N$ và $\rho \colon N \to P$ là các phép ngập Riemann. Chứng minh rằng $\rho \circ \pi$ là một phép ngập Riemann.
:::

::: exercise exr:rmet-hopf-volume {level=2}
Trên $S^3$, dùng các tọa độ $(z_1, z_2) = (\cos\chi \, e^{i\alpha}, \sin\chi \, e^{i\beta})$ với $0 < \chi < \frac{\pi}{2}$ và $0 < \alpha, \beta < 2\pi$. Tìm mêtric và thể tích của $S^3$. Sau đó tính diện tích của $\mathbb{C}P^1$ trong các tọa độ $\chi$ và $\alpha - \beta$, và kiểm tra @prop:rmet-submersion-volume với ánh xạ Hopf.
:::

::: exercise exr:rmet-torus-isometries {level=3}
Cho $\Lambda \subset \mathbb{R}^2$ là một dàn có một cơ sở rút gọn $a, b$ (@eq:rmet-reduced) sao cho $0 < 2\langle a, b \rangle < |a|^2 < |b|^2$. Chứng minh rằng mỗi phép đẳng cự của $\mathbb{R}^2/\Lambda$ đến từ một ánh xạ $x \mapsto \pm x + c$. Điều gì thay đổi với một dàn chữ nhật, có $\langle a, b \rangle = 0$, và với một dàn hình thoi, có $2\langle a, b \rangle = |a|^2$ hoặc $|a| = |b|$?
:::

::: exercise exr:rmet-sl2 {level=3}
Chứng minh rằng nhóm $SL(2, \mathbb{R})$ không có mêtric Riemann song bất biến nào.
:::

::: exercise exr:rmet-so3-invariant {level=3}
Cho $g$ là một mêtric Riemann trên $S^2$ sao cho mỗi phép quay trong $SO(3)$ là một phép đẳng cự. Chứng minh rằng $g$ là một bội hằng của mêtric tròn.
:::

::: exercise exr:rmet-berger {level=3}
Cho $X_1 = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $X_2 = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $X_3 = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$, một cơ sở của không gian tiếp xúc của $SU(2)$ tại phần tử đơn vị.

1. Chứng minh rằng mỗi mêtric bất biến trái trên $SU(2)$ đẳng cự với một mêtric bất biến trái mà đối với nó $X_1, X_2, X_3$ trực giao.
2. Các mêtric Berger là các mêtric bất biến trái mà đối với chúng $X_1, X_2, X_3$ trực giao, với $|X_1| = \epsilon$ và $|X_2| = |X_3| = 1$. Chứng minh rằng các phép tịnh tiến phải theo các ma trận đường chéo của $SU(2)$ là các phép đẳng cự, và rằng $\frac12 H$ là một phép ngập Riemann lên $S^2(\frac12)$ với mỗi $\epsilon$. Tìm độ dài của các thớ.
:::

::: exercise exr:rmet-cpn-isotropic {level=3}
Chứng minh rằng mỗi ma trận của $U(n + 1)$ cho một phép đẳng cự của $\mathbb{C}P^n$, và rằng các phép đẳng cự này tác động bắc cầu trên các vectơ tiếp xúc đơn vị. Vậy $\mathbb{C}P^n$ thuần nhất và đẳng hướng.
:::

::: exercise exr:rmet-isothermal {level=4 source=gauss1825}
Cho $g = E \, dx^2 + 2F \, dx \, dy + G \, dy^2$ là một mêtric với các hệ số giải tích thực gần $0 \in \mathbb{R}^2$, và đặt $W = \sqrt{EG - F^2}$. Chứng minh rằng gần $0$ có các tọa độ $(u, v)$ mà trong đó $g = \lambda(du^2 + dv^2)$ với một hàm dương $\lambda$. Bạn có thể dùng kết quả sau: một phương trình vi phân $\frac{dx}{dy} = \varphi(x, y)$ với $\varphi$ giải tích phức có các nghiệm gần $0$ phụ thuộc giải tích vào $y$ và vào giá trị ban đầu.
:::

::: exercise exr:rmet-revolution {level=4 source=engman2004}
Cho $g = dr^2 + f(r)^2 d\theta^2$, $0 < r < L$, là một mêtric khép lại thành một mêtric trơn trên $S^2$, như trong @sec:rmet-warped. Với một hàm trơn $z$ trên $(0, L)$, đặt $F(r, \theta) = (f(r)\cos\theta, f(r)\sin\theta, z(r))$.

1. Chứng minh rằng $F$ cảm sinh mêtric $g$ khi và chỉ khi $z'^2 = 1 - f'^2$. Vậy $|f'| \le 1$ là điều kiện cần để có một mặt như vậy.
2. Giả sử $K > 0$ tại cả hai tâm. Chứng minh rằng điều kiện $|f'| < 1$ trên $(0, L)$ là cần và đủ để có một $F$ với $z' > 0$ cảm sinh $g$, mà ảnh của nó cùng với hai tâm là một mặt compact trơn.
3. Chứng minh rằng $\int_{r < s} K \, dV_g = 2\pi(1 - f'(s))$. Cho ví dụ một mêtric $g$ mà không có $F$ nào ứng với nó.
:::

::: exercise exr:rmet-grid-error {level=2 compute=true}
Tính khoảng cách từ $(-1, 1)$ đến $(1, 1)$ trong nửa mặt phẳng bằng @alg:rmet-length-grid với $m = 5$ và các lưới của @sec:rmet-computing. So sánh với $\operatorname{arcosh} 3$. Sau đó lấy $m = 10$ với $200$ bước. Sai số giảm bao nhiêu lần?
:::

::: exercise exr:rmet-lean-speed {level=2 lean=true}
Đường cong $c(t) = \big( \frac{2t}{1 + t^2}, \frac{1 - t^2}{1 + t^2} \big)$ chạy trên đường tròn đơn vị. Chứng minh bằng tay rằng tốc độ của nó là $\frac{2}{1 + t^2}$. Sau đó chứng minh trong Lean hai đạo hàm bạn đã tìm và tổng các bình phương của chúng.
:::

## Cùng trao đổi

- Một con vật sống trên một xuyến phẳng, và nó đo được độ dài và góc trong phạm vi một mét. Nó có thể phát hiện rằng thế giới của mình không phải là một mặt phẳng không? Nó phải đi bao xa?
- Những mêtric nào trong chương này bạn có thể thấy dưới dạng các mặt trong căn phòng quanh bạn? Với các mêtric còn lại, bạn dùng gì?
