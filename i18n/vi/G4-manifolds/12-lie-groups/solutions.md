---
title: Lời giải
source: content/G4-manifolds/12-lie-groups/solutions.md
source_hash: "aaa63cb2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lgp-lie-groups
1. Tích của các ma trận của $(x, y, z)$ và $(x', y', z')$ là ma trận của $(x + x', y + y', z + z' + xy')$, và nghịch đảo của $(x, y, z)$ là $(-x, -y, xy - z)$. Cả hai đều là đa thức, nên nhóm này là một nhóm Lie trên đa tạp $\mathbb{R}^3$.
2. $(1 + i)(1 + j) = 1 + i + j + k$ và $(1 + j)(1 + i) = 1 + i + j - k$. Cả hai đều có chuẩn $2 = \sqrt{2} \cdot \sqrt{2}$.
3. $L_{(a, b)}(x, y) = (ax, by)$ có vi phân $\operatorname{diag}(a, b)$, nên $E_1 = x \, \partial/\partial x$ và $E_2 = y \, \partial/\partial y$.
:::

::: answer chk:lgp-matrix-groups
1. $6$, $8$ và $9$.
2. Với $a = b = c = d = \frac{1}{2}$, ma trận là $\frac{1}{2}\begin{pmatrix} 1 + i & -1 - i \\ 1 - i & 1 - i \end{pmatrix}$, với định thức $\frac{1}{4}\big( (1 + i)(1 - i) + (1 + i)(1 - i) \big) = 1$.
3. Hai tập này mở, rời nhau và phủ $\mathrm{GL}_n(\mathbb{R})$. Tập thứ hai là ảnh của tập thứ nhất qua $A \mapsto \operatorname{diag}(-1, 1, \dots, 1) A$, một đồng phôi, nên nó cũng liên thông. Thành phần đơn vị là $\det > 0$.
:::

::: answer chk:lgp-lie-algebra
1. $L_a(x) = ax$, nên các trường bất biến trái là $c \, x \, \partial/\partial x$. Với $c = 1$, đường cong tích phân qua $1$ là nghiệm của $x' = x$, nên nó là $e^t$.
2. $\mathbf{a} \times \mathbf{b} = (0, -1, 1)$, và hoán tử của hai ma trận là ma trận $\hat{\mathbf{w}}$ của $\mathbf{w} = (0, -1, 1)$.
3. $EF = \operatorname{diag}(1, 0)$ và $FE = \operatorname{diag}(0, 1)$, nên $EF - FE = H$.
:::

::: answer chk:lgp-exponential
1. $\operatorname{diag}(e^t, e^{-t})$, và $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$, vì bình phương của ma trận thứ hai bằng $0$.
2. $\gamma(t) = (1, t)$: theo @eq:lgp-affine, $(1, s)(1, t) = (1, s + t)$, và $\gamma'(0) = \partial/\partial b$.
3. Không. Vết của nó là $-2$, và theo chứng minh của @prop:lgp-sl2-not-onto, một hàm mũ có vết $-2$ thì bằng $-I$.
:::

::: answer chk:lgp-closed-subgroups
1. Với $\mathbf{x} \in \mathbb{R}^3$, $R \hat{\mathbf{w}} R^{\mathsf{T}} \mathbf{x} = R(\mathbf{w} \times R^{\mathsf{T}}\mathbf{x}) = R\mathbf{w} \times RR^{\mathsf{T}}\mathbf{x} = R\mathbf{w} \times \mathbf{x}$.
2. Nếu $e^{tX}$ là tam giác trên với $1$ trên đường chéo với mọi $t$, thì đạo hàm $X$ của nó tại $t = 0$ là tam giác trên ngặt. Ngược lại $e^{tcE} = I + tcE$. Vậy đại số Lie được sinh bởi $E$.
3. Có: $e^{i\theta} \mapsto R_{2\theta}$ trơn và bảo toàn phép nhân. Đạo hàm của nó biến $i$ thành $2J_2$, và hạt nhân của nó là $\{1, -1\}$.
:::

::: answer chk:lgp-actions
1. Các quỹ đạo là $\{0\}$, với nhóm con ổn định $SO(2)$, và các đường tròn $\lVert x \rVert = r > 0$, với các nhóm con ổn định tầm thường. Mỗi đường tròn là $SO(2)/\{I\}$, và điểm là $SO(2)/SO(2)$.
2. $\operatorname{Im}\frac{az + b}{cz + d} = \frac{\operatorname{Im} z}{|cz + d|^2} > 0$, và hợp các ánh xạ ứng với nhân các ma trận. Phương trình $ai + b = i(ci + d)$ cho $a = d$ và $b = -c$, với $a^2 + b^2 = 1$, một ma trận quay. Hiệu các số chiều là $3 - 1 = 2$.
3. $\exp(tv_1) = (e^t, 0)$ tác động bởi $x \mapsto e^t x$, với phần tử sinh $V_1 = x \, \partial/\partial x$. $\exp(tv_2) = (1, t)$ tác động bởi $x \mapsto x + t$, với phần tử sinh $V_2 = \partial/\partial x$. Khi đó $[V_1, V_2] = -\partial/\partial x = -V_2$, trong khi $[v_1, v_2] = v_2$, đúng như quy tắc của @sec:lgp-actions.
:::

::: answer chk:lgp-su2-so3
1. $q = \cos\frac{\pi}{4} + \sin\frac{\pi}{4} j$ cho phép quay góc $\pi/2$ quanh $e_2$. Với $a = c = 1/\sqrt{2}$ và $b = d = 0$, @eq:lgp-rotation-matrix cho ma trận có các hàng $(0, 0, 1)$, $(0, 1, 0)$, $(-1, 0, 0)$, biến $e_1$ thành $-e_3$ và $e_3$ thành $e_1$.
2. $\pm\mathbf{n}$ cho phép quay góc $\pi$ quanh $\mathbf{n}$, và $\pm 1$ cho ánh xạ đồng nhất.
3. Vì $\mathbf{n}^2 = -1$, đường cong $\varphi \mapsto \cos\varphi + \sin\varphi \, \mathbf{n}$ là một nhóm con một tham số của $S^3$ với vận tốc $\mathbf{n}$, như với $e^{i\varphi}$. Vậy nó là $\exp(\varphi\mathbf{n})$. Theo phần 2 của @thm:lgp-su2-so3 và @eq:lgp-rodrigues, $\rho(\exp(\frac{\theta}{2}\mathbf{n})) = R(\mathbf{n}, \theta) = \exp(\theta\hat{\mathbf{n}})$, và $d\rho_1(\frac{\theta}{2}\mathbf{n}) = \theta\hat{\mathbf{n}}$.
:::

::: answer chk:lgp-link-g2
1. $RK_1 - K_1R = E_{23} + E_{32} = K_2$, và $K_1K_2 - K_2K_1 = E_{12} - E_{21} = -R$, trong đó $E_{ij}$ là ma trận có $1$ ở vị trí $(i, j)$.
2. $[K_2 - R, K_2 + R] = 2[K_2, R] = -2[R, K_2] = 2K_1$, ảnh của $H$.
3. Các ma trận $\operatorname{diag}(Q, 1)$ với $Q \in O(2)$. Những ma trận có $\det Q = -1$, các phép phản xạ qua các mặt phẳng chứa $e_3$, đảo ngược định hướng.
:::

## Bài tập

::: solution exr:lgp-so4-dimension
Các ma trận $E_{ij} - E_{ji}$ với $i < j$ lập thành một cơ sở của $\mathfrak{so}(4)$, và có $\binom{4}{2} = 6$ ma trận như vậy. $\dim U(2) = 4$. Nhóm $SL(2, \mathbb{C})$ được cắt ra từ $\mathrm{GL}_2(\mathbb{C})$, có số chiều thực $8$, bởi phương trình phức $\det = 1$, tức là hai phương trình thực, nên số chiều của nó là $6$. Các nhóm $SO(4)$ và $U(2)$ là compact, vì chúng là các tập ma trận đóng và bị chặn. $SL(2, \mathbb{C})$ không compact, vì nó chứa $\operatorname{diag}(t, 1/t)$ với mọi $t > 0$.
:::

::: solution exr:lgp-so3-commutator
$\mathbf{a} \times \mathbf{b} = (2 \cdot (-1) - 0 \cdot 1, \ 0 \cdot 0 - 1 \cdot (-1), \ 1 \cdot 1 - 2 \cdot 0) = (-2, 1, 1)$. Tích các ma trận cho $\hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}} = \begin{pmatrix} 0 & -1 & 1 \\ 1 & 0 & 2 \\ -1 & -2 & 0 \end{pmatrix}$, chính là $\hat{\mathbf{w}}$ với $\mathbf{w} = (-2, 1, 1)$.
:::

::: solution exr:lgp-rotation-exp
$J_2^{2m} = (-1)^m I$ và $J_2^{2m+1} = (-1)^m J_2$, nên $e^{tJ_2} = \cos t \, I + \sin t \, J_2 = R_t$. Khi đó $e^{sJ_2}e^{tJ_2} = e^{(s + t)J_2}$ vì $sJ_2$ và $tJ_2$ giao hoán, và $R_t = I$ khi và chỉ khi $t \in 2\pi\mathbb{Z}$.
:::

::: solution exr:lgp-gl-bracket
Với $g = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$, ta có $A^L = (0, p, 0, r)$ và $B^L = (q, 0, s, 0)$ trong các tọa độ $(p, q, r, s)$. Khi đó $D B^L \, A^L = (p, 0, r, 0)$ và $D A^L \, B^L = (0, q, 0, s)$, nên $[A^L, B^L] = (p, -q, r, -s)$. Đây là $gH$ với $H = AB - BA = \operatorname{diag}(1, -1)$. Với các trường bất biến phải, $A^R = (r, s, 0, 0)$ và $B^R = (0, 0, p, q)$, nên $[A^R, B^R] = (0, 0, r, s) - (p, q, 0, 0) = (-p, -q, r, s)$, chính là $-Hg$. Dấu bị đảo ngược.
:::

::: solution exr:lgp-log-rotation
1. Theo @lem:smf-axis, $R = R(\mathbf{n}, \theta)$ với $0 \le \theta \le \pi$. Từ @eq:lgp-rodrigues, $\operatorname{tr} R = 3 + (1 - \cos\theta) \operatorname{tr} K^2 = 3 - 2(1 - \cos\theta) = 1 + 2\cos\theta$, vì $\operatorname{tr} K^2 = -2$. Các điều kiện loại trừ $\theta = 0$ và $\theta = \pi$. Các số hạng $I$ và $K^2$ đối xứng còn $K$ phản đối xứng, nên $R - R^{\mathsf{T}} = 2\sin\theta \, K$.
2. Ma trận có các cột $e_2, e_3, e_1$ và vết $0$, nên $\cos\theta = -\frac{1}{2}$ và $\theta = 2\pi/3$. Khi đó $R - R^{\mathsf{T}} = \hat{\mathbf{w}}$ với $\mathbf{w} = (1, 1, 1)$, và $\mathbf{n} = (1, 1, 1)/\sqrt{3}$.
:::

::: solution exr:lgp-det-diagonal
Từ chuỗi ta có $e^A = P e^D P^{-1}$, nên $\det e^A = \det e^D = \prod e^{d_i} = e^{\sum d_i} = e^{\operatorname{tr} D} = e^{\operatorname{tr} A}$. Một ma trận có $n$ trị riêng phân biệt thì chéo hóa được, và mỗi ma trận là giới hạn của các ma trận như vậy, bằng cách thay đổi một chút đường chéo của dạng tam giác của nó. Cả $\det e^A$ và $e^{\operatorname{tr} A}$ đều liên tục theo $A$, nên đẳng thức đúng trên bao đóng, tức là trên toàn bộ $M(n, \mathbb{C})$.
:::

::: solution exr:lgp-unitary-sphere
1. Mỗi vectơ đơn vị $z$ là cột cuối của một ma trận unita: bổ sung nó thành một cơ sở trực chuẩn của $\mathbb{C}^n$ bằng Gram-Schmidt. Nếu $Ae_n = e_n$, các cột còn lại trực giao với $e_n$, nên $A = \operatorname{diag}(B, 1)$ với $B \in U(n - 1)$.
2. $n^2 - (n - 1)^2 = 2n - 1$.
3. Theo @eq:lgp-su2, một ma trận của $SU(2)$ được xác định bởi cột đầu tiên $(\alpha, \beta)$ của nó, cột này có thể là một vectơ đơn vị bất kỳ của $\mathbb{C}^2$. Vậy $A \mapsto Ae_1$ là một song ánh $SU(2) \to S^3$, và nhóm con ổn định của $e_1$ là $\{I\}$.
:::

::: solution exr:lgp-section
1. $A$ giữ cố định $e_1$ và biến $e_2 \mapsto e_3$ và $e_3 \mapsto -e_2$, nên $\operatorname{tr} A = 1$, $A_{32} = 1$ và $A_{23} = -1$. Khi đó $a = \frac{1}{2}\sqrt{2}$, $b = 2/(4a) = \frac{1}{2}\sqrt{2}$ và $c = d = 0$. Vậy $s(A) = (1 + i)/\sqrt{2} = \cos\frac{\pi}{4} + \sin\frac{\pi}{4} i$, đúng như phần 2 của định lý cho với $\mathbf{n} = i$ và $\theta = \pi/2$.
2. Trên tập mở của $M(3, \mathbb{R})$ nơi $1 + \operatorname{tr} A > 0$, các công thức của @eq:lgp-section trơn, vì căn bậc hai trơn trên $(0, \infty)$ và $4a > 0$. Vậy $s$ là thu hẹp của một ánh xạ trơn lên đa tạp con $V_I$.
3. Nếu $S$ tồn tại, thì $t \mapsto S(\gamma(t))$ sẽ là một phép nâng liên tục của $\gamma$ xuất phát từ $q_0 = S(I)$, với cùng giá trị $S(I)$ tại $t = 2\pi$. Phép nâng $q_0 \tilde{\gamma}(t)$ cũng xuất phát từ $q_0$, nên theo tính duy nhất trong @lem:lgp-lifting, hai phép nâng trùng nhau. Nhưng $q_0 \tilde{\gamma}(2\pi) = -q_0 \ne q_0$.
:::

::: solution exr:lgp-right-invariant
$R_{(c, d)}(a, b) = (ac, ad + b)$, nên $v_1^R(c, d) = c \, \partial/\partial a + d \, \partial/\partial b$ và $v_2^R = \partial/\partial b$. Theo @prop:vff-bracket-coordinates, $[v_1^R, v_2^R] = -\partial/\partial b = -v_2^R$, trong khi $[E_1, E_2] = E_2$. Với khẳng định tổng quát, $\iota \circ L_g = R_{g^{-1}} \circ \iota$, và $d\iota_e = -\mathrm{id}$, vì $\iota(\exp tv) = \exp(-tv)$. Vậy $d\iota_g\big( v^L(g) \big) = d(R_{g^{-1}})_e(-v) = -v^R(g^{-1})$: trường $v^L$ liên hệ $\iota$ với $-v^R$. Theo mục 4 của @thm:vff-bracket-jacobi, $[v, w]^L$ liên hệ $\iota$ với $[-v^R, -w^R] = [v^R, w^R]$, và nó cũng liên hệ $\iota$ với $-[v, w]^R$. Vậy $[v^R, w^R] = -[v, w]^R$.
:::

::: solution exr:lgp-gl2-not-onto
1. $-I = e^{\pi J_2}$ với $J_2$ của @exr:lgp-rotation-exp. Nếu $X$ có một trị riêng thực $\lambda$, thì $e^X$ có trị riêng $e^\lambda > 0$, nên $e^X \ne -I$.
2. $X$ giao hoán với mỗi lũy thừa của $X$, nên giao hoán với $e^X = g$. Vì $g = -I + E$, nó giao hoán với $E$. Viết $X = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$, hệ thức $XE = EX$ cho $r = 0$ và $p = s$, nên $X = pI + qE$.
3. Khi đó $e^X = e^p(I + qE)$, với trị riêng $e^p > 0$. Nhưng $g$ có trị riêng $-1$.
:::

::: solution exr:lgp-so4
1. $|p x \bar{q}| = |x|$, nên $F_{(p, q)}$ trực giao, và $F_{(p, q)}F_{(p', q')}(x) = pp' x \bar{q}' \bar{q} = F_{(pp', qq')}(x)$. Các phần tử ma trận là đa thức, và $\det F = 1$ trên tập liên thông $S^3 \times S^3$ vì nó bằng $1$ tại $(1, 1)$.
2. Nếu $p x \bar{q} = x$ với mọi $x$, thì $x = 1$ cho $p = q$, và khi đó $p$ giao hoán với mọi $x$, nên $p = \pm 1$. Hạt nhân là $\{(1, 1), (-1, -1)\}$.
3. Đạo hàm là $(u, w) \mapsto (x \mapsto ux - xw)$ với $u$ và $w$ thuần ảo. Nếu $ux = xw$ với mọi $x$, thì $x = 1$ cho $u = w$, và khi đó $u$ giao hoán với mọi $x$, nên $u = 0$. Vậy đạo hàm là đơn ánh từ một không gian có số chiều $6$ vào $\mathfrak{so}(4)$, có số chiều $6$.
:::

::: solution exr:lgp-closed-real
1. Tập này là một không gian con tuyến tính của $\mathbb{R}$, nên nó là $\{0\}$ hoặc $\mathbb{R}$.
2. Nếu có $x_k \in H$ với $x_k \ne 0$ và $x_k \to 0$, thì với mỗi $t$, các bội $m_k x_k$, với $m_k$ là phần nguyên của $t/x_k$, nằm trong $H$ và dần tới $t$. Vậy $t \in H$, và tập của phần 1 là $\mathbb{R}$. Vậy trong trường hợp thứ nhất $H \cap (-\varepsilon, \varepsilon) = \{0\}$, và $H$ rời rạc. Nếu $H \ne \{0\}$, gọi $c$ là phần tử dương nhỏ nhất, phần tử này tồn tại vì $H$ đóng và rời rạc. Với $h \in H$, $h - c\lfloor h/c \rfloor \in H \cap [0, c)$, nên nó bằng $0$, và $H = c\mathbb{Z}$. Trong trường hợp thứ hai $H = \mathbb{R}$.
3. Một nhóm con đóng của $S^1$ có nghịch ảnh đóng $H$ trong $\mathbb{R}$ qua $t \mapsto e^{it}$, và nghịch ảnh này chứa $2\pi\mathbb{Z}$. Vậy $H = \mathbb{R}$ hoặc $H = c\mathbb{Z}$ với $2\pi = mc$, và ảnh là $S^1$ hoặc nhóm cyclic cấp $m$.
:::

::: solution exr:lgp-lie1888
1. $e^{tE}$ tác động bởi $x \mapsto x + t$, $e^{tH}$ bởi $x \mapsto e^{2t}x$ và $e^{tF}$ bởi $x \mapsto x/(tx + 1)$. Đạo hàm của chúng tại $t = 0$ là $1$, $2x$ và $-x^2$.
2. Trên đường thẳng, $[f\,\partial/\partial x, g\,\partial/\partial x] = (fg' - gf')\,\partial/\partial x$. Vậy $[V_E, V_H] = 2V_E$, $[V_F, V_H] = -2V_F$ và $[V_E, V_F] = -2x\,\partial/\partial x = -V_H$. Mỗi móc là $-V$ của móc Lie tương ứng trong @eq:lgp-sl2-brackets, dấu của một tác động trái.
3. $[x^2\,\partial/\partial x, x^3\,\partial/\partial x] = (3x^4 - 2x^4)\,\partial/\partial x = x^4\,\partial/\partial x$, không thuộc không gian sinh bởi bốn trường đó.
:::

::: solution exr:lgp-vonneumann1929
1. $\gamma$ liên tục với $\gamma(0) = I$, và miền xác định của $\log$ là một lân cận của $I$.
2. $\gamma(t/2)^2 = \gamma(t)$, và cả $2\log\gamma(t/2)$ lẫn $\log\gamma(t)$ đều là các lôgarit nhỏ của $\gamma(t)$, nên chúng bằng nhau theo tính đơn ánh của $\exp$ gần $0$. Theo quy nạp $\log\gamma(t/2^k) = 2^{-k}\log\gamma(t)$, và sau đó $\log\gamma(mt/2^k) = m 2^{-k} \log\gamma(t)$ chừng nào $m/2^k \le 1$, vì $\gamma(mt/2^k) = \gamma(t/2^k)^m$ vẫn ở gần $I$.
3. Cố định một $t_0$ nhỏ và đặt $A = \log\gamma(t_0)/t_0$. Khi đó $\gamma(s) = e^{sA}$ với $s = rt_0$, $r$ là số hữu tỉ nhị phân trong $[0, 1]$, theo tính liên tục đẳng thức đúng với mọi $s \in [0, t_0]$, và theo tính chất đồng cấu đẳng thức đúng với mọi $s$.
:::

::: solution exr:lgp-hamilton1844
1. Với $q = a + v$, $v$ thuần ảo, $q\bar{q} = (a + v)(a - v) = a^2 - v^2 = a^2 + |v|^2$. Vậy $q \cdot \bar{q}/|q|^2 = 1$.
2. Viết $p = a + bi + cj + dk$ và $q = e + fi + gj + hk$, và khai triển $|p|^2 |q|^2 = |pq|^2$. Phần thực của $pq$ là $ae - bf - cg - dh$, và các phần còn lại cho đẳng thức Euler $(a^2 + b^2 + c^2 + d^2)(e^2 + f^2 + g^2 + h^2) = (ae - bf - cg - dh)^2 + (af + be + ch - dg)^2 + (ag - bh + ce + df)^2 + (ah + bg - cf + de)^2$.
3. Với $q = a + v$, $q^2 = a^2 - |v|^2 + 2av$. Nếu $q^2 = -1$, thì $av = 0$ và $a^2 - |v|^2 = -1$. Trường hợp $v = 0$ cho $a^2 = -1$, điều này không thể xảy ra, nên $a = 0$ và $|v| = 1$.
:::

::: solution exr:lgp-rodrigues1840
1. $\cos\frac{\theta}{2}(1 + \tan\frac{\theta}{2}\mathbf{n}) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$, và phần 2 của @thm:lgp-su2-so3 áp dụng được.
2. $q_2 q_1 = c_1 c_2 (1 + \mathbf{r}_2)(1 + \mathbf{r}_1) = c_1 c_2 (1 - \mathbf{r}_2 \cdot \mathbf{r}_1 + \mathbf{r}_1 + \mathbf{r}_2 + \mathbf{r}_2 \times \mathbf{r}_1)$ theo @eq:lgp-pure-product, với $c_i = \cos\frac{\theta_i}{2}$. Phần vectơ của nó chia cho phần thực của nó là $\mathbf{r}$.
3. $\mathbf{r}_1 = e_1$ và $\mathbf{r}_2 = e_2$ cho $\mathbf{r} = e_1 + e_2 - e_3$. Vậy $\tan\frac{\theta}{2} = \sqrt{3}$, phép quay góc $2\pi/3$ quanh $(1, 1, -1)/\sqrt{3}$.
:::

::: solution exr:lgp-compute
1. Với $\mathbf{w} = (1, 2, 2)$, hai ma trận khớp nhau tới khoảng $10^{-15}$. Với $t = 10, 100, 1000$, các hiệu khoảng $2 \cdot 10^{-14}$, $2 \cdot 10^{-13}$ và $10^{-12}$. Sai số tăng gần như tỉ lệ với $\lVert t\mathbf{w} \rVert$, do các phép bình phương, và vẫn nằm rất xa dưới mọi sai số nhìn thấy được.
2. Trong các tọa độ thực $(x_1, y_1, x_2, y_2)$ của $\mathbb{C}^2$, sắp lại thứ tự từ các tọa độ của @sec:lgp-matrix-groups, dạng thực của $\operatorname{diag}(i, -i)$ là ma trận khối $\operatorname{diag}(J_2, -J_2)$, và hàm mũ của nó là $\operatorname{diag}(R_t, R_{-t})$. Nó bằng $-I$ lần đầu tại $t = \pi$, và bằng $I$ lần đầu tại $t = 2\pi$, và chương trình tìm ra các giá trị này với độ chính xác bằng bước tìm kiếm của nó.
3. Với ma trận ngẫu nhiên có hạt giống $7$, cả hai vế đều bằng $1.82005310643$, với hiệu tương đối gần $6 \cdot 10^{-15}$. Với $q = \frac{1}{2}(1 + i - j + k)$, các ma trận của $q$ và $-q$ khớp nhau chính xác, vì mỗi phần tử là tích của hai tọa độ.
:::

::: solution exr:lgp-lean
```lean
import Mathlib.Geometry.Manifold.Instances.Sphere
open scoped Manifold ContDiff

example : LieGroup (𝓡 1) ω Circle := inferInstance

example : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => z⁻¹) :=
  contMDiff_inv (𝓡 1) ω

example (w : Circle) : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => w * z) :=
  contMDiff_const.mul contMDiff_id
```
Thể hiện được tìm bởi `inferInstance`, từ tệp về mặt cầu chứng minh nó. Phép nghịch đảo là giải tích theo `contMDiff_inv`, đúng trong mọi nhóm Lie. Một phép tịnh tiến trái là tích của một ánh xạ hằng và ánh xạ đồng nhất, nên `ContMDiff.mul` áp dụng được. Tệp đã được kiểm tra với Mathlib.
:::
