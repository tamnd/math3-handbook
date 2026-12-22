---
title: "Lời giải"
source: content/G8-riemannian-geometry/01-riemannian-metrics/solutions.md
source_hash: "145eeb43"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmet-opening
1. Tốc độ là $1$, nên độ dài là $2\pi$.
2. Mặt trụ phẳng: trong các tọa độ $(\theta, z)$, mêtric của nó là $d\theta^2 + dz^2$. Nó không bị chặn, nên nó không có điểm nào xa gốc tọa độ nhất.
:::

::: answer chk:rmet-frames
1. Mêtric này là $(dx + x \, dy)^2 + dy^2$. Vậy $\omega^1 = dx + x \, dy$, $\omega^2 = dy$ là một đối khung trực chuẩn, và khung của nó là $E_1 = \partial_x$, $E_2 = \partial_y - x \, \partial_x$.
2. Ta có $\nabla x = e^{-2x} \partial_x$, nên $|\nabla x| = e^{x} e^{-2x} = e^{-x}$.
:::

::: answer chk:rmet-warped
1. Có. Hàm $\tanh$ lẻ và trơn, với đạo hàm $1$ tại $0$.
2. Không. Với $r > 0$, hàm này là $r + r^2$. Một mở rộng lẻ sẽ phải là $r - r^2$ với $r < 0$, và đạo hàm cấp hai của nó nhảy từ $-2$ lên $2$ tại $0$.
3. Độ dài là $2\pi \sin \frac{\pi}{6} = \pi$.
:::

::: answer chk:rmet-submersions
1. Nâng ngang của $\partial_t$ là $(\frac12, \frac12)$, với bình phương độ dài $\frac12$. Vậy $c = \frac12$.
2. Độ dài là $2\pi$, vì các thớ là các đường tròn lớn của mặt cầu đơn vị.
3. Không. Nâng ngang của $\partial_x$ tại $(x, y)$ là $\partial_x$, với độ dài $\frac1y$, và độ dài này thay đổi dọc theo thớ.
:::

::: answer chk:rmet-quotients
1. Có, hai dàn bằng nhau, vì $(1, 2) = (1, 0) + (0, 2)$.
2. Cơ sở $(1, 1), (1, -1)$ là cơ sở rút gọn, với các số $2, 0, 2$. Đó là một xuyến vuông cạnh $\sqrt2$.
:::

::: answer chk:rmet-hyperbolic
1. Đó là điểm $(\tanh \frac12, 0, \dots, 0)$, với $\tanh \frac12 = 0.4621$.
2. Tâm được biến thành $\kappa(0) = -e + 2e = e$.
3. Độ dài là $\int_1^5 \frac{dy}{y} = \ln 5$.
:::

::: answer chk:rmet-symmetry
1. Có. Dùng một phép quay trên nhân tử thứ nhất và một phép tịnh tiến trên nhân tử thứ hai.
2. Trên một nhóm như vậy, $R_h = L_h$ với mỗi $h$.
3. Ta có $\cosh d = 2$, nên $d = \operatorname{arcosh} 2 = 1.3170$.
:::

::: answer chk:rmet-volume
1. Thể tích là $\frac12 \, \mathrm{vol}(S^3) = \pi^2$.
2. Diện tích là $2\pi \int_0^R \sinh r \, dr = 2\pi(\cosh R - 1)$.
3. Thể tích là $\int_0^1 \int_1^\infty \frac{dy}{y^2} \, dx = 1$.
:::

::: answer chk:rmet-computing
1. Có $16$ bước: $8$ bước của $m = 1$ và $8$ bước $(\pm 1, \pm 2)$, $(\pm 2, \pm 1)$.
2. Một đường đi trong đồ thị là một đường gấp khúc, tức là một đường cong trơn từng khúc từ $p$ đến $q$. Khoảng cách là cận dưới đúng của độ dài của mọi đường cong như vậy.
:::

## Bài tập

::: solution exr:rmet-sphere-matrix
Các đạo hàm của phép tham số hóa theo $\theta$ và $\varphi$ trực giao, với các độ dài $1$ và $\sin\theta$. Vậy $(g_{ij}) = \begin{pmatrix} 1 & 0 \\ 0 & \sin^2\theta \end{pmatrix}$.

Đặt $\rho = \cot\frac{\theta}{2}$. Khi đó $1 + \rho^2 = \sin^{-2}\frac{\theta}{2}$ và $d\rho = -\frac12 \sin^{-2}\frac{\theta}{2} \, d\theta$, nên $d\theta = -\frac{2 \, d\rho}{1 + \rho^2}$. Ngoài ra $\sin\theta = 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = \frac{2\rho}{1 + \rho^2}$. Do đó
$$ g = d\theta^2 + \sin^2\theta \, d\varphi^2 = \frac{4}{(1 + \rho^2)^2} \big( d\rho^2 + \rho^2 d\varphi^2 \big) = \frac{4(du^2 + dv^2)}{(1 + u^2 + v^2)^2} , $$
và ma trận là $\frac{4}{(1 + u^2 + v^2)^2}$ nhân với ma trận đơn vị.
:::

::: solution exr:rmet-three-circles
Đường tròn $r = 1$ trong $dr^2 + f(r)^2 d\theta^2$ có độ dài $2\pi f(1)$. Trong $S^2$ độ dài là $2\pi\sin 1 = 5.2871$, trong $\mathbb{R}^2$ là $2\pi = 6.2832$, và trong $\mathbb{H}^2$ là $2\pi\sinh 1 = 7.3840$.
:::

::: solution exr:rmet-saddle
Các đạo hàm là $(1, 0, y)$ và $(0, 1, x)$. Vậy $g_{11} = 1 + y^2$, $g_{12} = xy$, $g_{22} = 1 + x^2$. Định thức là $(1 + y^2)(1 + x^2) - x^2y^2 = 1 + x^2 + y^2$, và mật độ là $\sqrt{1 + x^2 + y^2}$.
:::

::: solution exr:rmet-double-sine
Hàm $f(r) = \sin 2r$ lẻ, nhưng $f'(0) = 2$. Theo @prop:rmet-rotational, mêtric không trơn tại $r = 0$. Gần $0$, giá trị $f(r)$ gần với $2r$. Vậy mêtric giống mặt nón của @ex:rmet-cone với $a = 2$, có tổng góc $4\pi$. Mặt nón này gồm hai mặt phẳng, được cắt dọc theo một nửa đường thẳng rồi dán chéo với nhau.
:::

::: solution exr:rmet-inversion
Như trong @eq:rmet-inversion, $d\iota_x v = \frac{1}{|x|^2} \big( v - 2\frac{x \cdot v}{|x|^2} x \big)$, và biểu thức trong ngoặc là ảnh của $v$ qua một phép phản xạ. Vậy $|d\iota_x v| = |x|^{-2} |v|$, và đó là điều cần chứng minh. Với $e^{2u} = |x|^{-2}$, tức là $u = -\ln|x|$,
$$ \iota^*(e^{2u}\bar{g}) = |\iota(x)|^{-2} \, \iota^*\bar{g} = |x|^2 |x|^{-4} \bar{g} = |x|^{-2} \bar{g} = e^{2u}\bar{g} . $$
Trong tọa độ cực với $t = \ln r$, mêtric này là $dt^2 + ds^2$, tức là một mặt trụ, và $\iota$ là $t \mapsto -t$.
:::

::: solution exr:rmet-ball-volume
Theo @eq:rmet-hyperbolic-polar và @eq:rmet-warped-volume, thể tích là $4\pi \int_0^r \sinh^2 t \, dt$. Vì $\sinh^2 t = \frac12(\cosh 2t - 1)$, thể tích này là $4\pi \big( \frac14 \sinh 2r - \frac12 r \big) = \pi(\sinh 2r - 2r)$. Theo công thức Taylor, nó là $\frac43\pi r^3 + \frac{4}{15}\pi r^5 + \dots$. Vậy khi $r$ nhỏ, nó lớn hơn một chút so với thể tích $\frac43\pi r^3$ của hình cầu Euclid. Với $r = 2$ nó là $73.167$, còn hình cầu Euclid có thể tích $33.510$.
:::

::: solution exr:rmet-lens-volume
Ánh xạ $S^3 \to L(p, q)$ là một phép đẳng cự địa phương và là một ánh xạ phủ $p$ lá, nên $2\pi^2 = \mathrm{vol}(S^3) = p \, \mathrm{vol}(L(p, q))$. Một phép đẳng cự bảo toàn thể tích (@prop:rmet-density). Vậy các không gian thấu kính đẳng cự với nhau có cùng $p$.
:::

::: solution exr:rmet-product-composition
1. Không gian thẳng đứng tại $(x_1, x_2)$ là tổng của hai không gian thẳng đứng, nên không gian ngang là tổng của hai không gian ngang. Vi phân $d\pi_1 \oplus d\pi_2$ bảo toàn tích trong trên mỗi hạng tử, và các hạng tử trực giao với nhau.
2. Cho $p \in M$. Hạt nhân của $d(\rho \circ \pi)_p$ gồm các $v$ có $d\pi_p v \in \ker d\rho$. Nó chứa $\ker d\pi_p$. Vậy một vectơ $v$ ngang đối với $\rho \circ \pi$ cũng ngang đối với $\pi$. Với $w \in \ker d\rho$ có nâng ngang $\bar{w}$ lên $p$, vectơ $\bar{w}$ nằm trong hạt nhân của $d(\rho \circ \pi)_p$, nên $\langle d\pi_p v, w \rangle = \langle v, \bar{w} \rangle = 0$. Vậy $d\pi_p v$ ngang đối với $\rho$. Do đó $|d\rho \, d\pi_p v| = |d\pi_p v| = |v|$.
:::

::: solution exr:rmet-hopf-volume
Các đạo hàm theo $\chi, \alpha, \beta$ trực giao, với các độ dài $1$, $\cos\chi$, $\sin\chi$. Vậy $g = d\chi^2 + \cos^2\chi \, d\alpha^2 + \sin^2\chi \, d\beta^2$, và
$$ \mathrm{vol}(S^3) = \int_0^{2\pi} \! \int_0^{2\pi} \! \int_0^{\pi/2} \cos\chi \sin\chi \, d\chi \, d\alpha \, d\beta = 4\pi^2 \cdot \tfrac12 = 2\pi^2 . $$
Các thớ là các đường cong mà trên đó $\alpha$ và $\beta$ tăng với cùng tốc độ, nên $T = \partial_\alpha + \partial_\beta$ là vectơ thẳng đứng, và $|T| = 1$. Phần ngang của $\partial_\alpha$ là $\partial_\alpha - \cos^2\chi \, T = \sin^2\chi \, \partial_\alpha - \cos^2\chi \, \partial_\beta$, với bình phương độ dài $\sin^4\chi\cos^2\chi + \cos^4\chi\sin^2\chi = \sin^2\chi\cos^2\chi$. Đó là nâng ngang của $\partial_\delta$, trong đó $\delta = \alpha - \beta$. Vậy mêtric của $\mathbb{C}P^1$ là $d\chi^2 + \frac14 \sin^2 2\chi \, d\delta^2$, và diện tích của nó là $2\pi \int_0^{\pi/2} \frac12 \sin 2\chi \, d\chi = \pi$. Các thớ có độ dài $2\pi$, và $2\pi \cdot \pi = 2\pi^2$.
:::

::: solution exr:rmet-torus-isometries
Theo chứng minh của @prop:rmet-flat-tori, mỗi phép đẳng cự nâng thành $x \mapsto Ax + c$ với $A \in O(2)$ và $A\Lambda = \Lambda$. Theo @eq:rmet-lattice-minima và $|a| < |b|$, các vectơ khác không ngắn nhất của $\Lambda$ là $a$ và $-a$. Vậy $Aa = \pm a$. Sau khi đổi sang $-A$ nếu cần, ta có thể giả sử $Aa = a$. Khi đó $A$ là ánh xạ đồng nhất hoặc phép phản xạ qua đường thẳng của $a$. Phép phản xạ này biến $b$ thành $\frac{2\langle a, b \rangle}{|a|^2} a - b$. Vectơ đó chỉ nằm trong $\Lambda$ khi $\frac{2\langle a, b \rangle}{|a|^2}$ là một số nguyên, nhưng số này nằm thực sự giữa $0$ và $1$. Vậy $A = \pm 1$.

Nếu $\langle a, b \rangle = 0$, phép phản xạ biến $b$ thành $-b$. Nếu $2\langle a, b \rangle = |a|^2$, nó biến $b$ thành $a - b$. Nếu $|a| = |b|$, phép phản xạ đổi chỗ $a$ và $b$ biến $\Lambda$ thành chính nó. Trong các trường hợp này có thêm các phép đẳng cự khác. Nhóm các ma trận $A$ có ít nhất $4$ phần tử. Nó có $8$ phần tử với dàn vuông và $12$ phần tử với dàn lục giác.
:::

::: solution exr:rmet-sl2
Giả sử có một mêtric như vậy. Cho $h = \begin{pmatrix} 2 & 0 \\ 0 & \frac12 \end{pmatrix}$ và $X = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, một vectơ tiếp xúc tại phần tử đơn vị, vì $\det(1 + tX) = 1$. Khi đó $\operatorname{Ad}(h)X = hXh^{-1} = 4X$. Theo @eq:rmet-ad-invariant, $|X| = |4X| = 4|X|$, nên $X = 0$, điều này sai.
:::

::: solution exr:rmet-so3-invariant
Gọi $\bar{g}$ là mêtric tròn và $N$ là cực bắc. Các phép quay quanh trục qua $N$ tác động trên $T_NS^2$ như mọi phép quay của mặt phẳng này. Vậy $g_N(u, u)$ có cùng một giá trị $c$ với mỗi vectơ $u$ có $\bar{g}(u, u) = 1$, và $g_N = c \, \bar{g}_N$. Với $p \in S^2$, có $A \in SO(3)$ với $AN = p$. Ánh xạ này là một phép đẳng cự đối với cả hai mêtric, nên $g_p = c \, \bar{g}_p$.
:::

::: solution exr:rmet-berger
1. Giả sử mêtric có giá trị $B$ tại phần tử đơn vị $e$. Với $h \in SU(2)$, đặt $C_h(x) = hxh^{-1}$ và $B'(X, Y) = B(\operatorname{Ad}(h)X, \operatorname{Ad}(h)Y)$. Vì $C_h \circ L_x = L_{C_h(x)} \circ C_h$, ánh xạ $C_h$ là một phép đẳng cự từ mêtric bất biến trái của $B'$ đến mêtric bất biến trái của $B$. Thật vậy, điều này đúng tại $e$, và các phép tịnh tiến trái mang nó đến mỗi điểm. Còn phải chọn $h$. Trên $T_eSU(2)$, cơ sở $X_1, X_2, X_3$ trực chuẩn đối với $\frac12 \operatorname{Re} \operatorname{tr}(X^*Y)$. Theo định lý phổ, có một cơ sở thứ hai $w_1, w_2, w_3$ trực chuẩn đối với tích này và trực giao đối với $B$. Sau khi đổi dấu $w_3$ nếu cần, ánh xạ $X_i \mapsto w_i$ là một phép quay. Theo @thm:lgp-su2-so3, mỗi phép quay là $\operatorname{Ad}(h)$ với một $h$ nào đó. Với $h$ này, $B'(X_i, X_j) = B(w_i, w_j) = 0$ khi $i \ne j$.
2. Gọi $k$ là ma trận đường chéo với các phần tử $\lambda, \bar{\lambda}$, $|\lambda| = 1$. Khi đó $\operatorname{Ad}(k)X_1 = X_1$, và $\operatorname{Ad}(k)$ quay mặt phẳng của $X_2$ và $X_3$. Vậy nó bảo toàn $B$, và $R_k$ là một phép đẳng cự, như trong chứng minh của @eq:rmet-ad-invariant. Theo @eq:lgp-su2, $Ak$ có cột thứ nhất $(\lambda\alpha, \lambda\beta)$, nên các thớ của $H$ là các tập $\{ Ak \}$. Không gian thẳng đứng tại $A$ sinh bởi $d(L_A)X_1$, và không gian ngang sinh bởi $d(L_A)X_2$, $d(L_A)X_3$. Cả hai không gian đều không phụ thuộc vào $\epsilon$, và mêtric trên không gian ngang cũng vậy. Với $\epsilon = 1$, mêtric là mêtric của $S^3$, và $\frac12 H$ là một phép ngập Riemann. Vậy nó là một phép ngập Riemann với mỗi $\epsilon$. Thớ $t \mapsto A \exp(tX_1)$, $0 \le t \le 2\pi$, có độ dài $2\pi\epsilon$.
:::

::: solution exr:rmet-cpn-isotropic
Cho $U \in U(n + 1)$. Đây là một phép đẳng cự của $S^{2n+1}$ và biến đường tròn của $z$ thành đường tròn của $Uz$. Vậy nó cảm sinh một song ánh $[z] \mapsto [Uz]$, và song ánh này trơn theo @cor:sie-characteristic, ánh xạ nghịch đảo của nó cũng vậy. Phép đẳng cự này của mặt cầu biến các không gian thẳng đứng thành các không gian thẳng đứng. Do đó nó biến các không gian ngang thành các không gian ngang, và bảo toàn độ dài trên đó. Vậy song ánh trên là một phép đẳng cự của $\mathbb{C}P^n$.

Cho $u$ là một vectơ tiếp xúc đơn vị tại $[z]$ và $u'$ là một vectơ tiếp xúc đơn vị tại $[z']$, với các nâng ngang $v$ lên $z$ và $v'$ lên $z'$. Khi đó $z, v$ trực chuẩn đối với tích trong phức, và $z', v'$ cũng vậy. Mở rộng cả hai thành các cơ sở trực chuẩn của $\mathbb{C}^{n+1}$. Ma trận $U$ biến cơ sở thứ nhất thành cơ sở thứ hai là ma trận unita, và $Uz = z'$, $Uv = v'$. Vậy phép đẳng cự này biến $u$ thành $u'$.
:::

::: solution exr:rmet-isothermal
Đặt $\omega = E \, dx + (F + iW) \, dy$. Vì $F^2 + W^2 = EG$, ta có $\omega\bar{\omega} = E^2 dx^2 + 2EF \, dx \, dy + EG \, dy^2 = E g$. Ta tìm một hàm $w$ sao cho $dw$ là một bội của $\omega$.

Các chuỗi lũy thừa của $E$, $F$ và $W$ hội tụ với $x, y$ phức gần $0$. Gọi $x = X(y, c)$ là nghiệm của $\frac{dx}{dy} = -\frac{F + iW}{E}$ với $X(0, c) = c$. Nghiệm này giải tích theo $(y, c)$, và $\frac{\partial X}{\partial c} = 1$ tại $y = 0$. Theo định lý hàm ẩn, ta có thể giải $x = X(y, c)$ để được $c = w(x, y)$, một hàm giải tích gần $0$ với $w(x, 0) = x$. Hàm này không đổi trên mỗi nghiệm, nên $-w_x \frac{F + iW}{E} + w_y = 0$. Do đó
$$ dw = w_x \, dx + w_y \, dy = \frac{w_x}{E} \, \omega . $$
Bây giờ cho $x, y$ thực và viết $w = u + iv$. Khi đó $du^2 + dv^2 = dw \, d\bar{w} = \frac{|w_x|^2}{E^2} \, \omega\bar{\omega} = \frac{|w_x|^2}{E} \, g$. Vì $w_x(0, 0) = 1$, thừa số này dương gần $0$. Vậy $du^2 + dv^2$ xác định dương, $du$ và $dv$ độc lập, và $(u, v)$ là các tọa độ gần $0$. Trong các tọa độ này, $g = \lambda(du^2 + dv^2)$ với $\lambda = \frac{E}{|w_x|^2}$.
:::

::: solution exr:rmet-revolution
1. Các đạo hàm của $F$ theo $r$ và $\theta$ trực giao, với các bình phương độ dài $f'^2 + z'^2$ và $f^2$. Vậy $F$ cảm sinh $g$ khi và chỉ khi $f'^2 + z'^2 = 1$.
2. Nếu $z' > 0$, thì $f'^2 = 1 - z'^2 < 1$. Ngược lại, giả sử $|f'| < 1$ trên $(0, L)$. Khi đó $z' = \sqrt{1 - f'^2}$ trơn và dương, và $F$ đơn ánh vì $z$ tăng. Ta phải xét các tâm. Gần $r = 0$, đạo hàm $f'$ chẵn với $f'(0) = 1$, nên $1 - f'(r)^2 = r^2\chi(r)$ với một hàm trơn chẵn $\chi$ (@lem:rmet-even). Vì $K = -\frac{f''}{f}$, độ cong tại tâm là $-f'''(0)$, và $\chi(0) = -f'''(0) = K > 0$. Vậy $z' = r\sqrt{\chi(r)}$ mở rộng được thành một hàm trơn lẻ, và $z$ mở rộng được thành một hàm trơn chẵn của $r$. Hàm $\rho = f(r)$ lẻ với $f'(0) = 1$, nên hàm ngược của nó trơn và lẻ gần $0$, và $z$ là một hàm trơn chẵn $\zeta(\rho)$. Theo @lem:rmet-even, gần tâm, mặt này là đồ thị $z = \zeta(\sqrt{x^2 + y^2})$ của một hàm trơn. Với tâm kia, lập luận cũng như vậy.
3. Ta có $K \, dV_g = -\frac{f''}{f} f \, dr \, d\theta$, nên tích phân là $-2\pi(f'(s) - f'(0)) = 2\pi(1 - f'(s))$. Theo phần 1, nếu có một $F$ thì tích phân này nằm giữa $0$ và $4\pi$ với mỗi $s$. Lấy $f(r) = \sin r \, (1 + \sin^2 r)$ trên $(0, \pi)$. Hàm này lẻ, $f'(0) = 1$, và $f(\pi - r) = f(r)$, nên $g$ khép lại thành một mêtric trơn trên $S^2$. Nhưng $f(r) = r + \frac56 r^3 + \dots$, nên $f'(r) > 1$ với $r > 0$ nhỏ, và không có $F$ nào. Ở đây $K = -5$ tại các tâm.
:::

::: solution exr:rmet-grid-error
Các kết quả là $1.763802$, $1.763767$ và $1.763746$, với các sai số $0.001055$, $0.001019$ và $0.000999$. Với $m = 10$ và $200$ bước, kết quả là $1.762891$ và sai số là $0.000144$, nhỏ hơn $6.93$ lần.

Độ lớn của hệ số này có một lý do. Xét một khe góc $a$ giữa hai bước kề nhau. Một hướng nằm trong khe này làm độ dài tăng thêm nhiều nhất khoảng $a^2/8$. Hệ số góc của đường trắc địa đi qua mọi giá trị từ $1$ đến $-1$, nên phần của cung có hướng nằm trong khe này có độ dài cỡ $a$. Vậy khe này góp vào sai số một hạng tử cỡ $a^3$. Các khe rộng nhất nằm cạnh các hệ số góc $0$ và $\pm 1$. Độ rộng của chúng khoảng $1/m$ cạnh hệ số góc $0$ và khoảng $1/(2m)$ cạnh các hệ số góc $\pm 1$. Vậy sai số có cỡ $1/m^3$, và ta chờ đợi một hệ số gần $8$ khi đi từ $m = 5$ đến $m = 10$. Bước lưới cũng gây thêm một sai số, và công thức trung điểm che đi một phần của nó. Với trọng số chính xác, hệ số ở $200$ bước chỉ là $2.6$.
:::

::: solution exr:rmet-lean-speed
Theo quy tắc thương, các đạo hàm là $\frac{2(1 - t^2)}{(1 + t^2)^2}$ và $\frac{-4t}{(1 + t^2)^2}$. Tổng các bình phương là $\frac{4(1 - t^2)^2 + 16t^2}{(1 + t^2)^4} = \frac{4(1 + t^2)^2}{(1 + t^2)^4}$, tức là bình phương của $\frac{2}{1 + t^2}$.

Trong Lean, hai phần đầu phát biểu các đạo hàm, và phần thứ ba là tổng các bình phương.

```lean
example (t : ℝ) :
    HasDerivAt (fun s : ℝ => 2 * s / (1 + s ^ 2))
      (2 * (1 - t ^ 2) / (1 + t ^ 2) ^ 2) t ∧
    HasDerivAt (fun s : ℝ => (1 - s ^ 2) / (1 + s ^ 2))
      (-4 * t / (1 + t ^ 2) ^ 2) t ∧
    (2 * (1 - t ^ 2) / (1 + t ^ 2) ^ 2) ^ 2
      + (-4 * t / (1 + t ^ 2) ^ 2) ^ 2 = (2 / (1 + t ^ 2)) ^ 2 := by
  have h : 1 + t ^ 2 ≠ 0 := by positivity
  have hsq : HasDerivAt (fun s : ℝ => s ^ 2) (2 * t) t := by
    simpa using hasDerivAt_pow 2 t
  have hlin : HasDerivAt (fun s : ℝ => 2 * s) 2 t := by
    simpa using (hasDerivAt_id t).const_mul 2
  have hd := hsq.const_add 1
  refine ⟨?_, ?_, ?_⟩
  · refine (hlin.div hd h).congr_deriv ?_
    ring
  · refine ((hsq.const_sub 1).div hd h).congr_deriv ?_
    ring
  · field_simp
    ring
```
:::
