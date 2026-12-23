---
title: "Phép đưa về phần xuyên tâm"
source: content/N12-spectral-theory/10-schrodinger-operators/05-schr-radial.md
source_hash: "01599bff"
translator: agent
reviewed_by: ""
---

Một thế $V(x) = v(|x|)$ trong $\mathbb{R}^3$ không đổi dưới các phép quay, và $-\Delta + V$ cũng vậy. Trên mỗi phần của $L^2(\mathbb{R}^3)$ mà các phép quay bảo toàn, $-\Delta + V$ trở thành một toán tử trên nửa đường thẳng. Viết $x = r\omega$ với $r = |x|$ và $\omega \in S^2$, và cho $\sigma$ là độ đo mặt của tọa độ cực (@thm:cvar-polar), nên $\int_{\mathbb{R}^3} f \, dx = \int_0^\infty \int_{S^2} f(r\omega) \, d\sigma(\omega) \, r^2 \, dr$.

Cho $P_\ell$ là không gian các đa thức thuần nhất bậc $\ell$ theo $x_1, x_2, x_3$ với hệ số phức, với $P_{-1} = P_{-2} = 0$, và $h_\ell = \{ p \in P_\ell : \Delta p = 0 \}$. Không gian $\mathcal{H}_\ell$ các hàm điều hòa cầu bậc $\ell$ gồm các hạn chế $Y = p|_{S^2}$ với $p \in h_\ell$; khi đó $p(x) = r^\ell Y(\omega)$. Đếm các đơn thức cho $\dim P_\ell = \binom{\ell + 2}{2}$. Với $p \in h_\ell$ và $g \in C^2(0, \infty)$, ta dùng hệ thức Euler $x \cdot \nabla p = \ell p$, $\nabla g(r) = g'(r) x/r$ và $\Delta g(r) = g'' + 2g'/r$. Chúng cho, trên $\mathbb{R}^3 \setminus \{0\}$,
$$ \Delta \big( g(r) p(x) \big) = (\Delta g) p + 2 \nabla g \cdot \nabla p + g \Delta p = \Big( g'' + \frac{2\ell + 2}{r} g' \Big) p . $$ {#eq:schr-product}

::: theorem thm:schr-spherical-harmonics (Các hàm điều hòa cầu)
1. $P_\ell = h_\ell \oplus |x|^2 P_{\ell - 2}$, và $\dim \mathcal{H}_\ell = 2\ell + 1$.
2. $\mathcal{H}_\ell$ và $\mathcal{H}_m$ trực giao trong $L^2(S^2)$ với $\ell \ne m$.
3. $L^2(S^2)$ là tổng trực giao của các $\mathcal{H}_\ell$, $\ell \ge 0$.
:::

::: proof
*Phần 1.* Với $p \in P_\ell$, cho $\bar p(\partial)$ là toán tử có được khi thay $x_j$ bằng $\partial_j$ và thay các hệ số bằng các liên hợp của chúng, và cho $[p, q] = \bar p(\partial) q$ với $p, q \in P_\ell$, đó là một số. Với các đơn thức, $\partial^\alpha x^\beta = \alpha! \, \delta_{\alpha\beta}$ khi $|\alpha| = |\beta|$, nên $[\cdot, \cdot]$ là một tích vô hướng trên $P_\ell$. Với $p \in P_{\ell - 2}$ và $q \in P_\ell$, $[|x|^2 p, q] = \bar p(\partial) \Delta q = [p, \Delta q]$. Vậy phần bù trực giao của $|x|^2 P_{\ell - 2}$ trong $P_\ell$ là hạt nhân của $\Delta : P_\ell \to P_{\ell - 2}$, tức là $h_\ell$. Do đó $\dim h_\ell = \binom{\ell + 2}{2} - \binom{\ell}{2} = 2\ell + 1$. Phép hạn chế xuống $S^2$ là đơn ánh trên $P_\ell$, vì $p(x) = r^\ell p(\omega)$.

*Phần 2.* Cho $p \in h_\ell$, $q \in h_m$, và cho $\chi \in C_c^\infty(0, \infty)$ là hàm thực khác $0$. Các hàm $f = \chi(r) p$ và $g = \chi(r) q$ thuộc $C_c^\infty(\mathbb{R}^3 \setminus \{0\})$, và hai lần tích phân từng phần cho $\int (\Delta f) \bar g \, dx = \int f \Delta \bar g \, dx$. Ta cũng có $\bar q \in h_m$. Đặt $D_\ell \chi = \chi'' + (2\ell + 2) \chi'/r$ và $I = \int_{S^2} p \bar q \, d\sigma$. Theo @eq:schr-product và tọa độ cực, vì $p(r\omega) \overline{q(r\omega)} = r^{\ell + m} p(\omega) \overline{q(\omega)}$ nên
$$ I \int_0^\infty (D_\ell \chi) \chi \, r^{\ell + m + 2} \, dr = I \int_0^\infty \chi (D_m \chi) \, r^{\ell + m + 2} \, dr . $$
Hiệu của hai tích phân là
$$ (2\ell - 2m) \int_0^\infty \chi \chi' r^{\ell + m + 1} \, dr = -(\ell - m)(\ell + m + 1) \int_0^\infty \chi^2 r^{\ell + m} \, dr , $$
bằng cách tích phân từng phần với $(\chi^2)'$. Với $\ell \ne m$, hiệu này khác $0$, nên $I = 0$.

*Phần 3.* Áp dụng phần 1 nhiều lần, ta được $P_\ell = h_\ell \oplus |x|^2 h_{\ell - 2} \oplus |x|^4 h_{\ell - 4} \oplus \cdots$. Vì $|x| = 1$ trên $S^2$, hạn chế của mọi đa thức nằm trong một tổng hữu hạn các $\mathcal{H}_\ell$. Các hạn chế này lập thành một đại số các hàm liên tục trên $S^2$, chứa các hằng số, tách các điểm và đóng đối với phép liên hợp. Theo @thm:sw-stone-weierstrass, đại số này trù mật trong $C(S^2)$ theo chuẩn supremum, và do đó theo chuẩn của $L^2(S^2)$. Cuối cùng, $C(S^2)$ trù mật trong $L^2(S^2)$. Với $g \in L^2(S^2)$, cho $G(x) = g(x/|x|)$ với $1 < |x| < 2$ và $G = 0$ ở những chỗ khác. Theo @prop:ftr-schwartz-dense, có các $F_k \in C_c^\infty(\mathbb{R}^3)$ với $F_k \to G$ trong $L^2(\mathbb{R}^3)$, và theo tọa độ cực $\int_1^2 \lVert F_k(r \cdot) - g \rVert_{L^2(S^2)}^2 r^2 \, dr \to 0$. Vậy với các $r_k$ nào đó, các hàm liên tục $F_k(r_k \cdot)$ dần tới $g$. Kết hợp với phần 2, các $\mathcal{H}_\ell$ trực giao và tổng của chúng trù mật.
:::

Chẳng hạn, $h_1$ được sinh bởi $x_1, x_2, x_3$, và $h_2$ bởi $x_1 x_2, x_1 x_3, x_2 x_3, x_1^2 - x_2^2, x_1^2 + x_2^2 - 2x_3^2$ (@fig:schr-harmonics). Phần 1 cũng giải thích @ex:schr-degeneracy-three. Theo @eq:schr-hermite, các vectơ riêng của dao động tử trong $\mathbb{R}^3$ ứng với $2N + 3$ là $p \, e^{-|x|^2/2}$, trong đó phần thuần nhất bậc cao nhất của $p$ chạy qua $P_N$. Khi đó $P_N = h_N \oplus |x|^2 h_{N-2} \oplus \cdots$ tách bội: $\binom{N+2}{2} = (2N + 1) + (2N - 3) + \cdots$.

::: figure fig:schr-harmonics {fig=n12-schr-harmonics width=0.95}
Các hàm điều hòa cầu thực trên mặt cầu đơn vị, dương ở chỗ tô đậm và âm ở chỗ tô nhạt, với các đường nút là nơi chúng bằng không. (a) Bậc $0$: hằng số. (b) Bậc $1$: $x_3$, với xích đạo là đường nút. (c) Bậc $2$: $x_1^2 + x_2^2 - 2x_3^2$, với hai đường vĩ tuyến. (d) Bậc $2$: $x_1 x_2$, với hai đường tròn lớn đi qua các cực.
:::

::: proposition prop:schr-radial-reduction (Phép đưa về phần xuyên tâm)
Với mỗi $\ell$, cho $Y_{\ell m}$, $-\ell \le m \le \ell$, là một cơ sở trực chuẩn của $\mathcal{H}_\ell$, và cho $v : (0, \infty) \to \mathbb{R}$ liên tục, với $V(x) = v(|x|)$.

1. Ánh xạ $W$ đưa một họ $(u_{\ell m})$ trong $\bigoplus_{\ell, m} L^2(0, \infty)$ tới $\sum_{\ell, m} r^{-1} u_{\ell m}(r) Y_{\ell m}(\omega)$ là unita lên $L^2(\mathbb{R}^3)$. Nghịch đảo của nó đưa $\psi$ tới
$$ u_{\ell m}(r) = r \int_{S^2} \overline{Y_{\ell m}(\omega)} \, \psi(r\omega) \, d\sigma(\omega) . $$ {#eq:schr-radial-coefficient}
2. Nếu $u \in C^2(0, \infty)$ và $Y \in \mathcal{H}_\ell$ thì $f(x) = r^{-1} u(r) Y(\omega)$ thuộc lớp $C^2$ trên $\mathbb{R}^3 \setminus \{0\}$, và ở đó
$$ (-\Delta + V) f = r^{-1} (\tau_\ell u)(r) \, Y(\omega) , \qquad \tau_\ell = -\frac{d^2}{dr^2} + \frac{\ell(\ell + 1)}{r^2} + v(r) . $$ {#eq:schr-radial}

Vậy trên các hàm $W(u_{\ell m})$ chỉ có hữu hạn $u_{\ell m} \ne 0$, tất cả thuộc $C_c^\infty(0, \infty)$, $-\Delta + V$ tác động như tổng trực giao của các $\tau_\ell$, mỗi toán tử lặp lại $2\ell + 1$ lần.
:::

::: proof
*Phần 1.* Với một họ hữu hạn, tọa độ cực và tính trực chuẩn của các $Y_{\ell m}$ cho $\lVert \sum r^{-1} u_{\ell m} Y_{\ell m} \rVert^2 = \int_0^\infty \int_{S^2} |\sum u_{\ell m}(r) Y_{\ell m}(\omega)|^2 \, d\sigma \, dr = \sum \lVert u_{\ell m} \rVert^2$. Vậy $W$ mở rộng thành một phép đẳng cự. Cho $\psi \in L^2(\mathbb{R}^3)$. Theo tọa độ cực và định lý Fubini, $\psi(r \cdot) \in L^2(S^2)$ với hầu hết $r$. Theo phần 3 của @thm:schr-spherical-harmonics, nó bằng $\sum_{\ell, m} r^{-1} u_{\ell m}(r) Y_{\ell m}$ trong $L^2(S^2)$, với $u_{\ell m}$ như trong @eq:schr-radial-coefficient và $\int_{S^2} |\psi(r\omega)|^2 \, d\sigma = r^{-2} \sum |u_{\ell m}(r)|^2$. Lấy tích phân theo $r^2 \, dr$ thì được $\sum \lVert u_{\ell m} \rVert^2 = \lVert \psi \rVert^2$ và $\psi = W(u_{\ell m})$. Vậy $W$ là toàn ánh.

*Phần 2.* Viết $Y(\omega) = r^{-\ell} p(x)$ với $p \in h_\ell$, nên $f = g(r) p(x)$ với $g = u \, r^{-\ell - 1}$, thuộc lớp $C^2$ ở ngoài $0$. Từ $g' = u' r^{-\ell - 1} - (\ell + 1) u r^{-\ell - 2}$ và $g'' = u'' r^{-\ell - 1} - 2(\ell + 1) u' r^{-\ell - 2} + (\ell + 1)(\ell + 2) u r^{-\ell - 3}$, ta được
$$ g'' + \frac{2\ell + 2}{r} g' = u'' r^{-\ell - 1} - \ell(\ell + 1) u \, r^{-\ell - 3} . $$
Theo @eq:schr-product, $\Delta f = r^{-1} \big( u'' - \ell(\ell + 1) u / r^2 \big) Y$, và cộng thêm $V f = r^{-1} v u Y$ thì được @eq:schr-radial.
:::

Hàm xuyên tâm là $u = r f$, và chuyển động góc phải trả giá bằng số hạng ly tâm $\ell(\ell + 1)/r^2$. Với hiđrô, $v(r) = -1/r$, và thế hiệu dụng $-1/r + \ell(\ell + 1)/r^2$ đẩy hạt ra xa $0$ khi $\ell$ tăng (@fig:schr-radial).

::: figure fig:schr-radial {fig=n12-schr-radial width=0.95}
(a) Các thế hiệu dụng $-\frac1r + \frac{\ell(\ell + 1)}{r^2}$ với $\ell = 0, 1, 2$, và các mức $-1/(4n^2)$ với $n = 1, 2, 3$ vẽ bằng nét đứt; mức $n$ thuộc về các thế có $\ell < n$. Giá trị nhỏ nhất với $\ell \ge 1$ là $-1/(4\ell(\ell + 1))$ tại $r = 2\ell(\ell + 1)$. (b) Các mức $-1/(4n^2)$ với $n \le 4$, sắp theo $\ell$: mức $n$ xuất hiện với $\ell = 0, \ldots, n - 1$, mỗi lần kể $2\ell + 1$ lần.
:::

::: check chk:schr-radial
1. Chứng minh rằng $(x_1 + i x_2)^\ell$ thuộc $h_\ell$.
2. Cho $u(r) = r e^{-r/2}$ và $v(r) = -1/r$. Tính $\tau_0 u$, và suy ra $(-\Delta - 1/|x|) e^{-|x|/2} = -\frac14 e^{-|x|/2}$ trên $\mathbb{R}^3 \setminus \{0\}$.
:::
