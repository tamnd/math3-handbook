---
title: "Lời giải"
source: content/G16-symplectic-geometry/01-linear-algebra/solutions.md
source_hash: "f1a75bf1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:slin-opening
1. Hình chiếu lên mặt phẳng của $q_1$ và $p_1$ có diện tích có hướng $1 \cdot 3 - 0 \cdot 0 = 3$, và hình chiếu kia có $2 \cdot (-1) - 1 \cdot 1 = -3$. Vậy $\omega_0(v, w) = 0$.
2. Ánh xạ nhân diện tích thứ nhất với $ac$ và diện tích thứ hai với $bd$. Vậy điều kiện là $ac = 1$ và $bd = 1$.
3. Lấy $q_1' = q_1 + tp_2$ và $q_2' = q_2 + tp_1$, và giữ nguyên $p_1$ và $p_2$. Như trong @ex:slin-shear, ánh xạ này giữ nguyên dạng, và hình chiếu có các bán trục $\sqrt{1 + t^2}$ và $1$. Vậy $t = \sqrt{10^6 - 1}$.
:::

::: answer chk:slin-subspaces
1. Với $v = (1, 0, 0, 1)$ ta có $\omega_0(v, w) = p_1(w) - q_2(w)$. Phần bù là siêu phẳng $p_1 = q_2$, và nó chứa $v$.
2. Với $v = (1, 0, 0, 1)$ và $w = (0, 1, 1, 0)$ ta được $\omega_0(v, w) = 1 \cdot 1 - 1 \cdot 1 = 0$. Vậy mặt phẳng này là một không gian con Lagrange. Nó là đồ thị của ma trận đối xứng đổi chỗ hai tọa độ.
3. $r = \dim W - 2k = 5 - 2 = 3$. Hạng của một dạng thay phiên là số chẵn, nên nó không thể bằng $3$.
4. Không gian $0$ là đẳng hướng và symplectic. Mỗi đường thẳng là một không gian con Lagrange. Cả mặt phẳng là đối đẳng hướng và symplectic.
:::

::: answer chk:slin-group
1. Số phức liên hợp là $\frac12(1 - i)$, và các nghịch đảo là $1 - i$ và $1 + i$.
2. Không. Các bội của $1$ và của $-1$ là số chẵn.
3. $S = J_0X = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$ và $H = \frac12p^2$. Đây là chuyển động tự do.
4. Ta có $P^{\mathsf T} = P$ và $P^{\mathsf T}P = I$, nên $P^2 = I$. Theo @prop:slin-unitary, $P$ thuộc $U(n)$, và do đó nó giao hoán với $J_0$.
:::

::: answer chk:slin-compatible
1. Cấu trúc thứ nhất và thứ ba. Với $n = 1$, bị thuần hóa và tương thích là một, và điều kiện là phần tử $c$ ở góc dưới bên trái dương. Các phần tử này là $1$, $-1$ và $\frac14$, và ma trận thứ ba cũng có bình phương $-1$.
2. Ở đây $a = 0$ và $c = 3$, nên $\sigma = i/3$. Khi đó $w = (1 - \frac13)/(1 + \frac13) = \frac12$.
3. Từ $\langle J_0v, w \rangle = g(Av, w)$ ta được $A = \operatorname{diag}(4, 1)^{-1}J_0 = \begin{pmatrix} 0 & -\frac14 \\ 1 & 0 \end{pmatrix}$ và $-A^2 = \frac14I$. Vậy $J = 2A = \begin{pmatrix} 0 & -\frac12 \\ 2 & 0 \end{pmatrix}$. Tích trong của nó là $g_J = 2dq^2 + \frac12dp^2$, bằng một nửa của $g$.
:::

::: answer chk:slin-topology
1. Nếu $P$ là unita, thì $P^{\mathsf T}P = I$ và $S = I$. Nếu $P$ đối xứng và xác định dương, thì $S = P$ và $U = I$.
2. Định thức là $e^{4\pi it - 2\pi it} = e^{2\pi it}$, nên chỉ số là $1$.
3. Vòng hằng $A$ có chỉ số $0$. Theo @eq:slin-index-product, $\mu(AP) = \mu(P)$, và $\mu(P^{-1}) + \mu(P) = 0$ cho $\mu(P^{-1}) = -\mu(P)$.
4. Với $n = 1$, mặt cầu $S^{2n-1}$ là một đường tròn, có cùng số chiều với khoảng. Một vòng trơn có thể phủ kín nó, và khi đó không có điểm $a$ nào.
:::

::: answer chk:slin-lagrangian-grassmannian
1. Vectơ đơn vị là $e^{i\pi/4}$, và $\rho = e^{i\pi/2} = i$. Với $i\mathbb{R}^2$, lấy $u = iI$. Khi đó $\det u = -1$ và $\rho = 1$.
2. Theo quy tắc 2, chỉ số là $2 - 1 = 1$.
3. $3 \cdot 4/2 = 6$.
4. Vòng này là $e^{-2\pi it}\mathbb{R}^n$, với $\rho = (e^{-2\pi int})^2 = e^{-4\pi int}$. Vậy chỉ số là $-2n$. Theo quy tắc 3, nó là $0 + 2 \cdot (-n)$, vì dòng có chỉ số $-n$.
:::

::: answer chk:slin-williamson
1. Các bán trục là $1$ và $\frac13$, nên $r_1^2 = \frac13$ và $r_1 = 1/\sqrt3 = .577$. Với $P = \operatorname{diag}(\sqrt3, 1/\sqrt3)$ ta được $Q(Pz) = 3q^2 + 3p^2$.
2. Chỉ tích $r_1r_2$.
3. Các số của $B^4(r)$ là $r, r$. Theo @cor:slin-williamson-monotone, $1 \le r_1 \le r_2 \le 2$.
:::

::: answer chk:slin-nonsqueezing
1. Các hàng là $u = (1, 3)$ và $v = (0, 1)$, nên diện tích là $\pi\sqrt{10 - 9} = \pi$. Với $n = 1$, hình chiếu chính là ảnh, và một ánh xạ symplectic của mặt phẳng giữ nguyên diện tích.
2. Diện tích nhỏ nhất là $3\pi = \pi r_1^2$, nên bán kính là $\sqrt3$.
3. Bề rộng là $\infty$. Ánh xạ $q_j \mapsto q_j/r$, $p_j \mapsto rp_j$ là symplectic và đặt $B^4(r)$ vào trong tập này với mỗi $r$.
:::

::: answer chk:slin-rigidity
1. Cả hai đều nén. Với $T = P^{\mathsf T}$ và hai diện tích có hướng $a_1$ và $a_2$ của một cặp, ta có $\omega_0(u, v) = a_1 + a_2$ và $\omega_0(Tu, Tv) = 2a_1 + a_2$. Với $a_1 = -1$ và $a_2 = 2$, giá trị giảm từ $1$ xuống $0$, nên $P$ nén. Với $a_1 = 1$ và $a_2 = 0$, nó tăng từ $1$ lên $2$, nên $P^{-1}$ nén.
2. Với $n = 1$, chúng là các ma trận có định thức $-1$. Với $n = 2$, ánh xạ giữ nguyên $\omega_0 \wedge \omega_0$, nên định thức là $1$.
3. Trong Bước 1, nó dùng $T^{-1}$. Trong Bước 2, nó cần sự kiện $\omega_0(Tu, Tv)$ không phải bằng không với tất cả các cặp, vì sau đó nó chia cho $\lambda$.
:::

## Bài tập

::: solution exr:slin-coordinate-planes
Cho $e_j$ và $f_j$ là các vectơ của $q_j$ và $p_j$. Mặt phẳng của $e_1$ và $f_1$ và mặt phẳng của $e_2$ và $f_2$ là symplectic, và mỗi mặt phẳng là phần bù của mặt phẳng kia. Dạng bằng không trên bốn mặt phẳng $(e_1, e_2)$, $(e_1, f_2)$, $(f_1, e_2)$ và $(f_1, f_2)$. Vậy chúng là các không gian con Lagrange, và mỗi mặt phẳng là phần bù của chính nó.
:::

::: solution exr:slin-lines
Với một đường thẳng $W = \mathbb{R}v$ ta có $\omega(av, bv) = ab\,\omega(v, v) = 0$, nên $W$ là đẳng hướng. Với một siêu phẳng $H$, phần bù $H^\omega$ là một đường thẳng. Vậy $H^\omega \subseteq H^{\omega\omega} = H$. Một đường thẳng là một không gian con Lagrange khi và chỉ khi số chiều $1$ của nó bằng $n$, tức là trong mặt phẳng.
:::

::: solution exr:slin-sl2
Với $n = 1$, giá trị $\omega_0(v, w) = q(v)p(w) - p(v)q(w)$ là định thức của ma trận có các cột $v$ và $w$. Vậy $\omega_0(Pv, Pw) = \det(P)\,\omega_0(v, w)$, và $P$ là symplectic khi và chỉ khi $\det P = 1$. Trong $\mathbb{R}^4$, ma trận $\operatorname{diag}(\frac13, \frac13, 3, 3)$ theo thứ tự $(q_1, p_1, q_2, p_2)$ có định thức $1$ và nhân diện tích thứ nhất với $\frac19$.
:::

::: solution exr:slin-small-williamson
Các bán trục là $s = 1$ và $t = \frac12$, và $r_1^2 = st = \frac12$ theo @ex:slin-half-axes. Ma trận $P = \operatorname{diag}(\sqrt2, 1/\sqrt2)$ cho $Q(Pz) = 2q^2 + 2p^2$. Diện tích của hình elip là $\pi st = \pi/2$. Đây chính là $\pi r_1^2$, vì một ánh xạ symplectic của mặt phẳng giữ nguyên diện tích.
:::

::: solution exr:slin-mixed-kind
Các mặt phẳng $V_j$ trực giao với nhau đối với $\omega_0$. Vậy $\omega_0(v, w) = \sum_j \omega_0(v_j, w_j)$ với các phần trong $V_j$, và $v \in W^\omega$ khi và chỉ khi mỗi $v_j$ thuộc phần bù $W_j'$ của $W_j$ ở trong $V_j$. Vậy $W^\omega = \bigoplus_j W_j'$, trong đó $W_j' = V_j$ nếu $W_j = 0$, $W_j' = W_j$ nếu $W_j$ là một đường thẳng, và $W_j' = 0$ nếu $W_j = V_j$.

Không gian $W \cap W^\omega$ là tổng của các đường thẳng. Vậy $r$ là số các $j$ với $\dim W_j = 1$, và $k$ là số các $j$ với $\dim W_j = 2$. Không gian con $W$ là một không gian con Lagrange khi và chỉ khi mỗi $W_j$ là một đường thẳng, và nó là symplectic khi và chỉ khi không $W_j$ nào là một đường thẳng.
:::

::: solution exr:slin-common-complement
1. Chọn một cơ sở $e_1, \dots, e_r$ của $K = L \cap L'$ và mở rộng nó thành một cơ sở $e_1, \dots, e_n$ của $L$. Ánh xạ đưa $v \in L'$ đến hàm $\omega(\cdot, v)$ trên $L$ có hạt nhân $L' \cap L^\omega = K$, nên ảnh của nó có số chiều $n - r$. Mỗi hàm trong ảnh bằng không trên $K$, vì $\omega$ bằng không trên $L'$. Các hàm trên $L$ bằng không trên $K$ cũng lập thành một không gian có số chiều $n - r$. Vậy có $f_{r+1}, \dots, f_n$ trong $L'$ với $\omega(e_j, f_k) = \delta_{jk}$ với mọi $j$. Nếu $\sum_{j \le r} a_je_j + \sum_{k > r} b_kf_k = 0$, thì các giá trị với $e_k$ cho $b_k = 0$, và khi đó $a_j = 0$. Vậy $n$ vectơ này là một cơ sở của $L'$.

   Bao tuyến tính $S$ của các $e_j$ và $f_j$ với $j > r$ là symplectic. Không gian $S^\omega$ là symplectic, có số chiều $2r$ và chứa $K$. Theo @thm:slin-adapted-basis, cơ sở $e_1, \dots, e_r$ của $K$ mở rộng được thành một cơ sở symplectic của $S^\omega$ với các vectơ $f_1, \dots, f_r$. Hai phần gộp lại là cơ sở mà ta muốn.
2. Cho $L''$ là bao tuyến tính của $f_1, \dots, f_r$ và của $e_j + f_j$ với $j > r$. Với $j, k > r$ ta có $\omega(e_j + f_j, e_k + f_k) = \delta_{jk} - \delta_{jk} = 0$, và các giá trị khác cũng là $0$. Vậy $L''$ là một không gian con Lagrange. Cho $v = \sum_{i \le r} a_if_i + \sum_{j > r} b_j(e_j + f_j)$. Nếu $v \in L$, thì không $f$ nào xuất hiện trong nó, và mọi $a_i$ và $b_j$ bằng $0$. Nếu $v \in L'$, thì không $e_j$ nào với $j > r$ và không $f_i$ nào với $i \le r$ xuất hiện, và mọi hệ số lại bằng $0$.
:::

::: solution exr:slin-transversal-pairs
Theo @exr:slin-common-complement với $r = 0$, có một cơ sở symplectic với $L = \operatorname{span}(e_1, \dots, e_n)$ và $L' = \operatorname{span}(f_1, \dots, f_n)$. Ma trận có các cột này thuộc $\operatorname{Sp}(2n)$, và nó biến cặp $(\mathbb{R}^n, i\mathbb{R}^n)$ thành $(L, L')$. Vậy tác động trên các cặp là bắc cầu.

Một ma trận giữ nguyên cả $\mathbb{R}^n$ lẫn $i\mathbb{R}^n$ là $P = \operatorname{diag}(A, D)$ với các khối cỡ $n$. Điều kiện $P^{\mathsf T}J_0P = J_0$ trở thành $A^{\mathsf T}D = I$. Vậy nhóm con ổn định gồm các ma trận $\operatorname{diag}(A, (A^{\mathsf T})^{-1})$ với $A \in \mathrm{GL}_n(\mathbb{R})$.
:::

::: solution exr:slin-palindrome
Ma trận $P^{-1}$ đồng dạng với $P^{\mathsf T}$, nên nó có đa thức đặc trưng $\chi$. Với $\det P = 1$ và cỡ chẵn $2n$, ta được
$$ \chi(\lambda) = \det(\lambda - P^{-1}) = \det(P)\det(\lambda - P^{-1}) = \det(\lambda P - 1) = \lambda^{2n}\det(P - 1/\lambda) = \lambda^{2n}\chi(1/\lambda) . $$
Vậy hệ số của $\lambda^k$ là hệ số của $\lambda^{2n-k}$. Với $n = 2$, chia $\chi(\lambda) = 0$ cho $\lambda^2$. Với $\lambda^2 + 1/\lambda^2 = x^2 - 2$ ta được $x^2 - ax + b - 2 = 0$.
:::

::: solution exr:slin-graph
Cho $\Omega = \omega \oplus (-\omega)$. Nó là một dạng thay phiên, và nó không suy biến, vì mỗi phần trong hai phần không suy biến. Không gian $V \oplus V$ có số chiều $4n$, và đồ thị có số chiều $2n$. Vậy đồ thị là một không gian con Lagrange khi và chỉ khi $\Omega$ bằng không trên đó. Ta có
$$ \Omega\bigl( (v, Pv), (w, Pw) \bigr) = \omega(v, w) - \omega(Pv, Pw) . $$
Giá trị này là $0$ với mọi $v$ và $w$ khi và chỉ khi $P$ là symplectic.
:::

::: solution exr:slin-cayley-disc
Nửa mặt phẳng trên là tập các điểm $\sigma$ gần $i$ hơn gần $-i$, tức là có $|i - \sigma| < |i + \sigma|$. Vậy $|w| < 1$ khi và chỉ khi $\operatorname{Im}\sigma > 0$. Phương trình $w(i + \sigma) = i - \sigma$ có nghiệm $\sigma = i(1 - w)/(1 + w)$ với mỗi $w$ có $|w| < 1$, và không có nghiệm nào khác. Vậy ánh xạ là một song ánh.

Ma trận $U$ giao hoán với $J_0$. Vậy biến đổi của $UJU^{-1}$ là $UWU^{-1}$. Đây là ánh xạ $z \mapsto e^{i\theta}w\,\overline{e^{-i\theta}z} = e^{2i\theta}w\bar z$. Vậy $w$ trở thành $e^{2i\theta}w$: đĩa quay một góc gấp đôi.
:::

::: solution exr:slin-tamed-only
Ta có $|Wz| = c|z_2| \le c|z|$, nên $\lVert W \rVert < 1$, và $W(iz) = -iWz$. Hơn nữa $W^2 = 0$, nên $(1 - W)^{-1} = 1 + W$, và
$$ J = J_0(1 + W)^2 = J_0(1 + 2W) , \qquad J(z_1, z_2) = (iz_1 + 2ic\bar z_2, \ iz_2) . $$
Tọa độ thứ hai của $J^2z$ là $-z_2$. Tọa độ thứ nhất là $i(iz_1 + 2ic\bar z_2) + 2ic\,\overline{iz_2} = -z_1 - 2c\bar z_2 + 2c\bar z_2 = -z_1$. Vậy $J^2 = -1$.

Với dạng, $\omega_0(z, Jz) = \langle z, z + 2Wz \rangle = |z|^2 + 2c\operatorname{Re}(z_1z_2)$. Vì $2|z_1z_2| \le |z|^2$, giá trị này ít nhất là $(1 - c)|z|^2$. Vậy $J$ bị thuần hóa. Bây giờ cho $v = (1, 0)$ và $w = (0, 1)$. Khi đó $\omega_0(v, Jw) = \langle v, w + 2Ww \rangle = 2c$, và $\omega_0(w, Jv) = \langle w, v \rangle = 0$. Vậy $g_J$ không đối xứng.
:::

::: solution exr:slin-complex-line
1. Lấy $|a| = 1$. Ánh xạ $\zeta \mapsto \zeta a$ đưa mặt phẳng đến $\mathbb{C}a$, và nó giữ nguyên diện tích, vì $\omega_0(a, ia) = |a|^2 = 1$. Điểm $\zeta a$ nằm trong $E$ khi và chỉ khi $|\zeta|^2\kappa < 1$ với $\kappa = \sum_j |a_j|^2/r_j^2$. Vậy thiết diện có diện tích $\pi/\kappa$. Vì $\kappa \le \sum_j |a_j|^2/r_1^2 = 1/r_1^2$, diện tích này ít nhất là $\pi r_1^2$, và đẳng thức xảy ra với $a = (1, 0, \dots, 0)$. Theo @thm:slin-width-ellipsoid, đây là $w_L(E)$.
2. Theo @thm:slin-williamson, $E = P(E')$ với $P \in \operatorname{Sp}(2n)$ và một ellipsoid $E'$ như trong phần 1. Cho $J = PJ_0P^{-1}$, tương thích theo @lem:slin-unitary-basis. Các đường thẳng $J$-phức là các ảnh $P(\mathbb{C}a)$, và $P$ giữ nguyên các diện tích đối với $\omega_0$. Vậy diện tích nhỏ nhất là $w_L(E') = w_L(E)$.
3. Ma trận này là symplectic, nên $w_L(E) = \pi$. Với $\zeta = x + iy$, điểm $\zeta a = (\zeta, i\zeta)$ có các tọa độ $q_1 = x$, $p_1 = y$, $q_2 = -y$, $p_2 = x$. Dạng của $E$ là
$$ 9q_1^2 + \tfrac19p_1^2 + 9q_2^2 + \tfrac19p_2^2 = \bigl( 9 + \tfrac19 \bigr)(x^2 + y^2) = \tfrac{82}{9}|\zeta|^2 . $$
Thiết diện là đĩa $|\zeta|^2 < \frac{9}{82}$. Vì $\omega_0(a, ia) = 2$, diện tích của nó là $2\pi \cdot \frac{9}{82} = \frac{9\pi}{41} = .690$. Số này nhỏ hơn $w_L(E) = 3.142$. Vậy $J_0$ không phải là cấu trúc của phần 2 đối với $E$ này.
:::

::: solution exr:slin-exp
Các ma trận của $\mathfrak{sp}(2)$ là các ma trận thực $X$ cỡ $2 \times 2$ có vết $0$. Theo @thm:minp-cayley-hamilton, $X^2 = \delta I$ với $\delta = -\det X$. Cho $\mu$ là một số phức với $\mu^2 = \delta$. Chuỗi của hàm mũ cho $e^X = \cosh(\mu)I + \frac{\sinh\mu}{\mu}X$, trong đó hệ số của $X$ là $1$ khi $\mu = 0$.

*Điều kiện cần.* Số $\mu$ là thực hoặc thuần ảo, nên $\operatorname{tr}e^X = 2\cosh\mu \ge -2$. Nếu vết là $-2$, thì $\mu = i\pi(2m + 1)$ với một số nguyên $m$. Vậy $\sinh\mu = 0$ và $\mu \ne 0$, và $e^X = -I$.

*Điều kiện đủ.* Trước hết $-I = e^{\pi J_0}$. Bây giờ cho $\tau = \frac12\operatorname{tr}P > -1$, và cho $Y = P - \tau I$. Ma trận này có vết $0$, và $P^2 - 2\tau P + I = 0$ cho $Y^2 = (\tau^2 - 1)I$. Nếu $\tau > 1$, viết $\tau = \cosh\mu$ với $\mu > 0$ và đặt $X = \frac{\mu}{\sinh\mu}Y$. Khi đó $X^2 = \mu^2I$ và $e^X = \tau I + Y = P$. Nếu $-1 < \tau < 1$, viết $\tau = \cos\theta$ với $0 < \theta < \pi$ và đặt $X = \frac{\theta}{\sin\theta}Y$. Khi đó $X^2 = -\theta^2I$ và $e^X = \cos(\theta)I + \frac{\sin\theta}{\theta}X = P$. Nếu $\tau = 1$, thì $Y^2 = 0$ và $e^Y = I + Y = P$.

Vậy $\operatorname{diag}(-2, -\frac12)$ không phải là hàm mũ của một ma trận nào, và ma trận $-P$ với phép trượt $P$ của @ex:slin-shear-polar cũng không phải.
:::

::: solution exr:slin-triple
Cho $q(v_1, v_2, v_3)$ là dạng này.

1. Một phép đổi chỗ vòng quanh của ba không gian con không làm $q$ thay đổi. Nếu $L_1$ và $L_3$ đổi chỗ cho nhau, dạng mới là $\omega(v_3, v_2) + \omega(v_2, v_1) + \omega(v_1, v_3) = -q$, và $s$ đổi dấu. Mỗi phép đổi chỗ hai vị trí là phép này, với các phép đổi chỗ vòng quanh đi sau hoặc đi trước. Nếu hai trong các không gian con bằng nhau, việc đổi chỗ chúng không thay đổi gì, nên $s = -s$ và $s = 0$.
2. Ta có $V = L_1 \oplus L_3$, nên $x_1$ và $x_3$ là các hàm tuyến tính của $v_2$. Dạng symplectic bằng không trên $L_1$ và trên $L_3$, nên
$$ q = \omega(v_1, x_3) + \omega(x_1, v_3) - \omega(v_1, v_3) = -\omega(v_1 - x_1, v_3 - x_3) + \omega(x_1, x_3) . $$
Đặt $y_1 = v_1 - x_1 \in L_1$ và $y_3 = v_3 - x_3 \in L_3$. Khi đó $(y_1, v_2, y_3)$ là các tọa độ tuyến tính mới trên tổng của ba không gian con. Số hạng thứ nhất đổi dấu theo $y_1$, nên nó có số bình phương dương bằng số bình phương âm. Vậy $s$ là hiệu $n_+ - n_-$ của dạng $\omega(x_1, x_3)$ theo $v_2 \in L_2$. Vì $\dim L_2 = n$, ta được $|s| \le n$.
3. Lấy $v_2 = (\frac12, \frac{\sqrt3}{2})$. Khi đó $x_1 = (1, 0)$ và $x_3 = (-\frac12, \frac{\sqrt3}{2})$, và $\omega_0(x_1, x_3) = \frac{\sqrt3}{2} > 0$. Vậy $s = 1$.
:::

::: solution exr:slin-crossing
Cho $a_1(t), \dots, a_n(t)$ là các trị riêng của $A(t)$. Ma trận $1 + iA$ có các cột là một cơ sở thực của $L_A$, và định thức của nó là $\prod_j (1 + ia_j)$. Vậy
$$ \rho(L_A) = \prod_{j=1}^n \frac{(1 + ia_j)^2}{1 + a_j^2} = e^{i\alpha} , \qquad \alpha = 2\sum_{j=1}^n \arctan a_j . $$
Hàm $\alpha(t)$ liên tục trừ tại các thời điểm $t_k$. Nếu một trị riêng tiến đến $+\infty$ từ bên trái và đến $-\infty$ từ bên phải, thì số hạng $2\arctan a_j$ của nó nhảy từ $\pi$ xuống $-\pi$, và các số hạng khác có cùng giới hạn ở hai phía. Vậy $\alpha$ nhảy một lượng $-2\pi$. Trong trường hợp kia nó nhảy một lượng $2\pi$.

Cho $N(t)$ là số các $t_k < t$ thuộc loại thứ nhất trừ đi số các thời điểm như vậy thuộc loại thứ hai. Hàm $\alpha + 2\pi N$ có một mở rộng liên tục $\theta$ lên $[0, 1]$, và $\rho(L(t)) = e^{i\theta(t)}$. Vì $L(1) = L(0)$, ta có $\alpha(1) = \alpha(0)$. Vậy bậc của $\rho \circ L$ là $(\theta(1) - \theta(0))/2\pi = N(1)$.

Đường thẳng $e^{\pi it}\mathbb{R}$ là đồ thị của $A(t) = \tan\pi t$. Nó gặp $i\mathbb{R}$ tại $t = \frac12$, với $+\infty$ ở bên trái. Vậy chỉ số là $1$, như trong @ex:slin-loops.
:::

::: solution exr:slin-compact
*Một tích trong.* Theo @thm:lgp-closed-subgroup, $K$ là một nhóm Lie. Nếu nó hữu hạn, ta lấy tổng thay cho tích phân. Trong trường hợp tổng quát, lấy một cơ sở của không gian đối tiếp xúc của $K$ tại $1$, dời nó đến mọi điểm bằng các phép tịnh tiến phải, và cho $dk$ là tích của các dạng này. Đây là một dạng thể tích, và nó định hướng $K$. Các phép tịnh tiến phải giữ nguyên nó, nên chúng giữ nguyên hướng và tích phân. Thể tích của nhóm compact này là hữu hạn. Đặt
$$ g(v, w) = \int_K \langle kv, kw \rangle\,dk . $$
Dạng này song tuyến tính và đối xứng, và $g(v, v) > 0$ với $v \ne 0$. Với $h \in K$ ta được $g(hv, hw) = \int_K \langle khv, khw \rangle\,dk = g(v, w)$.

*Một cấu trúc.* Cho $J$ là cấu trúc của $g$ trong @prop:slin-polar-structure. Mỗi $k \in K$ là một đẳng cấu symplectic từ $\mathbb{R}^{2n}$ lên chính nó với $k^*g = g$. Vậy mệnh đề cho $J = k^{-1}Jk$: nhóm $K$ giao hoán với $J$.

*Một cơ sở.* Theo @lem:slin-unitary-basis, $J = PJ_0P^{-1}$ với $P \in \operatorname{Sp}(2n)$. Với $k \in K$, ma trận $P^{-1}kP$ là symplectic và giao hoán với $J_0$. Theo @prop:slin-unitary, nó thuộc $U(n)$.
:::

::: solution exr:slin-random
Gói `examples/G16/linear` có các hàm này, và phép thử `TestRandom` của nó thực hiện thí nghiệm này. Một ma trận symplectic ngẫu nhiên là tích của sáu phép trượt $\begin{pmatrix} I & A \\ 0 & I \end{pmatrix}$ và $\begin{pmatrix} I & 0 \\ A & I \end{pmatrix}$ xen kẽ nhau. Các khối $A$ của chúng đối xứng, và các phần tử của các khối này là các số ngẫu nhiên có phân phối chuẩn.

1. Với ma trận ngẫu nhiên $M$ đầu tiên, chương trình cho $r_1^2 = .1673$ và $r_2^2 = 10.3348$. Với $100$ ma trận ngẫu nhiên $P$, thay đổi tương đối lớn nhất của các số này là $4 \cdot 10^{-7}$. Đây là sai số làm tròn.
2. Hình chiếu nhỏ nhất trong $10^4$ hình chiếu lên mặt phẳng của $q_1$ và $p_1$ là $1.00004\pi$, cao hơn một chút so với cận $\pi$ của @prop:slin-shadow. Trên mặt phẳng của $q_1$ và $q_2$, hình chiếu nhỏ nhất là $.0864\pi$. Ở đó mệnh đề không nói lên điều gì.
:::

::: solution exr:slin-lean
Khẳng định thứ nhất là một bổ đề của Mathlib. Với khẳng định thứ hai, ta dùng nghịch đảo trong nhóm, với các phương trình chính là các tiên đề của một nhóm.

```lean
open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    Aᵀ ∈ symplecticGroup (Fin 2) ℝ :=
  SymplecticGroup.transpose_mem hA

open Matrix in
example (A : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ)
    (hA : A ∈ symplecticGroup (Fin 2) ℝ) :
    ∃ B ∈ symplecticGroup (Fin 2) ℝ, B * A = 1 ∧ A * B = 1 := by
  let a : symplecticGroup (Fin 2) ℝ := ⟨A, hA⟩
  exact ⟨(a⁻¹).1, (a⁻¹).2, congrArg Subtype.val (inv_mul_cancel a),
    congrArg Subtype.val (mul_inv_cancel a)⟩
```

Theo `SymplecticGroup.coe_inv`, nghịch đảo là ma trận $-J_0A^{\mathsf T}J_0$ của @eq:slin-matrix-tests.
:::
