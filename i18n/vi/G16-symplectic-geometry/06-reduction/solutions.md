---
title: "Lời giải"
source: content/G16-symplectic-geometry/06-reduction/solutions.md
source_hash: "3ed971b5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:redu-opening
1. Tích $dQ \wedge dP$ cho $\frac{m_1}{m_{\mathrm{tot}}}$, và $dr \wedge dp$ cho $-\frac{m_1}{m_{\mathrm{tot}}}$. Tổng là $0$.
2. Nhóm $\mathbb{R}^3$ có số chiều $3$, nên kết quả là $18 - 6 = 12$.
3. Mức có các tọa độ $(p_1, q_2, p_2)$, và dạng hạn chế là $dq_2 \wedge dp_2$. Dòng chỉ thay đổi $p_1$. Vậy thương là mặt phẳng của các $(q_2, p_2)$ với $dq_2 \wedge dp_2$.
:::

::: answer chk:redu-quotient
1. Trường của tác động là $\partial_x$. Các dạng $dy$ và $f(y)\,dy$ bất biến và bằng không trên $\partial_x$, nên chúng là cơ sở. Dạng $dx$ có giá trị $1$ trên $\partial_x$, nên nó không phải là cơ sở.
2. Không. Điểm $0$ không di chuyển. Một lát $S$ sẽ cho một vi phôi từ $S^1 \times S$ đến một tập mở với $(t, 0) \mapsto 0$ với mọi $t$, và ánh xạ này không phải là đơn ánh.
3. Trong bước 1 nó được dùng hai lần. Nó cho thấy $\xi \mapsto \xi_P(x)$ là đơn ánh, và nó cho $h = e$ trong giới hạn.
:::

::: answer chk:redu-coisotropic
1. Không. Tập $C$ là mặt phẳng của các $(q_2, p_2)$, và dạng hạn chế $dq_2 \wedge dp_2$ có hạt nhân $0$. Phần bù symplectic của $TC$ là mặt phẳng của các $(q_1, p_1)$, và mặt phẳng này không nằm trong $TC$.
2. Hạt nhân được sinh bởi $\partial_{q_n}$. Vậy $B = \mathbb{R}^{2n-2}$, ánh xạ $\rho$ bỏ đi $q_n$, và $\omega_B = \sum_{i<n} dq_i \wedge dp_i$.
3. Dạng hạn chế là $0$, nên hạt nhân là toàn bộ $TC$ và $C$ là một lá. Khi đó $B$ là một điểm, và $\omega_B = 0$.
:::

::: answer chk:redu-mwm
1. Mức là một mặt cầu $S^5$ có số chiều $5$, và không gian rút gọn $\mathbb{C}P^2$ có số chiều $4$.
2. Nếu $\mu^{-1}(0)$ khác rỗng và tác động trên nó là tự do, thì không gian rút gọn là một đa tạp khác rỗng. Số chiều $\dim M - 2\dim G$ của nó không âm.
3. Hàm $H$ không đổi trên mức, nên hàm Hamilton rút gọn là hằng. Mọi điểm đều đứng yên.
:::

::: answer chk:redu-examples
1. Với $k = n$, mức là $U(n)$, và tác động có một quỹ đạo. Vậy không gian rút gọn là một điểm. Với $k > n$, không có $k$ vectơ nào trong $\mathbb{C}^n$ là trực chuẩn. Mức là rỗng.
2. Ánh xạ mômen là $0$, vì $\mathfrak{g} = 0$. Vậy $(T^*Q)/G$ vi phôi symplectic với $T^*(Q/G)$.
3. Hai tam giác cho $1 \le d \le 7$ và $0.5 \le d \le 10.5$. Vậy $d$ lấp đầy $[1, 7]$, và diện tích là $12\pi$. Không đa giác nào nằm trên một đường thẳng, vì chỉ có một cạnh không phải là số nguyên.
:::

::: answer chk:redu-stages
1. Nhóm con ổn định của $\eta \ne 0$ là một đường tròn. Vậy số chiều là $\dim M - 3 - 1 = \dim M - 4$.
2. Nhóm $G_2$ phải tác động tự do lên $\mu_2^{-1}(0)$.
3. Vế trái là $x'\,dp_x - p_x'\,dx + y'\,dp_y - p_y'\,dy - cb\,(x'\,dy - y'\,dx)$. Hệ số của $dx$ trong $dh$ là $0$, nên $-p_x' + cb\,y' = 0$. Hệ số của $dp_y$ cho $y' = p_y$. Vậy $p_x' = cb\,p_y$.
:::

::: answer chk:redu-duistermaat-heckman
1. Không gian rút gọn tại mức $c$ là $\mathbb{C}P^2$ với $\frac c\pi\omega_{\mathrm{FS}}$. Thể tích của nó là $\frac{c^2}{\pi^2} \cdot \frac{\pi^2}{2} = \frac{c^2}{2}$, một đa thức bậc $2$.
2. Diện tích tuyến tính theo mức, nên nó là $4$.
3. Diện tích tại mức $t$ là $t$, nên $-\int_B \beta = 1$. Tích phân là $-1$.
:::

::: answer chk:redu-cuts
1. Nhóm con ổn định của các điểm với $z_1 = 0$ có ba phần tử. Vậy góc là $\frac{2\pi}{3}$.
2. Mỗi phép cắt là một nửa đóng của mặt cầu mà đường tròn biên của nó đã trở thành một điểm. Đó là một mặt cầu có diện tích $2\pi$. Ánh xạ mômen của nó có ảnh $[0, 2\pi]$ hoặc $[-2\pi, 0]$.
3. Bước về tính tự do không còn đúng với $w = 0$. Các điểm $(x, 0)$ của mức được giữ nguyên bởi $t = \frac12$.
:::

## Bài tập

::: solution exr:redu-translation
Trường của tác động là $\partial_{q_1}$, và $\omega_0(\partial_{q_1}, \cdot) = dp_1$. Vậy $\mu = p_1$. Mức $p_1 = c$ có các tọa độ $q_1$ và $(q_i, p_i)$ với $i \ge 2$. Dạng hạn chế là $\sum_{i \ge 2} dq_i \wedge dp_i$. Nhóm không compact, nhưng ta thấy được thương trong các tọa độ: bỏ đi $q_1$. Vậy không gian rút gọn là $\mathbb{R}^{2n-2}$ với $\omega_0$ với mỗi $c$.
:::

::: solution exr:redu-sphere-levels
Ảnh của $\mu$ là $[-2\pi, 2\pi]$. Mức là rỗng với $\lvert c\rvert > 2\pi$, và khi đó không gian rút gọn là rỗng. Với $c = \pm 2\pi$, mức là một cực, tức là một điểm bất động. Với $\lvert c\rvert < 2\pi$, mức là một đường tròn, tác động lên nó là tự do, và không gian rút gọn là một điểm. Điều này phù hợp với $\dim M - 2\dim G = 0$.
:::

::: solution exr:redu-poles
Đường tròn di chuyển điểm gốc của một đối vectơ như trên $S^2$. Vậy một nhóm con ổn định của $(q, p)$ được chứa trong nhóm con ổn định của $q$, và nó là tầm thường nếu $q$ không phải là một cực. Cho $q$ là một cực. Một góc $t \ne 0$ quay mặt phẳng $T_q^*S^2$ bởi một phép quay không tầm thường, và phép quay này chỉ giữ cố định $p = 0$. Vậy đúng các đối vectơ không tại hai cực có nhóm con ổn định không tầm thường, đó là toàn bộ đường tròn. Vì $\mu(q, p) = p(\xi_{S^2}(q))$ bằng $0$ ở đó, cả hai nằm trong $\mu^{-1}(0)$.
:::

::: solution exr:redu-stiefel-dimension
Không gian các ma trận cỡ $n \times k$ có số chiều thực $2nk$, và $\dim U(k) = k^2$. Vậy số chiều là $2nk - 2k^2 = 2k(n - k)$. Với $1 \le k \le n$, nó bằng $0$ khi và chỉ khi $k = n$. Khi đó không gian là một điểm, chính là mặt phẳng $\mathbb{C}^n$.
:::

::: solution exr:redu-two-spheres
Một điểm $(u, v)$ bị di chuyển bởi mọi $t \ne 0$ trừ khi cả $u$ và $v$ đều là các cực. Bốn cặp cực là các điểm bất động, với các giá trị $4\pi$, $0$, $0$ và $-4\pi$ của $\mu$. Vậy tác động là tự do trên các mức khác rỗng với $c \ne 0$ và $\lvert c\rvert < 4\pi$.

Cho $0 < c < 4\pi$. Không gian rút gọn là một mặt compact. Phép quay của nhân tử thứ nhất giao hoán với tác động, nên nó tác động lên không gian rút gọn với hàm Hamilton $H_1 = 2\pi h_1$. Trên mức $H_1 + H_2 = c$ ta có $H_2 \le 2\pi$, nên $H_1$ lấp đầy $[c - 2\pi, 2\pi]$. Phía trên một giá trị ở bên trong, cả $u$ và $v$ đều nằm trên các vĩ tuyến. Xuyến $T^2$ tác động lên tích của hai đường tròn này một cách tự do và với một quỹ đạo. Vậy các điểm của không gian rút gọn phía trên giá trị này là một quỹ đạo tự do của đường tròn thứ nhất, với chu kỳ $1$. Phía trên mỗi đầu mút, một trong hai điểm là một cực, và có một điểm. Vậy hai bước cuối trong chứng minh của @prop:redu-polygon áp dụng được, với chu kỳ $1$ thay cho $2\pi$. Không gian là một mặt cầu, và diện tích của nó là độ dài của đoạn này, $4\pi - c$. Với $c < 0$, ta áp dụng ánh xạ $(u, v) \mapsto (Ru, Rv)$ với phép quay nửa vòng $R$ quanh một trục nằm ngang. Nó giữ nguyên dạng và đổi dấu của $\mu$, nên diện tích là $4\pi - \lvert c\rvert$.
:::

::: solution exr:redu-scaled-fs
Mức là mặt cầu $\lvert z\rvert = r$. Ánh xạ $f(z) = rz$ từ mặt cầu đơn vị đến nó là một vi phôi giao hoán với đường tròn. Vậy nó cảm sinh một vi phôi từ $\mathbb{C}P^n$ đến không gian rút gọn. Vì $f^*\omega_0 = r^2\omega_0$, dạng rút gọn chuyển thành một dạng mà dạng kéo lùi của nó lên mặt cầu đơn vị là hạn chế của $r^2\omega_0$. Dạng này là $r^2\omega_{\mathrm{FS}}$, vì phép kéo lùi là đơn ánh. Một đường thẳng có diện tích $\pi$ đối với $\omega_{\mathrm{FS}}$, nên ở đây nó có diện tích $\pi r^2$.
:::

::: solution exr:redu-central-force
Quay không gian sao cho $\eta = \ell e_3$. Nếu $q \times p = \eta$, thì $q$ và $p$ trực giao với $e_3$. Viết $q = r(\cos\varphi\,e_1 + \sin\varphi\,e_2)$ và tách $p$ thành một phần dọc theo $q$ và một phần trực giao. Phương trình cho
$$ p = p_r\,\frac{q}{r} + \frac{\eta \times q}{r^2} . $$
Vậy $(r, \varphi, p_r)$ với $r > 0$ là các tọa độ trên mức. Nhóm con ổn định $G_\eta$ gồm các phép quay quanh $e_3$, và chúng tác động tự do bởi $\varphi \mapsto \varphi + \gamma$. Vậy $(r, p_r)$ là các tọa độ trên thương. Vectơ đơn vị $\eta \times q/(\ell r)$ là hướng mà theo đó $\varphi$ tăng. Vậy trên mức
$$ \lambda = p \cdot dq = p_r\,dr + \ell\,d\varphi , \qquad \omega = -d\lambda = dr \wedge dp_r . $$
Hai phần của $p$ trực giao, nên $\lvert p\rvert^2 = p_r^2 + \ell^2/r^2$. Điều này cho năng lượng. Số hạng $\ell^2/(2mr^2)$ đẩy vật ra xa tâm.
:::

::: solution exr:redu-triangles
Theo giả thiết $\pm r_1 \pm r_2 \pm r_3 \ne 0$ với mọi dấu. Vậy @prop:redu-polygon cho một đa tạp có số chiều $6 - 6 = 0$, hoặc tập rỗng. Có một tam giác với các cạnh này. Cho $(u_1, u_2, u_3)$ và $(v_1, v_2, v_3)$ là hai tam giác như vậy. Khi đó $\lvert u_1\rvert = \lvert v_1\rvert$, $\lvert u_2\rvert = \lvert v_2\rvert$, và từ $\lvert u_1 + u_2\rvert = r_3$ ta được $u_1 \cdot u_2 = v_1 \cdot v_2$. Các vectơ $u_1$ và $u_2$ độc lập. Vậy phép quay đưa hệ $u_1, u_2, u_1 \times u_2$ đến $v_1, v_2, v_1 \times v_2$ tồn tại, và nó đưa $u_3$ đến $v_3$. Mọi tam giác tạo thành một quỹ đạo.
:::

::: solution exr:redu-lagrangian
Nhóm tác động tự do lên $L$, nên $L/G$ là một đa tạp có số chiều $\frac12\dim M - \dim G$ theo @thm:redu-quotient. Đây là một nửa của $\dim M//G$. Phép bao hàm cảm sinh một ánh xạ trơn đơn ánh $j \colon L/G \to M//G$. Nếu một vectơ tiếp xúc $v$ của $L$ tiếp xúc với một quỹ đạo của $G$, thì nó tiếp xúc với một quỹ đạo trong $L$, vì $L$ bất biến. Vậy $j$ là một phép dìm. Một tập con đóng của $L/G$ đến từ một tập con đóng bất biến của mức, nên $j$ là một ánh xạ đóng. Do đó $j$ là một phép nhúng. Dạng kéo lùi của $j^*\omega_{\mathrm{red}}$ lên $L$ là hạn chế của $\omega$, và nó bằng $0$. Vậy $j^*\omega_{\mathrm{red}} = 0$, và $L/G$ là Lagrange.
:::

::: solution exr:redu-torus
Ta có $T^*T^n = T^n \times \mathbb{R}^n$ với các tọa độ $(q, p)$. Các phép tịnh tiến di chuyển $q$, và ánh xạ mômen là $\mu(q, p) = p$. Mỗi mức $\mu = c$ là một mặt xuyến $T^n \times \{c\}$, mà trên đó nhóm tác động tự do với một quỹ đạo. Vậy mỗi không gian rút gọn là một điểm.
:::

::: solution exr:redu-ellipsoid
Tập $C$ là mức $1$ của $H = \pi\lvert z_1\rvert^2/a + \pi\lvert z_2\rvert^2/b$. Theo @prop:hflw-characteristics, các lá của nó là các quỹ đạo của dòng của $H$, tức là $(z_1, z_2) \mapsto (e^{-2\pi it/a}z_1, e^{-2\pi it/b}z_2)$. Nếu $z_2 = 0$ hoặc $z_1 = 0$, thì lá là một đường tròn và nó đóng. Nếu không, lá nằm trong mặt xuyến với $\lvert z_1\rvert$ và $\lvert z_2\rvert$ cố định. Theo các góc, nó là một đường thẳng có độ dốc vô tỉ $a/b$, nên nó trù mật trong mặt xuyến (@prop:sie-dense-line). Bao đóng là mặt xuyến.

Mặt xuyến không phải là một lá, vì một lá là ảnh của một đường thẳng và có độ đo $0$ trong mặt xuyến. Lấy hai lá $l \ne l'$ trong nó. Một tập mở của $C$ chứa $l$ và là một hợp của các lá thì gặp mặt xuyến theo một tập mở khác rỗng, nên nó gặp lá trù mật $l'$. Khi đó nó chứa $l'$. Vậy $l$ và $l'$ không có các lân cận rời nhau trong không gian các lá.
:::

::: solution exr:redu-hopf-class
Trường của tác động là $\xi(z) = -2\pi iz$, nên $\alpha(\xi) = \langle -iz, -iz\rangle = 1$ với $\lvert z\rvert = 1$. Một ánh xạ unita $u$ thỏa mãn $\langle -iuz, uv\rangle = \langle -iz, v\rangle$, nên $\alpha$ bất biến. Từ $\omega_0(v, w) = \langle iv, w\rangle$ ta được $\alpha = -\frac{1}{2\pi}\omega_0(z, \cdot) = -\frac{1}{2\pi}\sum_j (q_j\,dp_j - p_j\,dq_j)$. Vậy $d\alpha = -\frac1\pi\omega_0$ trên $S^3$. Hạn chế của $\omega_0$ là dạng kéo lùi của $\omega_{\mathrm{FS}}$, nên $\beta = -\frac1\pi\omega_{\mathrm{FS}}$. Diện tích của $\mathbb{C}P^1$ là $\pi$, nên tích phân của $\beta$ là $-1$.
:::

::: solution exr:redu-finite
Một nhóm hữu hạn là một nhóm Lie compact có số chiều $0$. Theo @thm:redu-quotient, $M/\Gamma$ là một đa tạp có số chiều của $M$, và $\pi$ là một phép ngập giữa các đa tạp có cùng số chiều, nên là một vi phôi địa phương. Dạng $\omega$ bất biến và không có các hướng của quỹ đạo, nên nó là cơ sở. Theo @lem:redu-basic-forms, $\omega = \pi^*\bar\omega$ với một dạng đóng $\bar\omega$, và nó không suy biến vì $d\pi$ là một đẳng cấu tại mỗi điểm.

Ánh xạ xuyên tâm đối $x \mapsto -x$ của $S^2$ đưa $\sigma_u(v, w) = u \cdot (v \times w)$ đến $(-u) \cdot (v \times w)$. Vậy nó đổi dấu của $\sigma$ và không phải là một vi phôi symplectic. Không dạng nào khác giúp được, vì thương là mặt phẳng xạ ảnh thực, và nó không định hướng được.
:::

::: solution exr:redu-equal-sides
Một phép quay $R \ne I$ giữ nguyên một đa giác khi và chỉ khi mọi cạnh nằm trên trục của nó. Vậy tác động là tự do tại mọi đa giác không nằm trên một đường thẳng. Trên một đường thẳng với vectơ đơn vị $e$, các cạnh là $u_j = \varepsilon_je$ với $\varepsilon_j = \pm 1$ và $\sum \varepsilon_j = 0$. Có $6$ cách chọn các dấu. Các phép quay đưa $e$ đến mọi vectơ đơn vị, kể cả $-e$. Vậy các cách chọn $\varepsilon$ và $-\varepsilon$ cho cùng một quỹ đạo, và không có hai cách chọn nào khác như vậy, vì các tích $\varepsilon_i\varepsilon_j = u_i \cdot u_j$ là bất biến. Vậy có $3$ điểm. Chúng được xác định bởi cạnh bằng $u_1$.

- Nếu $u_2 = u_1$, thì $d = \lvert u_1 + u_2\rvert = 2$.
- Nếu $u_3 = u_1$ hoặc $u_4 = u_1$, thì $u_2 = -u_1$ và $d = 0$.
:::

::: solution exr:redu-monopole
Theo @prop:redu-magnetic với $Q = S^3$ và dạng liên thông của @exr:redu-hopf-class, dạng là $\omega_{\mathrm{can}} - c\,\tau^*\beta = \omega_{\mathrm{can}} + \frac c\pi\tau^*\omega_{\mathrm{FS}}$.

Một đối vectơ tại mức $c$ là $p = p_0 + c\,\alpha$ với $p_0(\xi) = 0$. Đối vectơ $\alpha_z$ thuộc về vectơ tiếp xúc $-iz/(2\pi)$, một bội của $\xi(z)$, với độ dài $\frac{1}{2\pi}$. Vậy $p_0$ và $\alpha$ trực giao, và
$$ \frac12\lvert p\rvert^2 = \frac12\lvert p_0\rvert^2 + \frac{c^2}{8\pi^2} . $$
Cho $\mathbb{C}P^1$ mêtric mà với nó $d\rho$ là một phép đẳng cự trên phần bù trực giao của $\xi$. Khi đó $\lvert p_0\rvert = \lvert\bar p\rvert$. Vậy hàm này trở thành $\frac12\lvert\bar p\rvert^2$ cộng với hằng số $\frac{c^2}{8\pi^2}$. Chuyển động là chuyển động của một hạt tích điện trên một mặt cầu trong một từ trường không đổi.

Dạng là khớp khi và chỉ khi $c = 0$. Với $c = 0$ nó là $-d\lambda$. Với $c \ne 0$, hạn chế nó lên lát cắt không. Ở đó $\omega_{\mathrm{can}}$ là $0$, và tích phân của $\frac c\pi\omega_{\mathrm{FS}}$ là $c \ne 0$. Theo @prop:stk-exact-zero, dạng này không khớp.
:::

::: solution exr:redu-two-cuts
1. Viết $z = (z', z_{n+1})$. Tác động là $t \cdot [z' : z_{n+1}] = [e^{-2\pi it}z' : z_{n+1}]$, theo @prop:momt-projective. Nếu $t$ giữ nguyên điểm đó, thì $e^{-2\pi it}z' = sz'$ và $z_{n+1} = sz_{n+1}$ với một số $s$. Với $0 < \mu < \pi$, cả $z'$ và $z_{n+1}$ đều khác $0$, nên $s = 1$ và $t = 0$.

2. Với phần $\mu \le c$, ta dùng $\mu + \pi\lvert w\rvert^2 = c$ trên $\mathbb{C}P^n \times \mathbb{C}$. Chỉ các điểm với $\mu \le c$ xuất hiện. Chúng nằm trong hình cầu của @prop:darb-ball-in-cpn, nơi $\mu = \pi\lvert z\rvert^2$. Vậy mức là mặt cầu $\pi(\lvert z\rvert^2 + \lvert w\rvert^2) = c$ trong $\mathbb{C}^{n+1}$ với tác động thông thường. Theo @exr:redu-scaled-fs, không gian rút gọn là $(\mathbb{C}P^n, \frac c\pi\omega_{\mathrm{FS}})$.

   Phép cắt kia được phủ bởi hai tập mở. Một tập là ảnh của $\{\mu > c\}$, và tập kia là phép cắt của hình cầu mở $\{\mu < \pi\}$. Chúng gặp nhau trong lớp vỏ $c < \mu < \pi$. Đây là @def:redu-blow-up cho phép nhúng $\Psi$ của hình cầu $B(1)$ và $\pi r^2 = c$. Vậy phép cắt này là phép nổ của $\mathbb{C}P^n$ tại $[0 : 1]$ có cỡ $c$.

3. Theo @exr:darb-volume-cpn, thể tích thứ nhất là $\frac{c^n}{\pi^n} \cdot \frac{\pi^n}{n!} = \frac{c^n}{n!}$. Thể tích thứ hai là $\frac{\pi^n - c^n}{n!}$ theo @prop:redu-blow-up-volume. Tổng là $\frac{\pi^n}{n!}$, thể tích của $\mathbb{C}P^n$. Lý do là mỗi phần mở giữ nguyên thể tích của nó và mức có độ đo $0$.

4. Cho $Z = \mu^{-1}(c)$. Tại một điểm $(x, 0)$, không gian tiếp xúc của mức trong $M \times \mathbb{C}$ là $T_xZ \oplus \mathbb{C}$, vì đạo hàm của $\lvert w\rvert^2$ là $0$ tại $w = 0$. Đa tạp con là $(Z \times \{0\})/S^1$. Vậy phân thớ pháp của nó là $(Z \times \mathbb{C})/S^1$. Đường tròn tác động lên $\mathbb{C}$ bởi $e^{2\pi it}$ với phép cắt $\mu \ge c$ và bởi $e^{-2\pi it}$ với phép cắt $\mu \le c$. Ánh xạ $[x, w] \mapsto [x, \bar w]$ đưa phân thớ này đến phân thớ kia, và nó là tuyến tính liên hợp trên các thớ.
:::

::: solution exr:redu-sampling
Chọn bốn vectơ đơn vị độc lập, mỗi vectơ có độ cao phân phối đều trong $[-1, 1]$ và góc phân phối đều. Tích của bốn mặt cầu có thể tích $\prod_j 4\pi r_j$ đối với các dạng của @ex:momt-so3. Nếu tỉ lệ $\kappa$ của các mẫu nằm trong $\lvert\sum r_ju_j\rvert < \varepsilon$, thì
$$ A \approx \frac{\kappa\prod_j 4\pi r_j}{8\pi^2 \cdot \frac{4\pi}{3}\varepsilon^3} . $$

Chương trình dùng $10^7$ mẫu với một hạt giống cố định và $\varepsilon = 0.3$.

```go file=examples/G16/reduction/reduction.go region=sampling
// SampleArea estimates the area of the space of the quadrilaterals
// with the sides l from n random points of the four spheres. It also
// returns the number of the samples whose sum is shorter than eps.
func SampleArea(rng *rand.Rand, l [4]float64, eps float64, n int) (float64, int) {
    hits, volume := 0, 1.0
    for _, r := range l {
        volume *= 4 * math.Pi * r
    }
    for range n {
        var x, y, z float64
        for _, r := range l {
            h, a := 2*rng.Float64()-1, 2*math.Pi*rng.Float64()
            s := r * math.Sqrt(1-h*h)
            x, y, z = x+s*math.Cos(a), y+s*math.Sin(a), z+r*h
        }
        if x*x+y*y+z*z < eps*eps {
            hits++
        }
    }
    ball := 4 * math.Pi / 3 * eps * eps * eps
    share := float64(hits) / float64(n)
    return share * volume / (8 * math.Pi * math.Pi * ball), hits
}
```

Nó cho $A \approx 12.50$, và @eq:redu-diagonal-range cho $2\pi(3 - 1) = 4\pi \approx 12.57$. Sai số có hai nguồn. Khoảng $4500$ mẫu được đếm, nên sai số thống kê vào khoảng $1.5$ phần trăm. Thể tích trong hình cầu không tỉ lệ một cách chính xác với $\varepsilon^3$, và sai số này giảm theo $\varepsilon$. Một $\varepsilon$ nhỏ hơn cần nhiều mẫu hơn.
:::

::: solution exr:redu-lean-quotient
Một dạng thay phiên là phản đối xứng. Với $w \in W$, ánh xạ $\omega(\cdot, w)$ là $0$ trên $W^\omega$, nên nó cho một ánh xạ tuyến tính trên thương $W/(W \cap W^\omega)$. Ánh xạ này phụ thuộc tuyến tính vào $w$ và là $0$ với $w \in W^\omega$. Vậy nó cũng đi xuống thương ở vị trí thứ hai. Nếu $\omega(v, w) = 0$ với mọi $w \in W$, thì $v \in W^\omega$, nên lớp của nó là $0$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (alt : ∀ v, B v v = 0)
    (W K : Submodule ℝ V) (hK : ∀ v, v ∈ K ↔ ∀ w ∈ W, B v w = 0) :
    ∃ C : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
          (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ,
      (∀ v w : W, C (Submodule.Quotient.mk v)
          (Submodule.Quotient.mk w) = B v w) ∧
      ∀ x, (∀ y, C x y = 0) → x = 0 := by
  have skew : ∀ v w, B v w = -B w v := by
    intro v w
    have h := alt (v + w)
    simp only [map_add, LinearMap.add_apply, alt] at h
    linarith
  -- the restriction of the form to W, first argument on the quotient
  let R : W →ₗ[ℝ] W →ₗ[ℝ] ℝ := B.domRestrict₁₂ W W
  let C₁ : (W ⧸ K.comap W.subtype) →ₗ[ℝ] W →ₗ[ℝ] ℝ :=
    (K.comap W.subtype).liftQ R (by
      intro v hv
      ext w
      exact (hK v).1 hv w w.2)
  let C₂ : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
      (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ :=
    (K.comap W.subtype).liftQ C₁.flip (by
      intro w hw
      apply LinearMap.ext
      intro x
      obtain ⟨v, rfl⟩ := Submodule.Quotient.mk_surjective _ x
      change B v w = 0
      rw [skew, (hK w).1 hw v v.2, neg_zero])
  refine ⟨C₂.flip, fun v w => rfl, ?_⟩
  intro x hx
  obtain ⟨v, rfl⟩ := Submodule.Quotient.mk_surjective _ x
  rw [Submodule.Quotient.mk_eq_zero]
  exact (hK v).2 fun w hw =>
    hx (Submodule.Quotient.mk ⟨w, hw⟩)
```
:::
