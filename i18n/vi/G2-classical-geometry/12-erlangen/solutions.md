---
title: Lời giải
source: content/G2-classical-geometry/12-erlangen/solutions.md
source_hash: "b65b378c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:erl-program
1. Không: phép đồng dạng $u \mapsto 2u$ nhân đôi mỗi độ dài. Có: các ánh xạ afin giữ nguyên tỉ số trên một đường thẳng (@prop:afg-ratio-kept), nên chúng biến trung điểm của $AB$ thành trung điểm của ảnh.
2. Trong hình học afin thì có: ánh xạ $(x, y) \mapsto (a x, b y)$ biến đường tròn đơn vị thành một elip có các bán trục $a$ và $b$, và một phép tịnh tiến cùng một phép quay đặt nó vào vị trí. Trong hình học Euclid thì không, trừ khi elip là một đường tròn có cùng bán kính, vì một phép đẳng cự biến một đường tròn thành một đường tròn có cùng bán kính.
3. Tổng các góc, ở đây là $3\pi/2$. Các phép đẳng cự của $S^2$ giữ nguyên góc (@thm:sph-isometries), nên chúng giữ nguyên tổng các góc.
:::

::: answer chk:erl-hierarchy
1. Không. Ánh xạ $[x : y : z] \mapsto [x : y : x + z]$ là $(u, v) \mapsto (u, v) / (u + 1)$ trên bản đồ gần $0$. Nó biến $0$, $(1, 0)$ và $(2, 0)$ thành $0$, $(\tfrac12, 0)$ và $(\tfrac23, 0)$. Điểm $(1, 0)$ là trung điểm của cặp thứ nhất, nhưng $(\tfrac12, 0)$ không phải là trung điểm của các ảnh.
2. $\mathrm{AGL}_2(\mathbb{R})$. Các ánh xạ afin giữ nguyên các đường thẳng song song, nhưng một ánh xạ xạ ảnh có thể dời đường thẳng $z = 0$, và khi đó hai đường thẳng song song đi đến hai đường thẳng cắt nhau trong bản đồ.
3. Các ánh xạ afin không giữ nguyên các đường phân giác, nên tính chất này không phải là tính chất afin. Các phép đồng dạng giữ nguyên nó, nhưng các quỹ đạo của chúng trên các tam giác là các lớp tam giác có các góc cho trước, và tam giác đều chỉ lấp đầy một quỹ đạo.
:::

::: answer chk:erl-homogeneous
1. Các ánh xạ $u \mapsto Q(u - p) + p$ với $Q$ thuộc $\mathrm{O}(2)$ và $p = (1, 2)$. Với phép tịnh tiến $g(u) = u + p$, đây là $g\,\mathrm{O}(2)\,g^{-1}$.
2. Có, theo @cor:ipl-triangles. Không, vì các phép đẳng cự giữ nguyên khoảng cách.
3. Chứng minh viết $C = [a + b]$ với các vectơ $a$ và $b$ của $A$ và $B$. Một điểm $[\lambda a + \mu b]$ bằng $A$ khi $\mu = 0$ và bằng $B$ khi $\lambda = 0$, nên chỉ có thể làm cả hai hệ số bằng $1$ khi $C$ khác $A$ và khác $B$.
:::

::: answer chk:erl-cayley-klein
1. Dây cung là trục thứ nhất, với $a = -1$ và $b = 1$. Tỉ số kép là $(1)(0.4) / ((1)(1.6)) = \tfrac14$, nên $d_K = \tfrac12 \log 4 = \log 2 \approx 0.693$, bằng $\operatorname{artanh} 0.6$.
2. Có. Nó đến từ $\operatorname{diag}(-1, -1, 1) = R_\pi$, vì $[-x_1 : -x_2 : x_3]$ có điểm bản đồ $-u$.
3. Các vectơ đơn vị $(1, 0, 0)$ và $(1, 1, 0) / \sqrt{2}$ có tích vô hướng $1/\sqrt{2}$, nên $\theta = \pi/4$. Tỉ số kép là $e^{\mp i\pi/2} = \mp i$.
:::

::: answer chk:erl-three-reflections
1. $|v|^2 = 2$, nên $r_v = I - v v^{\mathsf T}$, với các hàng $(0, -1, 0)$, $(-1, 0, 0)$ và $(0, 0, 1)$. Nó đổi chỗ hai tọa độ đầu.
2. Không. $\langle v, v \rangle = 1 - 1 = 0$, nên $v$ đẳng hướng và công thức chia cho $0$.
3. Trong $\mathrm{E}^2$ đường thẳng là $u_1 - \tfrac12 = 0$. Trong $\mathbf{H}^2$ mặt phẳng $m_1 \cdot x = 0$ là $\sinh 1 \, x_1 = (\cosh 1 - 1) x_3$, cắt bản đồ theo $u_1 = (\cosh 1 - 1) / \sinh 1 = \tanh \tfrac12$.
:::

::: answer chk:erl-beyond
1. Năm, theo lập luận về tính tốt nhất của cận. Ánh xạ đồng nhất không cần phép phản xạ nào: nó là tích rỗng.
2. $B(v, v) = 1$, nên $r_v(x) = x - 2 x_1 (1, 0) = (-x_1, x_2)$. Khi đó $B(r_v x, r_v y) = (-x_1)(-y_1) - x_2 y_2 = B(x, y)$.
3. $S^3$, $\mathrm{E}^3$ và $\mathbf{H}^3$.
:::

::: answer chk:erl-compute
1. Ma trận có các hàng $(1, 0, 0)$, $(0, 1, 2)$ và $(0, 0, 1)$, nên $w = (0, 2, 1)$ và $m_1 = (0, 2, -2)$, đường thẳng $u_2 = 1$. Khi đó $r_{m_1} A$ là phép phản xạ $u \mapsto (u_1, -u_2)$, và bước 4 thêm $(0, 1, 0)$, đường thẳng $u_2 = 0$. Hai phép phản xạ, qua hai đường thẳng song song cách nhau $1$.
2. Bước đầu tiên đưa $f(e_n)$ trở về $e_n$. Nếu $e_n$ có kiểu thời gian, @thm:hyb-reverse-cauchy-schwarz làm cho $f(e_n) - e_n$ không đẳng hướng, và sau đó dạng trên $e_n^{\perp}$ là xác định. Nếu một $e_n$ kiểu không gian đứng trước trong một không gian không xác định, $f(e_n) - e_n$ có thể là một vectơ đẳng hướng khác không, vectơ này không có phép phản xạ.
3. Ở đây $d = (\tfrac12, 0)$, nên $\tfrac14 s^2 - 1 = 0$ và $a = -2$, $b = 2$. Tỉ số kép là $(0 + 2)(1 - 2) / ((0 - 2)(1 + 2)) = \tfrac13$, và khoảng cách là $\tfrac12 \log 3$.
:::

## Bài tập

::: solution exr:erl-stabilizer-euclidean
Ánh xạ $u \mapsto Q u + t$ giữ cố định $p$ khi $t = p - Q p$, nên nhóm con ổn định là tập các ánh xạ $u \mapsto Q(u - p) + p$ với $Q$ thuộc $\mathrm{O}(2)$. Một phép đẳng cự biến tập $\{(1, 0), (-1, 0)\}$ thành chính nó thì biến trung điểm $0$ của hai điểm thành trung điểm của các ảnh, cũng là $0$. Vậy $t = 0$, và $Q e_1 = \pm e_1$. Khi đó $Q e_2 = \pm e_2$, và có bốn ánh xạ: $I$, $-I$, $\operatorname{diag}(1, -1)$ và $\operatorname{diag}(-1, 1)$.
:::

::: solution exr:erl-affine-triangles
Ánh xạ là $u \mapsto M u + t$ với $t = (1, 1)$ và các cột $(2, 1)$ và $(1, 3)$ của $M$. Góc vuông tại $(0, 0)$ giữa $(1, 0)$ và $(0, 1)$ đi đến góc tại $(1, 1)$ giữa $(2, 1)$ và $(1, 3)$. Tích vô hướng của chúng là $5$, nên côsin là $5 / (\sqrt 5 \sqrt{10}) = 1/\sqrt 2$, và góc là $\pi/4$.
:::

::: solution exr:erl-klein-half
Với $P = 0$ và $Q = (\tfrac12, 0)$, tỉ số kép là $(1)(\tfrac12) / ((1)(\tfrac32)) = \tfrac13$, và $d_K = \tfrac12 \log 3 \approx 0.549$. Với $(-\tfrac12, 0)$ và $(\tfrac12, 0)$ nó là $(\tfrac12)(\tfrac12) / ((\tfrac32)(\tfrac32)) = \tfrac19$, và $d_K = \log 3 \approx 1.099$. Giá trị thứ hai gấp đôi giá trị thứ nhất: điểm $0$ nằm giữa hai điểm, cách mỗi điểm một khoảng $\tfrac12 \log 3$, và khoảng cách cộng được dọc theo một đường thẳng.
:::

::: solution exr:erl-klein-to-poincare
Đặt $s = \sqrt{1 - |u|^2}$. Khi đó $\kappa^{-1}(u) = (u_1, u_2, 1) / s$, và
$$\sigma(\kappa^{-1}(u)) = \frac{u / s}{1 + 1/s} = \frac{u}{s + 1}.$$
Với $u = (\tfrac12, 0)$, $s = \sqrt{3}/2$, và ảnh là $(1 / (2 + \sqrt 3), 0) = (2 - \sqrt 3, 0) \approx (0.268, 0)$. Vì $s + 1 > 1$ với $|u| < 1$, ảnh của $u \ne 0$ nằm trên cùng tia, gần $0$ hơn, và $0$ đi đến $0$. Khi $|u| \to 1$, $s \to 0$ và ảnh dần tới $u$, nên hai đĩa có cùng các đầu mút.
:::

::: solution exr:erl-elliptic-distance
Các vectơ đơn vị $(1, 0, 1) / \sqrt 2$ và $(0, 1, 1) / \sqrt 2$ có tích vô hướng $\tfrac12$, nên $\theta = \pi/3$. Các điểm của đường thẳng là $[x + \mu y] = [1 : \mu : 1 + \mu]$ với $x = (1, 0, 1)$ và $y = (0, 1, 1)$, và $[y]$ với $\mu = \infty$. Một điểm như vậy nằm trên cônic khi $1 + \mu^2 + (1 + \mu)^2 = 2(\mu^2 + \mu + 1) = 0$, tức là $\mu = \omega = e^{2\pi i/3}$ hoặc $\mu = \bar\omega$. Vậy $A = [1 : \omega : 1 + \omega]$ và $B = [1 : \bar\omega : 1 + \bar\omega]$. Với $p = 0$ và $q = \infty$ các thừa số chứa $q$ bị loại đi, và $(A, B; P, Q) = (0 - \omega) / (0 - \bar\omega) = \omega^2 = e^{-2\pi i/3}$. Một nửa độ lớn của argument của nó là $\pi/3 = \theta$.
:::

::: solution exr:erl-affine-from-euclidean
Các ánh xạ afin giữ nguyên đường thẳng, tính song song và trung điểm, và chúng nhân mọi diện tích với cùng một thừa số $|\det M|$, nên tỉ số diện tích là các bất biến afin. Một hình bình hành $ABCD$ có $C = B + D - A$, và một ánh xạ afin giữ nguyên hệ thức này. Theo @thm:afg-maps-basis, một ánh xạ afin biến $A$, $B$, $D$ thành $(0, 0)$, $(1, 0)$, $(0, 1)$, và do đó biến hình bình hành thành hình vuông đơn vị. Hai đường chéo của nó cắt nhau tại $(\tfrac12, \tfrac12)$, trung điểm của mỗi đường, nên theo @prop:erl-transfer điều này đúng với mọi hình bình hành. Với sự kiện thứ hai, lấy tam giác $(0, 0)$, $(1, 0)$, $(0, 1)$ có diện tích $\tfrac12$. Các trung điểm $(\tfrac12, 0)$, $(\tfrac12, \tfrac12)$ và $(0, \tfrac12)$ tạo thành một tam giác có diện tích $\tfrac18$, và tỉ số là $\tfrac14$.
:::

::: solution exr:erl-sphere-quotient
Cho $w$ thuộc $S^2$. Chọn một vectơ đơn vị $u$ trực giao với $w$, và đặt $v = w \times u$. Ma trận có các cột $u$, $v$, $w$ là ma trận trực giao có định thức $1$, và nó biến $e_3$ thành $w$. Một ma trận của $\mathrm{SO}(3)$ giữ cố định $e_3$ có dạng $\operatorname{diag}(Q, 1)$ như trong @ex:erl-three-quotients, và $\det Q = 1$, nên $Q = R_\theta$. Theo @thm:erl-homogeneous, $S^2 = \mathrm{SO}(3) / \mathrm{SO}(2)$. Phép quay $g$ quanh $e_2$ một góc $\pi/2$, với các hàng $(0, 0, 1)$, $(0, 1, 0)$ và $(-1, 0, 0)$, biến $e_3$ thành $e_1$. Khi đó $g \operatorname{diag}(R_\theta, 1) g^{-1}$ giữ cố định $e_1$, và nó có các hàng $(1, 0, 0)$, $(0, \cos \theta, -\sin \theta)$ và $(0, \sin \theta, \cos \theta)$: các phép quay quanh trục thứ nhất.
:::

::: solution exr:erl-form-reflection-example
Dạng có $G = \operatorname{diag}(1, -1)$, nên $w = G v = (2, -1)$ và $q = 3$. Khi đó $r_v = I - \tfrac23 v w^{\mathsf T}$ có các hàng $(-\tfrac53, \tfrac43)$ và $(-\tfrac43, \tfrac53)$. Nó biến $(1, 2)$ thành $(-\tfrac53 + \tfrac83, -\tfrac43 + \tfrac{10}{3}) = (1, 2)$, và $v$ thành $(-2, -1)$. Nó giữ nguyên hypebol, vì nó giữ nguyên $B$, nhưng nó biến $(1, 0)$ thành $(-\tfrac53, -\tfrac43)$, một điểm của nhánh kia. Vậy $r_v$ đổi chỗ hai nhánh.
:::

::: solution exr:erl-compute-decompose
Phép đối xứng trượt có ma trận với các hàng $(1, 0, 2)$, $(0, -1, 0)$, $(0, 0, 1)$. Decompose cho $m_1 = (2, 0, -2)$, đường thẳng $u_1 = 1$, là đường trung trực của $0$ và $(2, 0)$. Khi đó $r_{m_1} A$ là $u \mapsto -u$, phép quay một góc $\pi$, và bước 5 thêm $(-1, 0, 0)$ và $(0, 1, 0)$, các đường thẳng $u_1 = 0$ và $u_2 = 0$. Một phép đối xứng trượt không có điểm cố định và đảo hướng, nên nó cần ba phép phản xạ. Với $B_1 R_{\pi/2}$, $w = (\sinh 1, 0, \cosh 1)$ và $m_1 = (1.1752, 0, -0.5431)$, dây cung $u_1 = \tanh \tfrac12$. Khi đó $r_{m_1} B_1$ là phép phản xạ qua đường thẳng $x_1 = 0$, nên $r_{m_1} A$ có khối với các hàng $(0, 1)$ và $(1, 0)$, phép phản xạ qua đường thẳng tạo góc $\pi/4$. Bước 4 thêm $(-0.7071, 0.7071, 0)$. Hai phép phản xạ: $A$ là một phép quay quanh một điểm, với vết $\cosh 1 < 3$. Trong cả hai trường hợp, tích các phép phản xạ khớp với $A$ tới $10^{-15}$.
:::

::: solution exr:erl-three-reflections-axis
Đặt $\delta = \det A = \pm 1$. Vì $A A^{\mathsf T} = I$ và $\delta^2 = 1$,
$$A - \delta I = A (I - \delta A^{\mathsf T}) = -\delta A (A^{\mathsf T} - \delta I).$$
Lấy định thức: $\det(A - \delta I) = (-\delta)^3 \delta \det(A - \delta I) = -\det(A - \delta I)$, nên nó bằng $0$. Cho $u$ là một vectơ đơn vị với $A u = \delta u$. Nếu $\delta = 1$, $A$ giữ cố định $u$ và giữ mặt phẳng $u^{\perp}$, trên đó nó là một phép quay. Một phép quay của một mặt phẳng là tích của hai phép phản xạ qua các đường thẳng của mặt phẳng đó, và các phép phản xạ $r_x$ với $x$ thuộc $u^{\perp}$ giữ cố định $u$, nên $A$ là tích của hai phép phản xạ. Nếu $\delta = -1$, thì $r_u A$ giữ cố định $u$ và có định thức $1$, nên nó là tích của hai phép phản xạ, và $A$ là tích của ba phép phản xạ.
:::

::: solution exr:erl-cd-sharp
Phép quay $R_\theta$ của $\mathbb{R}^2$ chỉ giữ cố định $0$ khi $\theta$ không phải là bội của $2\pi$, nên $\operatorname{diag}(R_\theta, R_\varphi)$ chỉ giữ cố định $0$. Một tích của $k$ phép phản xạ giữ cố định giao của $k$ siêu phẳng, có chiều ít nhất $4 - k$. Vậy $k \ge 4$. Ngược lại, $R_\theta = S_{\theta/2} S_0$ trong mặt phẳng thứ nhất và $R_\varphi = S_{\varphi/2} S_0$ trong mặt phẳng thứ hai, và bốn phép phản xạ của $\mathbb{R}^4$ qua các vectơ $(-\sin \tfrac{\theta}{2}, \cos \tfrac{\theta}{2}, 0, 0)$, $(0, 1, 0, 0)$, $(0, 0, -\sin \tfrac{\varphi}{2}, \cos \tfrac{\varphi}{2})$ và $(0, 0, 0, 1)$ cho phép quay đó.
:::

::: solution exr:erl-klein-perpendicular
Lấy các pháp vectơ đơn vị $m$ và $n$. Vì hai đường thẳng cắt nhau, $|\langle m, n \rangle| < 1$, và theo @prop:hyb-two-reflections góc $\theta$ có $\cos \theta = |\langle m, n \rangle|$. Vậy góc là vuông khi và chỉ khi $\langle m, n \rangle = 0$. Đường thẳng của $\mathbb{RP}^2$ chứa $\kappa(L_n)$ là tập các $[x]$ với $\langle x, n \rangle = 0$ (chứng minh của @thm:erl-klein-isometric), nên nó đi qua $[m]$ khi và chỉ khi $\langle m, n \rangle = 0$. Cônic $C$ có ma trận $J$, và đường đối cực của $[m]$ là tập các $[x]$ với $m^{\mathsf T} J x = \langle x, m \rangle = 0$, tức là đường thẳng của $\kappa(L_m)$. Vậy $[m]$ là cực của nó. Dây cung $u_1 = \tfrac12$ là đường thẳng $x_1 - \tfrac12 x_3 = 0$, nên $m = (1, 0, \tfrac12)$, và cực là điểm bản đồ $(2, 0)$. Tiếp tuyến $\tfrac12 u_1 + \tfrac{\sqrt 3}{2} u_2 = 1$ tại đầu mút $(\tfrac12, \tfrac{\sqrt 3}{2})$ đi qua $(2, 0)$, và do tính đối xứng tiếp tuyến kia cũng vậy.
:::

::: solution exr:erl-degenerate
Một vectơ $v$ không đẳng hướng khi $v' = (v_1, v_2) \ne 0$. Vì $B(e_3, v) = 0$, $r_v(e_3) = e_3$. Với $x = (x', x_3)$,
$$r_v(x) = x - \frac{2\, x' \cdot v'}{|v'|^2} v,$$
có hai tọa độ đầu là $H x'$, với $H$ là phép phản xạ của $\mathbb{R}^2$ qua $v'$, và tọa độ cuối là $x_3 + c \cdot x'$ với $c = -2 v_3 v' / |v'|^2$. Vậy mỗi tích các phép phản xạ giữ cố định $e_3$. Ánh xạ $(x', x_3) \mapsto (x', 2 x_3)$ giữ nguyên $B$ và biến $e_3$ thành $2 e_3$, nên nó không phải là tích của các phép phản xạ.
:::

::: solution exr:erl-principal-group
Một chuyển động theo sau bởi một phép vị tự $u \mapsto k u$ là một phép đồng dạng, và mỗi phép đồng dạng có dạng này (@prop:ipl-similarity-form). Các phép phản xạ thuộc $\mathrm{E}(2)$, nên nhóm sinh bởi ba loại ánh xạ là $\mathrm{Sim}(2)$. Một phép đồng dạng $u \mapsto k Q u + b$ giữ cố định $0$ khi và chỉ khi $b = 0$. Các phép đồng dạng giữ nguyên góc, nên "tam giác có một góc vuông" là tính chất hình học. Ánh xạ $u \mapsto 2u$ nhân đôi độ dài của $AB$, nên "độ dài bằng $1$" không phải là tính chất hình học.
:::

::: solution exr:erl-laguerre
Trên đường thẳng $z = 0$ dùng tọa độ $t$ của điểm $[1 : t : 0]$. Khi đó $I$, $\bar I$, $L_\alpha$, $L_\beta$ có $t = i$, $-i$, $\tan \alpha$, $\tan \beta$ (nếu $\cos \alpha = 0$, trước hết quay cả hai đường thẳng, điều này không thay đổi gì). Vì $\tan \alpha - i = -i e^{i\alpha} / \cos \alpha$ và $\tan \alpha + i = i e^{-i\alpha} / \cos \alpha$, @lem:pmap-cross-ratio-coordinates cho
$$(I, \bar I; L_\alpha, L_\beta) = \frac{(\tan \alpha - i)(\tan \beta + i)}{(\tan \alpha + i)(\tan \beta - i)} = \frac{(-i e^{i\alpha})(i e^{-i\beta})}{(i e^{-i\alpha})(-i e^{i\beta})} = e^{2i(\alpha - \beta)}.$$
Vậy $\beta - \alpha = \pm \tfrac{1}{2i} \log (I, \bar I; L_\alpha, L_\beta)$ sai khác bội của $\pi$. Các phép đồng dạng biến cặp $\{I, \bar I\}$ thành chính nó, và đó là lý do chúng giữ nguyên góc.
:::

::: solution exr:erl-transfer-conic
Một điểm $[x : y : z]$ của cônic với $x \ne 0$ bằng $[1 : t : t^2]$ với $t = y / x$. Nếu $x = 0$, thì $y = 0$ và điểm đó là $[0 : 0 : 1]$. Vậy $\nu$ là toàn ánh, và nó là đơn ánh vì $t$ được đọc ra từ điểm. Với $t \ne -d/c$,
$$\nu(g(t)) = [(c t + d)^2 : (a t + b)(c t + d) : (a t + b)^2].$$
Khai triển: ma trận $M$ với các hàng $(d^2, 2cd, c^2)$, $(bd, ad + bc, ac)$ và $(b^2, 2ab, a^2)$ cho $\nu(g(t)) = [M (1, t, t^2)^{\mathsf T}]$, và công thức cũng đúng tại $t = -d/c$ và $t = \infty$. Định thức của nó là $(ad - bc)^3 \ne 0$. Vậy $f_M$ biến cônic thành chính nó và tác động lên nó như $g$ tác động lên $\mathbb{RP}^1$, và $\nu$ chuyển tỉ số kép trên $\mathbb{RP}^1$ thành một bất biến của bốn điểm của cônic.
:::

::: solution exr:erl-product-geometry
$\mathrm{O}(3)$ tác động bắc cầu lên $S^2$, và các phép tịnh tiến tác động bắc cầu lên $\mathbb{R}$, nên $G$ tác động bắc cầu lên $X$. Cặp $(A, h)$ giữ cố định $(e_3, 0)$ khi và chỉ khi $A e_3 = e_3$ và $h(0) = 0$. Vậy $H = \mathrm{O}(2) \times \{s \mapsto \pm s\}$, và $X = G / H$ theo @thm:erl-homogeneous. Tại $(e_3, 0)$ một phần tử $(\operatorname{diag}(Q, 1), \pm 1)$ của $H$ tác động lên một hướng $(\xi, \tau)$, với $\xi$ tiếp xúc với $S^2$ và $\tau$ dọc theo $\mathbb{R}$, thành $(Q \xi, \pm \tau)$. Vậy $(0, \tau)$ đi đến $(0, \pm \tau)$, lại là một hướng dọc theo $\mathbb{R}$. Trong $S^3$, $\mathrm{E}^3$ và $\mathbf{H}^3$ nhóm con ổn định tác động bắc cầu lên các hướng tại một điểm, còn trong $S^2 \times \mathbb{R}$ thì không.
:::
