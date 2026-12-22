---
title: "Lời giải"
source: content/G8-riemannian-geometry/04-curvature/solutions.md
source_hash: "e416b6cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rcur-opening
1. Có $9$ đạo hàm cấp hai và $8$ hệ số $c$, và hiệu là $1$.
2. Các hệ số $c$ cộng thêm $c^j_{ikl} + c^i_{jkl}$ vào $\partial_k \partial_l g_{ij}(0)$. Vậy ba số hạng lần lượt thay đổi các lượng $c^2_{112} + c^1_{122}$, $-c^2_{112}$ và $-c^1_{122}$, với tổng bằng $0$.
:::

::: answer chk:rcur-tensor
1. Ta có $R_{1122} = 0$ và $R_{1123} = 0$, vì dạng này phản đối xứng theo hai chỉ số đầu. Hai thành phần kia là $\mp K$ của một mặt phẳng nhân với bình phương của một diện tích.
2. Tensor $R$ là một dạng đối xứng trên $\Lambda^2$, và không gian này có cơ sở $e_1 \wedge e_2$, $e_1 \wedge e_3$, $e_2 \wedge e_3$. Vậy $R_{1212}, R_{1313}, R_{2323}, R_{1213}, R_{1223}, R_{1323}$ là đủ.
3. Không. Trong một tập mở của mặt phẳng, phép vận chuyển dọc theo mỗi đường cong đóng là ánh xạ đồng nhất. Quanh đỉnh của một mặt nón, đó là một phép quay khác ánh xạ đồng nhất.
:::

::: answer chk:rcur-sectional
1. Với $f = e^r$, ta được $K = -f''/f = -1$.
2. Mọi giá trị từ $0$ đến $1/r^2$.
3. Lấy $\beta = 90^\circ - \alpha$. Khi đó $K = 2 \sin^2\alpha \cos^2\alpha = \frac{1}{2} \sin^2 2\alpha$, và số này là $\frac{1}{4}$ với $\alpha = 22.5^\circ$.
:::

::: answer chk:rcur-ricci
1. Độ cong Ricci $\operatorname{Ric}$ là mêtric của $S^2$ trên nhân tử thứ nhất và là $0$ trên $\mathbb{R}$, và $\operatorname{scal} = 2$. Đây không phải là mêtric Einstein.
2. Ta có $\operatorname{Ric} = \frac{3}{r^2} g$, nên $r = \sqrt{3}$.
3. Ở bước từ $d\lambda = \frac{n}{2} d\lambda$ đến $d\lambda = 0$.
:::

::: answer chk:rcur-small
1. Nó dài hơn. Theo @eq:rcur-circle, độ dài khoảng $0.2\pi (1 + \frac{0.01}{6})$, nên chênh lệch khoảng $0.00105$.
2. Thể tích của chúng là $\omega_4 r^4 (1 + O(r^4))$. Số hạng hiệu chỉnh đầu tiên triệt tiêu, dù đa tạp không phẳng.
3. Ta có $g_{ij} = \delta_{ij} - \frac{k}{3} \big( |x|^2 \delta_{ij} - x^i x^j \big) + O(|x|^3)$.
:::

::: answer chk:rcur-submanifolds
1. Cho $\nu = (x, y, 0)$, và cho $\partial_\theta$ là trường đơn vị dọc theo các đường tròn. Khi đó $\mathrm{II}(\partial_\theta, \partial_\theta) = -\nu$, và $\mathrm{II}(\partial_\theta, \partial_z) = \mathrm{II}(\partial_z, \partial_z) = 0$. Vậy $K = \langle -\nu, 0 \rangle - 0 = 0$.
2. Nó bằng $1$, theo @eq:rcur-gauss-sectional với $\mathrm{II} = 0$.
3. Với một cơ sở trực chuẩn, $\mathrm{II}(e_2, e_2) = -\mathrm{II}(e_1, e_1)$. Vậy $K = -|\mathrm{II}(e_1, e_1)|^2 - |\mathrm{II}(e_1, e_2)|^2 \le 0$.
:::

::: answer chk:rcur-computing
1. Với $f'' = 0$, tức là $f(r) = ar + b$.
2. Ta có $\Delta u = 4$, và mặt phẳng có $K = 0$. Vậy $K' = -4 e^{-2(x^2 + y^2)}$.
3. Trong một bản đồ như vậy, $W = 0$. Mêtric này là mêtric Einstein, nên $R$ sẽ là một bội của $g \odot g$, và $K$ sẽ là hằng. Nhưng $K$ nhận các giá trị $0$ và $1$.
:::

::: answer chk:rcur-groups
1. Mặt phẳng của $X = (X_1, X_2)$ và $Y = (Y_1, Y_2)$ là phẳng nếu $[X_1, Y_1] = 0$ và $[X_2, Y_2] = 0$. Trong đại số Lie của $SU(2)$, điều này có nghĩa là $X_i$ và $Y_i$ tỉ lệ với nhau. Vậy các mặt phẳng phẳng là các mặt phẳng sinh bởi một $(A, 0)$ và một $(0, B)$ nào đó.
2. Ta có $K_M \le K_N \le 0$ trên chúng.
3. Ta có $\operatorname{Ric}(e_1, e_1) = \operatorname{Ric}(e_2, e_2) = 4 - 2\varepsilon^2$ và $\operatorname{Ric}(e_3, e_3) = 2\varepsilon^2$. Vậy điều kiện là $\varepsilon < \sqrt{2}$.
:::

::: answer chk:rcur-gauss-bonnet
1. Ta có $\chi(\mathbb{R}P^2) = 1$, nên tích phân là $2\pi$.
2. Các mặt với $\chi < 0$. Điều này loại trừ mặt cầu, $\mathbb{R}P^2$, mặt xuyến và chai Klein.
3. Có $4$ không điểm với chỉ số $1$ tại các đỉnh, $6$ không điểm với chỉ số $-1$ trên các cạnh và $4$ không điểm với chỉ số $1$ trong các mặt. Tổng là $2$.
:::

## Bài tập

::: solution exr:rcur-sphere-line
Cho $w$ là vectơ đơn vị dọc theo $\mathbb{R}$, và cho $u, v$ là một cơ sở trực chuẩn của mặt phẳng. Như trong @eq:rcur-product, $K = |u_1 \wedge v_1|^2$, tức là bình phương diện tích của hình chiếu lên $T S^2$. Số này là $\langle \nu, w \rangle^2$. Mọi giá trị từ $0$ đến $1$ đều xuất hiện.
:::

::: solution exr:rcur-sphere-ricci
Ta có $K = 1/r^2$, nên $\operatorname{Ric} = \frac{n-1}{r^2} g$ và $\operatorname{scal} = \frac{n(n-1)}{r^2}$. Đẳng thức $\operatorname{Ric} = g$ đúng với $r = \sqrt{n-1}$.
:::

::: solution exr:rcur-r-fourth
Với $f = r^2$, ta được $K = -f''/f = -2/r^2$. Hàm này không có giới hạn khi $r \to 0$, nên mêtric không mở rộng được. Điều kiện $f'(0) = 1$ của Mục 1.3 cũng không thỏa mãn.
:::

::: solution exr:rcur-ball-scal
Ta có $\sin r \cos r = \frac{1}{2} \sin 2r = r - \frac{2}{3} r^3 + \frac{2}{15} r^5 - \frac{4}{315} r^7 + \dots$. Vậy tỉ số là $1 - \frac{1}{5} r^2 + \frac{2}{105} r^4 - \dots$. Theo @eq:rcur-ball, $\frac{\operatorname{scal}}{6 \cdot 5} = \frac{1}{5}$, và $\operatorname{scal} = 6$.
:::

::: solution exr:rcur-pair-symmetry
Viết $xyzw$ cho $R(x, y, z, w)$. Tính chất 2 cho bốn thứ tự vòng của $x, y, z, w$ nói rằng
$$ \begin{aligned} xyzw + yzxw + zxyw &= 0 , & \quad yzwx + zwyx + wyzx &= 0 , \\ zwxy + wxzy + xzwy &= 0 , & \quad wxyz + xywz + ywxz &= 0 . \end{aligned} $$
Cộng cả bốn đẳng thức. Vì dạng này phản đối xứng theo hai đối số cuối nên $xyzw + xywz = 0$, và tương tự, các số hạng bắt đầu bằng $yz$, $zw$ và $wx$ triệt tiêu nhau. Phần còn lại là $zxyw + xzwy + wyzx + ywxz = 0$. Theo tính chất 1, $xzwy = zxyw$ và $wyzx = ywxz = -ywzx$. Vậy $2 \, zxyw - 2 \, ywzx = 0$, và đây là tính chất 3 cho $z, x, y, w$.
:::

::: solution exr:rcur-einstein-three
Cho $\operatorname{Ric} = \lambda g$, và đặt $K_{ij} = K(e_i, e_j)$ với một cơ sở trực chuẩn. Khi đó $K_{12} + K_{13} = K_{12} + K_{23} = K_{13} + K_{23} = \lambda$. Vậy $K_{12} = K_{13} = K_{23} = \frac{\lambda}{2}$. Mỗi mặt phẳng sinh bởi hai vectơ đầu của một cơ sở như vậy, nên nó có $K = \frac{\lambda}{2}$. Theo định nghĩa, $\lambda$ là một hằng số.
:::

::: solution exr:rcur-product
1. Theo @exr:lcc-product, $R(X, Y)Z = R_1(X_1, Y_1)Z_1 + R_2(X_2, Y_2) Z_2$. Vậy $\operatorname{Ric}(Y, Z) = \operatorname{Ric}_1(Y_1, Z_1) + \operatorname{Ric}_2(Y_2, Z_2)$ và $\operatorname{scal} = \operatorname{scal}_1 + \operatorname{scal}_2$.
2. Khi và chỉ khi $\operatorname{Ric}_1 = \lambda g_1$ và $\operatorname{Ric}_2 = \lambda g_2$ với cùng một hằng số $\lambda$.
3. Mêtric tích thì không thể: với $X$ tiếp xúc với $M_1$ và $Y$ tiếp xúc với $M_2$, ta có $R(X, Y)Y = 0$, nên $K(X, Y) = 0$.
:::

::: solution exr:rcur-torus-four
Các trường $x_s = (-\sin s, \cos s, 0, 0)$ và $x_t = (0, 0, -\sin t, \cos t)$ là trực chuẩn. Các đạo hàm cấp hai $x_{ss} = -(\cos s, \sin s, 0, 0)$ và $x_{tt} = -(0, 0, \cos t, \sin t)$ vuông góc với mặt xuyến, và $x_{st} = 0$. Vậy $\mathrm{II}(x_s, x_s) = x_{ss}$, $\mathrm{II}(x_t, x_t) = x_{tt}$, $\mathrm{II}(x_s, x_t) = 0$ và $\vec{H} = -x$. Do đó $K = \langle x_{ss}, x_{tt} \rangle - 0 = 0$.
:::

::: solution exr:rcur-so-three
1. Mêtric tại phần tử đơn vị là một tích trong trên đại số Lie, một không gian có số chiều $3$, và mọi $\operatorname{Ad}(h)$ đều bảo toàn nó. Theo @thm:lgp-su2-so3, các ánh xạ này chính là mọi phép quay đối với tích trong của @ex:rmet-su2. Chúng tác động bắc cầu trên mặt cầu đơn vị của nó. Vậy chuẩn mới là hằng trên mặt cầu này, và mêtric là một bội hằng $c^2$ của mêtric của mặt cầu đơn vị $S^3$. Nó có $K = 1/c^2$.
2. Ba ma trận $E_i$ của các phép quay quanh các trục, với $E_i v = e_i \times v$, là trực chuẩn, và $[E_1, E_2] = E_3$ cùng các đẳng thức có được từ nó bằng hoán vị vòng quanh. Với $X, Y$ trực chuẩn, móc Lie là tích có hướng, với độ dài $1$. Vậy $K = \frac{1}{4}$. Do đó $SU(2)$ với mêtric kéo lùi là một mặt cầu bán kính $2$ và có thể tích $2\pi^2 \cdot 8$. Nó phủ $SO(3)$ hai lần, nên thể tích của $SO(3)$ là $8\pi^2$.
:::

::: solution exr:rcur-zero-weyl
Với độ cong hằng $k$, ta có $R = \frac{k}{2} g \odot g$. Đây là $P \odot g$ với $P = \frac{k}{2} g$, nên $W = 0$ theo tính duy nhất trong @prop:rcur-decomposition.

Mêtric của $\mathbb{R}^n \setminus \{ 0 \}$ là $dr^2 + r^2 ds^2 = r^2 (dt^2 + ds^2)$ với $t = \log r$. Vậy mêtric $dt^2 + ds^2$ của $\mathbb{R} \times S^{n-1}$ là $e^{-2t}$ nhân với một mêtric phẳng, và $W = 0$ theo @prop:rcur-conformal. Tích $S^1 \times S^{n-1}$ đẳng cự địa phương với $\mathbb{R} \times S^{n-1}$.

Với $S^2 \times \mathbb{H}^2$, cho $g_1$ và $g_2$ là các mêtric của các nhân tử, xem như các dạng trên tích. Khi đó $R = \frac{1}{2} g_1 \odot g_1 - \frac{1}{2} g_2 \odot g_2 = \frac{1}{2} (g_1 - g_2) \odot (g_1 + g_2)$. Vậy $R = P \odot g$ với $P = \frac{1}{2}(g_1 - g_2)$, và $W = 0$.

Với $S^2 \times S^2$, ta có $\operatorname{Ric} = g$, nên $P$ là một bội của $g$. Nếu $W$ bằng $0$ thì $K$ sẽ là hằng. Nhưng nó nhận các giá trị $0$ và $1$.
:::

::: solution exr:rcur-motions
1. Phép tịnh tiến trái bởi $(z_0, \varphi_0)$ là $(z, \varphi) \mapsto (e^{i\varphi_0} z + z_0, \varphi + \varphi_0)$. Viết như các số phức, $E_1 = e^{i\varphi}$ và $E_2 = i e^{i\varphi}$, và vi phân nhân chúng với $e^{i\varphi_0}$. Vậy chúng biến thành chính các trường đó tại điểm ảnh, và $E_3$ cũng vậy. Mêtric là $dx^2 + dy^2 + d\varphi^2$, vì $E_1, E_2$ là một cơ sở đã quay. Mêtric này là phẳng.
2. Ta có $[E_1, E_2] = 0$, $[E_3, E_1] = E_2$ và $[E_2, E_3] = E_1$. Với $e_1 = E_1$, $e_2 = \frac{1}{c} E_2$, $e_3 = E_3$, đây là $[e_2, e_3] = \frac{1}{c} e_1$, $[e_3, e_1] = c \, e_2$, $[e_1, e_2] = 0$. Theo ký hiệu của @exr:rcur-milnor, $\mu_1 = \frac{1}{2}(c - \frac{1}{c}) = -\mu_2$ và $\mu_3 = \frac{1}{2}(c + \frac{1}{c})$. Vậy ma trận của $\operatorname{Ric}$ là ma trận chéo với các phần tử $-\frac{1}{2}(c^2 - c^{-2})$, $\frac{1}{2}(c^2 - c^{-2})$ và $-\frac{1}{2}(c - \frac{1}{c})^2$. Mêtric chỉ phẳng với $c = 1$.
:::

::: solution exr:rcur-heisenberg
1. Cho $\theta^3 = dz - \frac{1}{2}(x \, dy - y \, dx)$. Qua phép tịnh tiến trái bởi $(a, b, c)$, dạng $dz$ trở thành $dz + \frac{1}{2}(a \, dy - b \, dx)$, và $\frac{1}{2}(x \, dy - y \, dx)$ trở thành $\frac{1}{2}((a + x) dy - (b + y) dx)$. Vậy $\theta^3$ không thay đổi, và $dx$, $dy$ cũng vậy. Khung đối ngẫu với $dx, dy, \theta^3$ là $E_1 = \partial_x - \frac{y}{2} \partial_z$, $E_2 = \partial_y + \frac{x}{2} \partial_z$, $E_3 = \partial_z$. Móc Lie khác không duy nhất của nó là $[E_1, E_2] = \frac{1}{2} \partial_z + \frac{1}{2} \partial_z = E_3$.
2. Đây là trường hợp $\lambda_1 = \lambda_2 = 0$, $\lambda_3 = 1$ của @exr:rcur-milnor, với $\mu_1 = \mu_2 = \frac{1}{2}$ và $\mu_3 = -\frac{1}{2}$. Vậy $K(E_1, E_2) = -\frac{3}{4}$ và $K(E_1, E_3) = K(E_2, E_3) = \frac{1}{4}$. Độ cong Ricci $\operatorname{Ric}$ có dạng chéo với $-\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}$. Cả hai dấu đều xuất hiện.
3. Tại $(at, bt, 0)$, vận tốc là $a \partial_x + b \partial_y = aE_1 + bE_2$, vì các số hạng với $\partial_z$ triệt tiêu nhau. Theo công thức Koszul, $\nabla_{E_1} E_1 = \nabla_{E_2} E_2 = 0$ và $\nabla_{E_1} E_2 = \frac{1}{2} E_3 = -\nabla_{E_2} E_1$. Vậy đạo hàm của $aE_1 + bE_2$ dọc theo chính nó là $\frac{1}{2} ab E_3 - \frac{1}{2} ab E_3 = 0$.
:::

::: solution exr:rcur-flat-hypersurface
Cho $M \subseteq \mathbb{R}^{n+1}$ là compact, và cho $p \in M$ là một điểm tại đó $|x|$ lớn nhất. Khi đó $p \ne 0$, vì $M$ có nhiều hơn một điểm. Cho $v \in T_pM$ là một vectơ đơn vị và $\gamma$ là một đường cong trong $M$ với $\gamma(0) = p$, $\gamma'(0) = v$. Hàm $|\gamma|^2$ đạt giá trị lớn nhất tại $0$. Vậy $\langle p, v \rangle = 0$, và $0 \ge \frac{1}{2} (|\gamma|^2)''(0) = |v|^2 + \langle \gamma''(0), p \rangle$. Hệ thức thứ nhất nói rằng $\nu = -p/|p|$ là một vectơ pháp tuyến đơn vị. Hệ thức thứ hai nói rằng $\langle \mathrm{II}(v, v), \nu \rangle \ge \frac{1}{|p|}$, vì $\langle \gamma''(0), \nu \rangle = \langle \mathrm{II}(v, v), \nu \rangle$. Vậy mọi giá trị riêng $\kappa_i$ của $S_\nu$ tại $p$ đều dương. Theo @eq:rcur-hypersurface, $K(e_1, e_2) = \kappa_1 \kappa_2 > 0$, và $M$ không phẳng.
:::

::: solution exr:rcur-warped-einstein
1. Đạo hàm của $f'^2 + kf^2$ là $2f'(f'' + kf) = 0$. Theo @eq:rcur-warped-ricci, $\operatorname{Ric}(\partial_r, \partial_r) = (n-1)k$ và $\operatorname{Ric}(\partial_r, X) = 0$. Trên $TN$, ta được
$$ \operatorname{Ric} = \big( (n-2)(f'^2 + kf^2) + kf^2 - (n-2) f'^2 \big) g_N = (n-1) k f^2 g_N . $$
Vậy $\operatorname{Ric} = (n-1) k \, g$.
2. Lấy $n = 5$, $k = 1$ và $f = \sin r$ với $0 < r < \pi$. Điều kiện là $\operatorname{Ric}_N = 3 g_N$. Tích $N = S^2(\frac{1}{\sqrt{3}}) \times S^2(\frac{1}{\sqrt{3}})$ thỏa mãn điều kiện này, vì mỗi nhân tử có $K = 3$. Khi đó $\operatorname{Ric} = 4g$. Một mặt phẳng với một hướng từ mỗi nhân tử có $K_N = 0$, nên theo @eq:rcur-warped nó có $K = -\cot^2 r \ne 1$. Nhưng các mặt phẳng chứa $\partial_r$ có $K = 1$.
:::

::: solution exr:rcur-milnor
1. Các dạng đối ngẫu có $d\theta^1 = -\lambda_1 \theta^2 \wedge \theta^3$ và các đẳng thức có được bằng hoán vị vòng quanh. Ta có $\mu_1 + \mu_2 = \lambda_3$, và tương tự với các cặp khác. Các dạng $\omega^1_2 = -\mu_3 \theta^3$, $\omega^2_3 = -\mu_1 \theta^1$, $\omega^3_1 = -\mu_2 \theta^2$ thỏa mãn phương trình cấu trúc thứ nhất:
$$ -\omega^1_2 \wedge \theta^2 - \omega^1_3 \wedge \theta^3 = \mu_3 \, \theta^3 \wedge \theta^2 - \mu_2 \, \theta^2 \wedge \theta^3 = -\lambda_1 \, \theta^2 \wedge \theta^3 . $$
Khi đó $\Omega^1_2 = d\omega^1_2 + \omega^1_3 \wedge \omega^3_2 = \mu_3 \lambda_3 \, \theta^1 \wedge \theta^2 + \mu_2 \mu_1 \, \theta^2 \wedge \theta^1$. Vậy $K(e_1, e_2) = \mu_3(\mu_1 + \mu_2) - \mu_1 \mu_2$. Tương tự, $K(e_1, e_3) = \mu_2 (\mu_1 + \mu_3) - \mu_1 \mu_3$. Tổng là $\operatorname{Ric}(e_1, e_1) = 2\mu_2 \mu_3$. Mỗi $\Omega^i_j$ chỉ chứa $\theta^i \wedge \theta^j$, nên $\operatorname{Ric}(e_i, e_j) = 0$ với $i \ne j$.
2. Tích của ba số này là $8 (\mu_1 \mu_2 \mu_3)^2 \ge 0$. Nếu không có $\mu_i$ nào bằng $0$ thì số các số âm trong ba số này là chẵn: $(+, +, +)$ hoặc $(+, -, -)$. Nếu chỉ có $\mu_3 = 0$ thì $2\mu_1 \mu_2 \ne 0$, và hai số kia triệt tiêu. Nếu hai trong các $\mu_i$ bằng $0$ thì cả ba số đều triệt tiêu.
3. Tổng của hai trong các $\mu_i$ là một $\lambda_k > 0$ nào đó, nên nhiều nhất một $\mu_i$ là $\le 0$. Nếu cả ba đều dương, ta được $(+, +, +)$, chẳng hạn với $\lambda = (1, 1, 1)$. Nếu có một số âm, ta được $(+, -, -)$, chẳng hạn với $\lambda = (1, 1, 3)$. Nếu có một số bằng $0$, ta được $(+, 0, 0)$, chẳng hạn với $\lambda = (1, 1, 2)$. Hai trường hợp kia không xuất hiện.
4. Bộ $\mu = (1, -1, 0)$, tức là $\lambda = (-1, 1, 0)$, cho $(-, 0, 0)$. Bộ $\mu = (1, 0, 0)$, tức là $\lambda = (0, 1, 1)$, cho $(0, 0, 0)$. Không kể thứ tự, đây là mêtric phẳng của @exr:rcur-motions. Đồng nhất thức Jacobi đúng với mọi $\lambda_i$, vì $[[e_1, e_2], e_3] = \lambda_3 [e_3, e_3] = 0$ và các biểu thức có được bằng hoán vị vòng quanh cũng triệt tiêu.
:::

::: solution exr:rcur-chern
1. Cho $(f_1, f_2)$ là một khung trực chuẩn dương trên $U \subseteq M$ và $\beta = \langle \nabla f_1, f_2 \rangle$. Mỗi vectơ đơn vị trên $U$ là $e = \cos\psi \, f_1 + \sin\psi \, f_2$, nên $\pi^{-1}(U)$ có các tọa độ của $U$ và góc $\psi$. Dọc theo một đường cong, $D_t e = (\psi' + \beta(\pi \circ e)') Je$. Vậy $\alpha = d\psi + \pi^* \beta$. Dạng này trơn, và $d\alpha = \pi^* d\beta = -\pi^*(K \, dA)$ như trong chứng minh của @lem:rcur-index-sum. Trên một thớ, $\alpha = d\psi$, với tích phân $2\pi$.
2. Lấy $U$ quanh $p_j$, và cho $C_r$ là đường tròn dương bán kính $r$ quanh $p_j$ trong một bản đồ. Khi đó $X^* \alpha = d(\psi \circ X) + \beta$. Tích phân của số hạng thứ nhất là $2\pi$ nhân với chỉ số của $X$ tại $p_j$, với mọi $r$ nhỏ. Tích phân của $\beta$ trên $C_r$ tiến về $0$.
3. Cho $M_r$ là $M$ bỏ đi các đĩa mở bán kính $r$. Vì $\pi \circ X$ là ánh xạ đồng nhất nên $d(X^* \alpha) = X^* d\alpha = -K \, dA$. Định lý Stokes cho $\int_{M_r} K \, dA = \sum_j \int_{C_r} X^* \alpha$, trong đó các đường tròn có định hướng của các đĩa. Khi $r \to 0$, vế trái tiến về $\int_M K \, dA$, và vế phải tiến về $2\pi \sum_j \operatorname{ind}_{p_j}(X)$. Nếu $X$ là một trường trơn với các không điểm cô lập, hãy áp dụng điều này cho $X/|X|$.
:::

::: solution exr:rcur-schwarzschild
1. Chương trình cho $\operatorname{scal} = 0$ với sai số đến $10^{-12}$. Với một vectơ đơn vị, các giá trị của $\operatorname{Ric}$ là $-\frac{2}{r^3}$ theo hướng của $\partial_r$ và $\frac{1}{r^3}$ theo các hướng tiếp xúc với các mặt cầu. Dự đoán với mọi $m$ là $-\frac{2m}{r^3}$ và $\frac{m}{r^3}$.
2. Cho $\rho$ là độ dài cung với $d\rho = (1 - \frac{2m}{r})^{-1/2} dr$, và cho $f(\rho) = r$. Khi đó $f' = (1 - \frac{2m}{r})^{1/2}$ và $f'' = \frac{m}{r^2}$, vì $(f'^2)' = \frac{2m}{r^2} f'$. Theo @eq:rcur-warped với $K_N = 1$, các mặt phẳng chứa $\partial_\rho$ có $K = -\frac{m}{r^3}$, và các mặt phẳng tiếp xúc với các mặt cầu có $K = \frac{1 - f'^2}{f^2} = \frac{2m}{r^3}$. Các tổng là $-\frac{2m}{r^3}$ và $-\frac{m}{r^3} + \frac{2m}{r^3} = \frac{m}{r^3}$, và $\operatorname{scal} = 0$.
:::

::: solution exr:rcur-lean
Lời giải của @exr:rcur-pair-symmetry, với các vectơ $y, z, x, w$, cộng bốn trường hợp của tính chất 2 và tám trường hợp của tính chất 1. Chiến thuật `linarith` tìm ra các hệ số.

```lean
example {V : Type*} (R : V → V → V → V → ℝ)
    (h₁ : ∀ x y z w, R x y z w = -R y x z w) (h₂ : ∀ x y z w, R x y z w = -R x y w z)
    (h₃ : ∀ x y z w, R x y z w + R y z x w + R z x y w = 0) (x y z w : V) :
    R x y z w = R z w x y := by
  linarith [h₃ y z x w, h₃ z x w y, h₃ x w y z, h₃ w y z x, h₂ z x y w, h₂ x w y z,
    h₂ w y z x, h₂ y z x w, h₁ x y z w, h₂ y x z w, h₁ w z x y, h₂ z w x y]
```
:::
