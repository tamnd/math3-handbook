---
title: "Lời giải"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/solutions.md
source_hash: "552af31f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:msf-variation
1. Ở đây $\mathbf{x}^t(u, v) = (u, v, t)$, một mặt phẳng song song. Mỗi $\mathbf{x}^t$ có cùng phần tử diện tích $1$, nên $A(t)$ không đổi và $A'(0) = 0$, phù hợp với $H = 0$.
2. Trong bản đồ $(r\cos u, r\sin u, v)$ với $N = (\cos u, \sin u, 0)$ ta được $E = r^2$, $F = 0$, $G = 1$, $e = -r$ và $f = g = 0$. Vậy $H = -r/(2r^2) = -1/(2r)$. Khi đó $A'(0) = \iint \sqrt{EG - F^2} \, du \, dv / r > 0$, nên $t < 0$ làm diện tích nhỏ đi: mặt trụ co lại.
3. Với $h = x^2 - y^2$ vế trái của @eq:msf-minimal-equation là $2(1 + 4y^2) - 2(1 + 4x^2) = 8(y^2 - x^2)$. Nó bằng $0$ tại gốc tọa độ và bằng $-8$ tại $(1, 0)$, nên đồ thị không cực tiểu.
:::

::: answer chk:msf-examples
1. Mặt trụ là mặt tròn xoay của $\rho = 1$, và $\rho\rho'' - 1 - \rho'^2 = -1 \ne 0$. Theo @lem:msf-revolution-mean, $H = -\frac12$.
2. Tại $z = 0$ bán kính là $a$, nên $a = 2$. Với $z = 1$ ta cần $a\cosh(1/a) = 2$. Chia cho $2$: số $a/2$ là tham số của một mặt dây xích đi qua các vòng tròn bán kính $1$ ở các độ cao $\pm\frac12$. Theo @sec:msf-plateau, $a/2 = 0.848338$ hoặc $0.235095$, nên $a \approx 1.6967$ hoặc $a \approx 0.4702$.
3. Tổng là $\log(\cos y/\cos x) + \log(\cos x/\cos y) = 0$.
:::

::: answer chk:msf-isothermal
1. Bản đồ có $E = G = \lambda^2 = 4/(1 + r^2)^2$ theo @eq:rsf-stereo-metric. Một phép tính cho $\Delta\mathbf{x} = -8\mathbf{x}/(1 + r^2)^2 = -2\lambda^2 \mathbf{x}$. Pháp tuyến $\mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ là pháp tuyến hướng vào trong $-\mathbf{x}$, với nó $H = 1$. Vậy $2\lambda^2 H N = -2\lambda^2\mathbf{x}$, như @eq:msf-laplace nói.
2. Khi đó $p = q = 0$, $W = 1$, $F_1 = x$ và $F_2 = y$ sai khác các hằng số, nên $\boldsymbol{\psi}(x, y) = (2x, 2y)$. Bản đồ mới có $E = G = \frac14$, khớp với $W^2/(2W + 2)$.
3. Trên mặt cầu đơn vị $\Delta\ell = 4\lambda^2 + 2\langle \mathbf{x}, \Delta\mathbf{x} \rangle = 4\lambda^2 - 4\lambda^2 = 0$, vì $\Delta\mathbf{x} \ne \mathbf{0}$. Vậy $\ell$ không đổi, và không có mâu thuẫn nào.
:::

::: answer chk:msf-weierstrass
1. Ở đây $\phi = (1, i, 0)$ và $\Phi = (z, iz, 0)$, nên $\mathbf{x}(u, v) = (u, -v, 0)$. Đây là mặt phẳng $z = 0$.
2. Mặt liên hợp đến từ dữ liệu $(2i, 0)$, với $\Phi = (iz, -z, 0)$ và $\mathbf{x}^*(u, v) = (-v, -u, 0)$. Nó là cùng mặt phẳng đó với một bản đồ khác.
3. Tổng là $1^2 + i^2 + 0^2 = 0$. Bản đồ $(u, -v, 0)$ của câu 1 có các $\phi_k$ này.
:::

::: answer chk:msf-gauss-map
1. Tại $z = 0$, @eq:msf-curvature với $f = 1$, $g = z$ cho $K = -16$.
2. Mặt đinh ốc $(v\cos u, v\sin u, cu)$ được ánh xạ lên chính nó bởi chuyển động xoắn quay một góc $2\pi$ quanh trục và dịch đi $2\pi c$ dọc theo trục. Chuyển động này không làm thay đổi pháp tuyến, nên các điểm $(u, v)$ và $(u + 2\pi, v)$ có cùng pháp tuyến.
3. Ta cần $4\pi R^2/(1 + R^2) = 2\pi$, tức là $R = 1$.
:::

::: answer chk:msf-plateau
1. Miền phẳng bên trong đường tròn. Hai đường tròn không phải là một đường cong đóng, và các màng nối chúng, các mặt dây xích, có dạng hình vành khăn, không phải dạng đĩa.
2. Mặt dây xích rộng với $c = 0.6$ có $a = 0.745071$ và diện tích $6.99964$, lớn hơn diện tích $2\pi \approx 6.28319$ của hai đĩa. Vậy hai đĩa có diện tích nhỏ hơn.
3. Khi đó $p = q = 0$ và $d^2 h_{xy} = 0$, nên $A = C = 1$, và @eq:msf-relax cho $\frac14(h_{i+1,j} + h_{i-1,j} + h_{i,j+1} + h_{i,j-1})$.
:::

## Bài tập

::: solution exr:msf-helicoid
1. Ta có $\mathbf{x}_u = (-v\sin u, v\cos u, c)$ và $\mathbf{x}_v = (\cos u, \sin u, 0)$, nên $E = v^2 + c^2$, $F = 0$ và $G = 1$.
2. Tích có hướng là $\mathbf{x}_u \times \mathbf{x}_v = (-c\sin u, c\cos u, -v)$, có độ dài $\sqrt{v^2 + c^2}$. Với $\mathbf{x}_{uu} = (-v\cos u, -v\sin u, 0)$, $\mathbf{x}_{uv} = (-\sin u, \cos u, 0)$ và $\mathbf{x}_{vv} = \mathbf{0}$ ta được $e = \langle \mathbf{x}_{uu}, N \rangle = 0$, $f = c/\sqrt{v^2 + c^2}$ và $g = 0$.
3. Khi đó $H = (eG - 2fF + gE)/(2(EG - F^2)) = 0$ và $K = (eg - f^2)/(EG - F^2) = -c^2/(v^2 + c^2)^2$. Giá trị $\lvert K \rvert$ lớn nhất trên trục $v = 0$, nơi nó bằng $1/c^2$.
:::

::: solution exr:msf-catenoid-isothermal
1. Ta có
$$ \begin{gathered} \mathbf{x}_u = (-a\cosh(z/a)\sin u, a\cosh(z/a)\cos u, 0) , \\ \mathbf{x}_z = (\sinh(z/a)\cos u, \sinh(z/a)\sin u, 1) . \end{gathered} $$
Vậy $E = a^2\cosh^2(z/a)$, $F = 0$ và $G = 1 + \sinh^2(z/a) = \cosh^2(z/a)$. Khi đó $E = G$ khi và chỉ khi $a = 1$.
2. Với $z = av$ bản đồ là $a(\cosh v\cos u, \cosh v\sin u, v)$, tức bản đồ $\mathbf{c}$ của @exr:msf-catenoid-harmonic nhân với $a$. Vậy $E = G = a^2\cosh^2 v$ và $F = 0$.
3. Bản đồ $\mathbf{x}(u, \zeta(v))$ có $E = \rho(\zeta)^2$, $F = 0$ và $G = (1 + \rho'(\zeta)^2)\zeta'^2$. Nó đẳng nhiệt khi $\zeta' = \rho(\zeta)/\sqrt{1 + \rho'(\zeta)^2}$.
:::

::: solution exr:msf-scherk-graph
1. Hàm côsin là hàm chẵn, nên $h(-x, y) = h(x, -y) = h(x, y)$, và $h(y, x) = \log(\cos x/\cos y) = -h(x, y)$.
2. Trên các đường chéo $\lvert y \rvert = \lvert x \rvert$, nên $\cos y = \cos x$ và $h = 0$. Đồ thị chứa hai đường thẳng $y = \pm x$, $z = 0$ trên $Q$. Tại gốc tọa độ $h_x = \tan 0 = 0$ và $h_y = 0$, nên mặt phẳng tiếp xúc là $z = 0$.
3. Tại trung điểm của các cạnh $x = \pm\pi/2$, $\cos x \to 0$ và $\cos y \to 1$, nên $h \to +\infty$. Tại trung điểm của các cạnh $y = \pm\pi/2$, $h \to -\infty$. Dọc theo một đường chéo $h = 0$, nên giới hạn tại một góc dọc theo một đường chéo là $0$.
:::

::: solution exr:msf-catenoid-harmonic
1. Với $\cosh v\cos u$ các đạo hàm cấp hai là $-\cosh v\cos u$ theo $u$ và $\cosh v\cos u$ theo $v$, có tổng bằng $0$. Điều tương tự đúng với $\cosh v\sin u$, và $v$ là điều hòa.
2. Ta có $\Delta\mathbf{x} = (-\cos u, -\sin u, 0)$ và $\lambda = 1$. Với $N = (\cos u, \sin u, 0)$, $H = -\frac12$ theo @lem:msf-revolution-mean, và $2\lambda^2 H N = -N = \Delta\mathbf{x}$.
3. Nếu $\mathbf{x}$ là cực tiểu, tọa độ thứ ba $\zeta(v)$ của nó là điều hòa, nên $\zeta'' = 0$ và $\zeta = bv + b_0$. Nếu $b = 0$, mặt nằm trong một mặt phẳng $z = b_0$. Nếu $b \ne 0$, điều kiện của @exr:msf-catenoid-isothermal nói rằng $\rho/\sqrt{1 + \rho'^2} = \zeta' = b$ không đổi dọc theo đường cong sinh. Theo @exr:msf-catenoid-proof đường cong sinh là một đường dây xích.
:::

::: solution exr:msf-catenoid-data
1. Với $\sin w = \sin u\cosh v + i\cos u\sinh v$ và $\cos w = \cos u\cosh v - i\sin u\sinh v$, công thức cho $\phi^{\mathbf c}$ trong @sec:msf-weierstrass là $(-\sin w, \cos w, -i)$.
2. Từ @eq:msf-weierstrass, $\phi_1 - i\phi_2 = \frac12 f(1 - g^2) + \frac12 f(1 + g^2) = f$ và $\phi_3/f = g$. Ngược lại, cho $\phi$ thỏa mãn @eq:msf-isotropic và đặt $f = \phi_1 - i\phi_2$, $g = \phi_3/f$. Khi đó $(\phi_1 - i\phi_2)(\phi_1 + i\phi_2) = \phi_1^2 + \phi_2^2 = -\phi_3^2$, nên $\phi_1 + i\phi_2 = -fg^2$. Cộng và trừ cho $\phi_1 = \frac12 f(1 - g^2)$ và $\phi_2 = \frac{i}{2} f(1 + g^2)$.
3. Ở đây $f = -\sin w - i\cos w = -i(\cos w - i\sin w) = -ie^{-iw}$ và $g = -i/f = e^{iw} = e^{-v}e^{iu}$. Khi đó @eq:msf-normal là $(2e^{-v}\cos u, 2e^{-v}\sin u, e^{-2v} - 1)/(1 + e^{-2v}) = (\cos u, \sin u, -\sinh v)/\cosh v$. Vectơ này có độ dài $1$ và vuông góc với $\mathbf{c}_u$ và với $\mathbf{c}_v = (\sinh v\cos u, \sinh v\sin u, 1)$.
4. Ta có $\lvert f \rvert = e^v$, $\lvert g \rvert = \lvert g' \rvert = e^{-v}$, nên $4\lvert g' \rvert / (\lvert f \rvert (1 + \lvert g \rvert^2)^2) = 4e^{-2v}/(1 + e^{-2v})^2 = 1/\cosh^2 v$ và $K = -1/\cosh^4 v$. Độ cong toàn phần là $\int_0^{2\pi} \int_{-\infty}^{\infty} -\cosh^{-4} v \cdot \cosh^2 v \, dv \, du = -2\pi \big[ \tanh v \big]_{-\infty}^{\infty} = -4\pi$.
:::

::: solution exr:msf-critical-distance
1. Ta có $\tau'(t) = (\cosh t - t\sinh t)/\cosh^2 t$, cùng dấu với $1 - t\tanh t$. Hàm $t\tanh t$ tăng từ $0$ tới $\infty$ trên $[0, \infty)$, nên $\tau' > 0$ trước $t^*$ và $\tau' < 0$ sau nó. Ngoài ra $\tau(0) = 0$ và $\tau(t) \to 0$ khi $t \to \infty$.
2. Một mặt dây xích $a\cosh(z/a)$ đi qua hai vòng tròn có $a\cosh(c/a) = 1$, tức là $\tau(c/a) = c$. Theo câu 1 phương trình này có hai nghiệm $t$ với $0 < c < c^* = \tau(t^*)$, một nghiệm với $c = c^*$ và không có nghiệm nào với $c > c^*$.
3. Co giãn theo hệ số $1/R$. Hai vòng tròn có bán kính $1$ và nửa khoảng cách $\ell/(2R)$, nên một mặt dây xích tồn tại chỉ khi $\ell/(2R) \le c^*$.
4. Từ $a^*\cosh(c^*/a^*) = 1$ và $c^*/a^* = t^*$ ta được $a^* = 1/\cosh t^* = c^*/t^* \approx 0.5524$. Đây là bán kính của chỗ eo tại $z = 0$.
:::

::: solution exr:msf-graph-equation
1. Với $r = h_{xx}$, $s = h_{xy}$, $t = h_{yy}$ ta có $W_x = (pr + qs)/W$, nên $\partial_x(p/W) = (rW^2 - p^2 r - pqs)/W^3 = ((1 + q^2)r - pqs)/W^3$. Tương tự $\partial_y(q/W) = ((1 + p^2)t - pqs)/W^3$. Tổng là $M/W^3$.
2. Lấy đạo hàm dưới dấu tích phân: $J'(0) = \iint_D (p\psi_x + q\psi_y)/W \, dx \, dy$. Vì $\psi = 0$ gần biên, định lý divergence chuyển các đạo hàm sang $p/W$ và $q/W$ và cho khẳng định.
3. Nếu $M = 0$, thì $J'(0) = 0$ với mọi $\psi$. Nếu $M(x_0, y_0) \ne 0$, lấy $\psi \ge 0$ có giá nhỏ gần $(x_0, y_0)$ và $\psi(x_0, y_0) > 0$. Khi đó $J'(0) \ne 0$. Bài tập dùng các biến phân thẳng đứng $(x, y, h + s\psi)$, không phải các biến phân pháp tuyến.
:::

::: solution exr:msf-catenoid-proof
1. Với $w = \sqrt{1 + \rho'^2}$, $(\rho/w)' = \rho'/w - \rho\rho'\rho''/w^3 = \rho'(w^2 - \rho\rho'')/w^3 = 0$.
2. Hằng số là $a = \rho/w > 0$. Khi đó $\rho^2 = a^2(1 + \rho'^2)$, nên $\rho'^2 = (\rho^2 - a^2)/a^2$.
3. Phương trình cho $\rho'' = (1 + \rho'^2)/\rho > 0$, nên $\rho'$ tăng ngặt và bằng $0$ tại nhiều nhất một điểm $z_0$. Theo câu 2, $\rho = a$ đúng tại nơi $\rho' = 0$. Trên một khoảng nơi $\rho' > 0$, $dz = a \, d\rho/\sqrt{\rho^2 - a^2}$, nên $z - b = a\operatorname{arcosh}(\rho/a)$ và $\rho = a\cosh((z - b)/a)$. Nơi $\rho' < 0$ cùng phép tính cho $\rho = a\cosh((z - b')/a)$ với $z < b'$. Nếu $z_0$ tồn tại, cả hai công thức cho $\rho = a$ tại $z_0$, nên $b = b' = z_0$.
4. Trên mặt dây xích $r = a\cosh(z/a)$ độ cong là $K = -1/(a^2\cosh^4(z/a)) = -a^2/r^4$. Gần một điểm nơi mảnh mặt phẳng gặp mảnh mặt dây xích, $r$ vẫn bị chặn, nên $K \le -\delta < 0$ ở phía mặt dây xích, trong khi $K = 0$ ở phía mặt phẳng. Điều này mâu thuẫn với tính liên tục của $K$.
:::

::: solution exr:msf-no-compact-proof
1. Hàm $\lVert \mathbf{p} \rVert^2$ có cực đại trên $S$ tại $\mathbf{p}_0$, nên vi phân $2\langle \mathbf{p}_0, \cdot \rangle$ của nó bằng $0$ trên $T_{\mathbf{p}_0}S$.
2. Hàm $\lVert \alpha(s) \rVert^2$ có cực đại tại $s = 0$, nên đạo hàm cấp hai $2\lVert \alpha'(0) \rVert^2 + 2\langle \alpha''(0), \mathbf{p}_0 \rangle = 2 + 2\langle \alpha''(0), \mathbf{p}_0 \rangle$ của nó nhiều nhất bằng $0$.
3. Độ cong pháp tuyến theo hướng $\alpha'(0)$ là $\langle \alpha''(0), N \rangle = -\langle \alpha''(0), \mathbf{p}_0 \rangle/R \ge 1/R$. Vậy $k_1, k_2 \ge 1/R$ và $K = k_1 k_2 \ge 1/R^2$.
4. Một mặt cực tiểu có $K \le 0$ theo @prop:msf-nonpositive, nên $S$ không cực tiểu.
:::

::: solution exr:msf-gauss-map-proof
1. Viết $g' = \alpha + i\beta$. Theo @eq:msf-polynomial ma trận các đạo hàm riêng của $(\operatorname{Re} g, \operatorname{Im} g)$ là $\begin{pmatrix} \alpha & -\beta \\ \beta & \alpha \end{pmatrix}$, bằng $\lvert g' \rvert$ nhân một phép quay.
2. Theo @eq:rsf-stereo-metric, $\boldsymbol{\sigma}$ nhân độ dài với $2/(1 + \lvert w \rvert^2)$ và bảo toàn góc. Ánh xạ hợp $N \circ \mathbf{x} = \boldsymbol{\sigma} \circ g$ nhân chúng với $\nu = 2\lvert g' \rvert/(1 + \lvert g \rvert^2)$. Bản đồ $\mathbf{x}$ có $E = G = \lambda^2$ và $F = 0$, nên nó nhân độ dài với $\lambda$.
3. Với $\mathbf{a} = a_1\mathbf{x}_u + a_2\mathbf{x}_v$ ta có $dN(\mathbf{a}) = a_1(N \circ \mathbf{x})_u + a_2(N \circ \mathbf{x})_v$. Vậy $\langle dN(\mathbf{a}), dN(\mathbf{b}) \rangle = \nu^2 (a_1 b_1 + a_2 b_2) = (\nu/\lambda)^2 \langle \mathbf{a}, \mathbf{b} \rangle$. Một ánh xạ tuyến tính nhân các tích trong với $\mu^2$ có định thức $\pm\mu^2$. Độ cong Gauss là $\det dN$, và câu 4 cho dấu $-$, nên $K = -(\nu/\lambda)^2$. Điều này cho @eq:msf-gauss-conformal và @eq:msf-curvature.
4. Một phép tính cho $\boldsymbol{\sigma}_u \times \boldsymbol{\sigma}_v = -\frac{4}{(1 + r^2)^2} \boldsymbol{\sigma}$. Ánh xạ $g$ bảo toàn định hướng của mặt phẳng, vì định thức của nó là $\alpha^2 + \beta^2 > 0$. Vậy $(N \circ \mathbf{x})_u \times (N \circ \mathbf{x})_v$ là một bội âm của $\boldsymbol{\sigma}(g) = N$, trong khi $\mathbf{x}_u \times \mathbf{x}_v = \lambda^2 N$.
:::

::: solution exr:msf-associate-isometry
1. Ta có $\partial_u \phi = \mathbf{x}_{uu} - i\mathbf{x}_{uv}$, nên $\langle \partial_u \phi, N \rangle = e - if$. Vì $\mathbf{x}_{uu} + \mathbf{x}_{vv} = \mathbf{0}$ theo @thm:msf-harmonic, $g = \langle \mathbf{x}_{vv}, N \rangle = -e$.
2. Bản đồ $\mathbf{x}_t$ có $\phi_t = e^{it}\phi$ và cùng pháp tuyến $N$ theo @prop:msf-associate-family. Vậy $e_t - if_t = \langle \partial_u \phi_t, N \rangle = e^{it}(e - if)$. Với $t = \pi/2$ đây là $i(e - if) = f + ie$, nên $e_{\pi/2} = f$ và $f_{\pi/2} = -e$.
3. Vì $E = G$, hướng hợp với $\mathbf{x}_u$ một góc $\theta$ có độ cong pháp tuyến $(e\cos 2\theta + f\sin 2\theta)/\lambda^2$. Nó đạt cực trị tại nơi $-e\sin 2\theta + f\cos 2\theta = 0$. Với mặt liên hợp, độ cong pháp tuyến là $(f\cos 2\theta - e\sin 2\theta)/\lambda^2$, bằng $0$ với cùng $\theta$ đó. Vậy các phương chính của $\mathbf{x}$ là các phương tiệm cận của mặt liên hợp. Mặt liên hợp của mặt liên hợp là $-\mathbf{x}$, và điều này cho chiều ngược lại.
4. Các kinh tuyến $u = \text{const}$ và các vĩ tuyến $v = \text{const}$ là các đường cong chính của mặt dây xích. Trên mặt đinh ốc $\mathbf{h}$ các đường cong $u = \text{const}$ là các đường kẻ và các đường cong $v = \text{const}$ là các đường đinh ốc. Cả hai đều là các đường tiệm cận, vì $e = g = 0$ với $\mathbf{h}$.
:::

::: solution exr:msf-lagrange-source
1. Một dạng $P\,dx + Q\,dy$ là đóng khi $\partial_y P = \partial_x Q$. Với $P = q/W$ và $Q = -p/W$ điều này là $\partial_y(q/W) = -\partial_x(p/W)$, chính là dạng độ phân kỳ. Lagrange tìm điều kiện tới hạn bằng phương pháp biến phân, và phát biểu nó như điều kiện rằng một biểu thức loại này là một vi phân toàn phần.
2. Với $r^2 = x^2 + y^2$ ta có $h_x = -y/r^2$, $h_y = x/r^2$, $h_{xx} = 2xy/r^4$, $h_{yy} = -2xy/r^4$ và $h_{xy} = (y^2 - x^2)/r^4$. Vế trái của @eq:msf-minimal-equation là $\frac{2xy}{r^4}\big( (1 + \frac{x^2}{r^4}) - (1 + \frac{y^2}{r^4}) \big) + \frac{2xy}{r^4} \cdot \frac{y^2 - x^2}{r^4} = 0$. Đồ thị là nửa của mặt đinh ốc $(v\cos u, v\sin u, u)$ với $v > 0$ và $\lvert u \rvert < \pi/2$.
3. Một mở rộng liên tục sẽ là một cách chọn liên tục góc cực trên $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, điều không tồn tại: góc tăng thêm $2\pi$ dọc theo một đường tròn quanh gốc tọa độ. Mặt đinh ốc không phải là một đồ thị trên toàn mặt phẳng, nên nó không mâu thuẫn với @thm:msf-bernstein.
:::

::: solution exr:msf-meusnier-source
1. Với $\rho = a\cosh(z/a)$ độ cong của đường cong sinh là $\lvert \rho'' \rvert/(1 + \rho'^2)^{3/2} = 1/(a\cosh^2(z/a))$, nên bán kính cong là $a\cosh^2(z/a)$. Đường pháp tuyến gặp trục sau một độ dài $\rho\sqrt{1 + \rho'^2} = a\cosh^2(z/a)$.
2. Vĩ tuyến là một đường tròn bán kính $\rho$, và mặt phẳng của nó hợp với pháp tuyến của mặt một góc có côsin bằng $1/\sqrt{1 + \rho'^2}$. Theo định lý Meusnier, độ cong pháp tuyến theo hướng của nó có giá trị tuyệt đối $1/(\rho\sqrt{1 + \rho'^2})$, nghịch đảo của độ dài trong câu 1. Đường cong sinh cong ra xa trục còn vĩ tuyến cong về phía trục, nên hai độ cong chính trái dấu và có cùng giá trị tuyệt đối.
3. Với $h = F(r)$, $\nabla h = F'(r) \, (x, y)/r$, và $\operatorname{div}(\nabla h/W) = \frac1r \big( rF'/\sqrt{1 + F'^2} \big)'$. Theo @exr:msf-graph-equation đồ thị là cực tiểu khi và chỉ khi $rF'/\sqrt{1 + F'^2} = a$ là hằng số. Khi đó $F'^2(r^2 - a^2) = a^2$, nên $F' = a/\sqrt{r^2 - a^2}$ và $F = a\operatorname{arcosh}(r/a)$ sai khác một hằng số. Đây là nửa trên của mặt dây xích $r = a\cosh(z/a)$.
:::

::: solution exr:msf-douglas-source
1. Ta có $\sqrt{EG - F^2} \le \sqrt{EG} \le \frac12(E + G)$, với dấu bằng ở bước thứ nhất khi và chỉ khi $F = 0$ và ở bước thứ hai khi và chỉ khi $E = G$. Lấy tích phân.
2. Nếu $m$ bảo giác với hệ số $\mu$, thì $\mathbf{x} \circ m$ có $E + G$ bằng $\mu^2$ nhân giá trị của $E + G$ của $\mathbf{x}$ tại $m$, và $\mu^2$ là định thức Jacobi của $m$. Phép đổi biến cho $D(\mathbf{x} \circ m) = D(\mathbf{x})$. Diện tích bất biến dưới mọi vi phôi theo cùng phép đổi biến.
3. Các vi phôi bảo giác của đĩa tạo thành một nhóm có ba tham số thực, không compact. Một dãy $\mathbf{x} \circ m_k$ có thể có cùng năng lượng mà vẫn suy biến thành một ánh xạ hằng bên trong đĩa. Cố định ảnh của ba điểm loại bỏ sự tự do này. Nếu $\mathbf{x}_0$ cực tiểu hóa $D$ và $\mathbf{y}$ là một ánh xạ cạnh tranh bất kỳ, tham số hóa lại $\mathbf{y}$ để nó đẳng nhiệt. Khi đó $A(\mathbf{x}_0) \le D(\mathbf{x}_0) \le D(\mathbf{y}) = A(\mathbf{y})$. Áp dụng cho một tham số hóa lại đẳng nhiệt của chính $\mathbf{x}_0$, điều này cho $D(\mathbf{x}_0) = A(\mathbf{x}_0)$, nên $\mathbf{x}_0$ đẳng nhiệt theo câu 1.
:::

::: solution exr:msf-costa-source
1. Mặt phẳng có $\gamma = 0$ và một đầu với $I = 1$, và công thức cho $2\pi(2 - 2) = 0$. Mặt dây xích có hai đầu với $I = 1$, và công thức cho $2\pi(2 - 4) = -4\pi$, như trong @exr:msf-catenoid-data. Mặt Enneper có một đầu với $I = 3$, và công thức cho $2\pi(2 - 4) = -4\pi$, như trong @prop:msf-enneper-total.
2. Với mọi $I_j = 1$ công thức cho $2\pi(2 - 2\gamma - 2r) = -4\pi(\gamma + r - 1)$. Theo định lý Osserman trong @sec:msf-gauss-map độ cong toàn phần là $-4\pi m$ với bậc $m$ của ánh xạ Gauss, nên $m = \gamma + r - 1$.
3. Mặt Costa có $\gamma = 1$ và $r = 3$, nên độ cong toàn phần của nó là $-12\pi$, và ánh xạ Gauss của nó có bậc $3$.
:::

::: solution exr:msf-relax-compute
1. Trên biên hai hàm trùng nhau. Vế trái của @eq:msf-minimal-equation với $x^2 - y^2$ là $8(y^2 - x^2)$, khác $0$ ngoài các đường chéo.
2. Chương trình cần $734$, $2209$ và $4799$ lượt quét với $n = 16$, $32$ và $64$. Hiệu lớn nhất là $0.1424$, $0.1432$ và $0.1433$ với bốn chữ số, tại các điểm lưới gần $(\pm 0.78, 0)$ và $(0, \pm 0.78)$ nhất. Gần $(\pm 0.78, 0)$ màng nằm thấp hơn $x^2 - y^2$, với giá trị $0.467$ khi $n = 64$ so với $0.610$.
3. Khung không thay đổi dưới $(x, y) \mapsto (-x, y)$ và $(x, y) \mapsto (x, -y)$, và nó đổi dấu dưới $(x, y) \mapsto (y, x)$. Phương trình không thay đổi dưới các ánh xạ này và dưới $h \mapsto -h$. Vậy $-h(y, x)$ là nghiệm của cùng bài toán. Bài toán chỉ có một nghiệm, một sự kiện ta không chứng minh ở đây, nên $h(y, x) = -h(x, y)$, và $h(0, 0) = 0$. Chương trình cho $\lvert h(0, 0) \rvert < 10^{-5}$.
4. Các hiệu thay đổi $8 \cdot 10^{-4}$ từ $n = 16$ tới $32$ và $10^{-4}$ từ $32$ tới $64$. Chúng hội tụ về khoảng $0.143$, và các thay đổi giảm ít nhất nhanh như $d^2$, như với mặt Scherk trong @sec:msf-plateau.
:::

::: solution exr:msf-lean
Phần thứ nhất rút về $\cosh^2 = 1 + \sinh^2$ sau khi `field_simp` giản ước $a$. Phần thứ hai là quy tắc dây chuyền cho $t \mapsto t/a$ và $\cosh$.

```lean
example (a z : ℝ) (ha : a ≠ 0) :
    a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = 1 + Real.sinh (z / a) ^ 2 ∧
    deriv (fun t => a * Real.cosh (t / a)) z = Real.sinh (z / a) := by
  refine ⟨?_, ?_⟩
  · have h := Real.cosh_sq_sub_sinh_sq (z / a)
    rw [show a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = Real.cosh (z / a) ^ 2 by field_simp]
    linarith
  · have h1 : HasDerivAt (fun t : ℝ => t / a) (1 / a) z := (hasDerivAt_id z).div_const a
    have h2 := h1.cosh.const_mul a
    rw [h2.deriv]
    field_simp
```

Chứng minh dùng import `Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp`. Một phát biểu của @thm:msf-harmonic sẽ cần một mặt tham số hóa trong $\mathbb{R}^3$, pháp tuyến đơn vị và độ cong trung bình của nó, và điều kiện $E = G$, $F = 0$. Mathlib có `InnerProductSpace.HarmonicOnNhd` cho các hàm trên một không gian tích trong, bao gồm các tọa độ điều hòa, nhưng không có độ cong trung bình của một mặt.
:::
