---
title: "Lời giải"
source: content/G12-lie-groups/05-haar-measure/solutions.md
source_hash: "ef843769"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lhaa-opening
1. Có. Theo @eq:lhaa-angle, xác suất là $1 - (\frac{\pi}{2} - 1)/\pi = \frac12 + \frac1\pi \approx 0.818$.
2. Các điểm có phần thực với giá trị tuyệt đối ít nhất là $\cos 5^\circ$, vì $q$ và $-q$ cho cùng một phép quay.
3. Có. Ánh xạ $q \mapsto qp$ cũng tuyến tính trên $\mathbb{R}^4$ và bảo toàn độ dài, nên nó bảo toàn $\sigma$.
:::

::: answer chk:lhaa-existence
1. Trong hai lần đổi thứ tự các tích phân, và ở chỗ ta chứng minh rằng $D$ là một hàm Borel. Mỗi lần, @thm:fub-tonelli cần các độ đo σ-hữu hạn.
2. Dạng $a^{-1}da \wedge a^{-1}db$. Cả hai nhân tử bất biến trái.
3. Với $h \in H$ và một tập Borel $A \subseteq H$, ta có $hA \subseteq H$ và $\mu_G(hA) = \mu_G(A)$. Các tập con compact của $H$ có độ đo hữu hạn, và $\mu_G(H) > 0$ vì $H$ mở và khác rỗng.
:::

::: answer chk:lhaa-modular
1. $3$, $6$ và $\frac32$.
2. Theo @prop:lhaa-modular và @eq:gliea-ad-exp, $\Delta_G(\exp X) = e^{-\operatorname{tr}\operatorname{ad} X}$. Nếu $\Delta_G = 1$ thì mọi vết này là $0$. Nếu chúng là $0$ thì $\Delta_G = 1$ tại mọi $\exp X$, và các phần tử này sinh ra $G$.
3. Với $n \ge 2$, đại số $\mathfrak{sl}(n, \mathbb{R})$ nửa đơn, và với $n = 1$, nhóm có một phần tử. Với $GL(n, \mathbb{R})$, ánh xạ $\operatorname{Ad}(g)$ là $X \mapsto gXg^{-1}$ trên các ma trận $n \times n$. Định thức của nó là $(\det g)^n(\det g)^{-n} = 1$.
:::

::: answer chk:lhaa-formulas
1. Các phép quay với $\beta$ gần $0$ hoặc $\pi$. Chúng giữ $\mathbf{e}_3$ gần như cố định hoặc gần như đảo ngược nó.
2. $j(X) = |(1 - e^{-x})/x|$ với giá trị $1$ tại $x = 0$. Độ đo Haar phải có mật độ $j(-X) = |(e^x - 1)/x|$.
3. Ở đó ánh xạ $\exp$ không phải là đơn ánh. Phép xoay quanh $\mathbf{n}$ một góc $\theta > \pi$ là phép xoay quanh $-\mathbf{n}$ một góc $2\pi - \theta$. Công thức sẽ đếm hầu hết các phép quay hai lần và cho tổng khối lượng $16\pi^2$.
:::

::: answer chk:lhaa-quotients
1. $\mu_G$ là độ đo Lebesgue, và $\mu_H$ là số phần tử. Vậy $\lambda$ là độ đo Lebesgue trên hình vuông $[0, 1)^2$, và công thức nói rằng $\int_{\mathbb{R}^2} f \, dx = \int_{[0,1)^2} \sum_{k \in \mathbb{Z}^2} f(x + k) \, dx$.
2. $G/H$ là một nhóm Lie theo @cor:gsub-quotient-group. Một phần tử $g$ tác động lên nó như phép nhân trái với $gH$. Vậy độ đo Haar trái của $G/H$ là $G$-bất biến, và @thm:lhaa-quotient-measure cho $\Delta_G = \Delta_H$ trên $H$.
3. Không. Nếu hai điểm có các góc $s$ và $t$ thì $|p| = r|\cos\frac{s - t}{2}|$. Số này không phân phối đều trên $[0, r]$. Ví dụ, $|p| \le r/2$ có xác suất $\frac13$ chứ không phải $\frac12$.
:::

::: answer chk:lhaa-averaging
1. Tích phân hữu hạn vì hàm dưới dấu tích phân liên tục trên một tập compact có độ đo hữu hạn. Độ đo bất biến phải vì $G$ đơn modula.
2. Trung bình giao hoán với mọi phép quay, nên nó là $cI$ theo @ex:lhaa-trace. Nó có cùng vết với $B$. Vậy nó là $\frac13(\operatorname{tr} B)I$.
3. Không. Tâm là $0$, nên nếu đại số compact thì $\kappa$ xác định âm theo @thm:lhaa-compact-algebra. Nhưng với $v_2$ mà $[v_1, v_2] = v_2$, ta có $(\operatorname{ad} v_2)^2 = 0$, nên $\kappa(v_2, v_2) = 0$.
:::

::: answer chk:lhaa-random
1. Nó là $0$. Nhân từ bên phải với $\operatorname{diag}(-1, 1, \dots, 1)$. Phép nhân này đổi dấu của $g_{11}$ và không đổi dấu của $g_{12}$.
2. Bước “Bất biến”, với $n \ge 2$. Mật độ là hằng trên một hình lập phương và là $0$ ở ngoài, và $M \mapsto AM$ không bảo toàn hình lập phương.
3. Với $i \ne j$, trung bình của $g_{ii}g_{jj}$ là $0$, bằng cách đổi dấu hàng thứ $i$. Vậy trung bình là $n \cdot \frac1n = 1$.
:::

::: answer chk:lhaa-computing
1. Với $n$ lẻ, vì định thức là $(-1)^{n-1}$ với xác suất $1$.
2. $2 + 3 + \dots + n = \frac{n(n + 1)}{2} - 1$ số, so với $n^2$.
3. Các điểm với $|x| > 1$, và $x = 0$. Các điểm còn lại phân phối đều trong quả cầu, nên hướng của chúng phân phối đều trên $S^3$.
:::

## Bài tập

::: solution exr:lhaa-real-complex
Phép nhân với $c$ có định thức $c$ trên $\mathbb{R}$ và $|c|^2$ trên $\mathbb{C} = \mathbb{R}^2$. Vậy $\frac{dx}{|x|}$ và $\frac{dx \, dy}{x^2 + y^2}$ là các độ đo Haar theo @thm:cvar-change-of-variables.
:::

::: solution exr:lhaa-other-coordinates
Như trong @ex:lhaa-axb, các độ đo $da \, db/a^2$ và $da \, db/|a|$ là độ đo Haar trái và độ đo Haar phải với $a \ne 0$. Ở đây $b = as$. Với $a$ cố định, ta có $db = |a| \, ds$ theo nghĩa độ đo, nên $da \, db = |a| \, da \, ds$. Độ đo Haar trái là $\frac{da \, ds}{|a|}$, và độ đo Haar phải là $da \, ds$.
:::

::: solution exr:lhaa-gl
Theo thứ tự $x_{11}, x_{21}, x_{12}, x_{22}$ của các phần tử, ánh xạ $x \mapsto gx$ có ma trận $\begin{pmatrix} g & 0 \\ 0 & g \end{pmatrix}$. Theo thứ tự $x_{11}, x_{12}, x_{21}, x_{22}$, ánh xạ $x \mapsto xg$ có ma trận $\begin{pmatrix} g^{\mathsf{T}} & 0 \\ 0 & g^{\mathsf{T}} \end{pmatrix}$. Cả hai có định thức $(\det g)^2$. Nhân tử $|\det x|^{-2}$ được nhân với $|\det g|^{-2}$ trong cả hai trường hợp, nên độ đo bất biến.

Một ánh xạ tuyến tính phức có định thức $d$ thì có định thức thực $|d|^2$. Vậy $x \mapsto gx$ trên $\mathbb{C}^{n^2}$ có định thức thực $|\det g|^{2n}$, và độ đo Haar là $|\det x|^{-2n} \, dx$.
:::

::: solution exr:lhaa-traces
Cho $c = \cos\theta$, nên $\operatorname{tr} g = 1 + 2c$, với mật độ $(1 - c)/\pi$ của $\theta$. Trên $[0, \pi]$, trung bình của $c$, $c^2$ và $c^3$ với mật độ đều $1/\pi$ là $0$, $\frac12$ và $0$. Ta có $(1 + 2c)(1 - c) = 1 + c - 2c^2$ với trung bình $0$, và $(1 + 2c)^2(1 - c) = 1 + 3c - 4c^3$ với trung bình $1$. Số thứ hai khớp với @ex:lhaa-trace.
:::

::: solution exr:lhaa-triangular
$G$ là một tập mở trong không gian các ma trận tam giác trên. Cho $g \in G$ có đường chéo $s_1, \dots, s_n$. Ánh xạ $x \mapsto gx$ tác động lên cột $(x_{1j}, \dots, x_{jj})$ bởi khối $j \times j$ ở góc trên bên trái của $g$. Định thức của nó là $\prod_j s_1 \cdots s_j = \prod_i s_i^{n-i+1}$. Ánh xạ $x \mapsto xg$ tác động lên hàng $(x_{ii}, \dots, x_{in})$ bởi khối ở góc dưới bên phải, nên định thức của nó là $\prod_i s_i \cdots s_n = \prod_i s_i^i$. Tích $gx$ có đường chéo $s_it_i$. Vậy một độ đo Haar trái và một độ đo Haar phải là
$$ \prod_i t_i^{-(n-i+1)} \, dx \qquad \text{và} \qquad \prod_i t_i^{-i} \, dx . $$
Theo phần 2 của @prop:lhaa-modular, độ đo thứ hai là $\Delta_G^{-1}$ nhân với độ đo thứ nhất, sai khác một nhân tử bằng $1$ tại $e$. Vậy $\Delta_G(x) = \prod_i t_i^{2i-n-1}$. Với $n = 2$, đây là $t_2/t_1$.
:::

::: solution exr:lhaa-small-angle
Theo @eq:lhaa-angle, xác suất là $(t - \sin t)/\pi$. Vì $\sin t = t - t^3/6 + \cdots$, số này xấp xỉ $t^3/(6\pi)$. Trong quả cầu các vectơ quay, mật độ @eq:lhaa-so3-density gần $1$ khi $\theta$ nhỏ. Quả cầu bán kính $t$ có thể tích $\frac43\pi t^3$, và tổng khối lượng là $8\pi^2$. Thương là $t^3/(6\pi)$.

Để tìm trung vị, ta giải $t - \sin t = \frac{\pi}{2}$ và được $t \approx 2.30988$, tức là $132.35^\circ$.
:::

::: solution exr:lhaa-line-measure
Nhóm $M$ tác động bắc cầu lên các đường thẳng, và các đường thẳng với $\varphi$ và $p$ là các điểm của $M/H$, ở đó $H$ là nhóm đóng gồm các phép dời hình ánh xạ một đường thẳng cố định vào chính nó. Độ đo $dp \, d\varphi$ là một độ đo Radon bất biến theo @ex:lhaa-lines. Vậy theo @thm:lhaa-quotient-measure, mọi độ đo khác như vậy là một bội của nó.

Độ đo $|p| \, dp \, d\varphi$ không bất biến. Các đường thẳng với $|p| \le 1$ có độ đo $\pi$ đối với nó. Một phép tịnh tiến theo $v$ với $0 < |v| \le 1$ ánh xạ chúng đến các đường thẳng với $|p - s| \le 1$, ở đó $s = v_1\cos\varphi + v_2\sin\varphi$. Với $\varphi$ cố định, ta có $\int_{s-1}^{s+1} |p| \, dp = 1 + s^2$. Vậy độ đo sau phép tịnh tiến là $\int_0^\pi (1 + s^2) \, d\varphi > \pi$. Độ đo này ứng với một cách chọn ngẫu nhiên khác: chân đường vuông góc hạ từ $0$ là một điểm phân phối đều trong hình tròn.
:::

::: solution exr:lhaa-perfect
$\Delta_G$ là một đồng cấu đến một nhóm giao hoán. Vậy nó là $1$ trên mỗi hoán tử $xyx^{-1}y^{-1}$, và do đó trên nhóm mà chúng sinh ra.

Nếu $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$ thì mỗi $\operatorname{ad} X$ là một tổng của các ánh xạ $\operatorname{ad}[Y, Z] = \operatorname{ad} Y\operatorname{ad} Z - \operatorname{ad} Z\operatorname{ad} Y$, và các ánh xạ này có vết $0$. Vậy $\det\operatorname{Ad}(\exp X) = e^{\operatorname{tr}\operatorname{ad} X} = 1$. Các phần tử $\exp X$ sinh ra nhóm liên thông $G$, và $\Delta_G = 1$.
:::

::: solution exr:lhaa-unique-product
Cho $\langle\ ,\ \rangle$ và $\langle\ ,\ \rangle'$ là các tích vô hướng bất biến. Có một ánh xạ $S$ của $\mathfrak{g}$, đối xứng đối với tích thứ nhất, với $\langle X, Y \rangle' = \langle SX, Y \rangle$. Với mọi $X, Y, Z$
$$ \langle S[X, Y], Z \rangle = \langle [X, Y], Z \rangle' = -\langle Y, [X, Z] \rangle' = -\langle SY, [X, Z] \rangle = \langle [X, SY], Z \rangle . $$
Vậy $S$ giao hoán với mọi $\operatorname{ad} X$. $S$ có một trị riêng thực $c$, và không gian riêng của nó là một iđêan khác $0$. Vậy nó là $\mathfrak{g}$, và $\langle X, Y \rangle' = c\langle X, Y \rangle$.

Trên $\mathfrak{su}(2) \cong \mathbb{R}^3$ với tích có hướng, một iđêan chứa $X \ne 0$ thì chứa mọi vectơ trực giao với $X$, và khi đó chứa mọi vectơ. Vậy phần thứ nhất áp dụng được. Cả $-\kappa$ và $-\operatorname{tr}(XY) = \operatorname{tr}(XY^*)$ là các tích vô hướng bất biến. Cho $X = \frac12\operatorname{diag}(i, -i)$. Các trị riêng của $\operatorname{ad} X$ là $0$ và $\pm i$, nên $\kappa(X, X) = -2$. Hơn nữa $\operatorname{tr} X^2 = -\frac12$. Vậy $-\kappa(X, Y) = -4\operatorname{tr}(XY)$.
:::

::: solution exr:lhaa-su2-mass
Ta lấy cơ sở $i, j, k$ của các quaternion thuần ảo. Nó trực chuẩn trong $\mathbb{R}^4$, và phép nhân trái bảo toàn độ dài, nên $|\omega|$ là độ đo mặt $\sigma$. Với một vectơ đơn vị $\mathbf{n}$, ta có $\exp(t\mathbf{n}) = \cos t + \sin t \, \mathbf{n}$. Vậy $\exp$ là đơn ánh trên quả cầu $|X| < \pi$, và ảnh của nó là $S^3$ bỏ đi điểm $-1$. Vì $[X, Y] = XY - YX = 2X \times Y$, các trị riêng của $\operatorname{ad} X$ với $|X| = t$ là $0$ và $\pm 2it$. Vậy $j(X) = (\sin t/t)^2$, và tổng khối lượng là
$$ \int_0^\pi 4\pi t^2 \, \frac{\sin^2 t}{t^2} \, dt = 4\pi \cdot \frac{\pi}{2} = 2\pi^2 . $$
Đồng cấu $\rho$ ánh xạ $\exp(t\mathbf{n})$ đến phép xoay góc $2t$ quanh $\mathbf{n}$. Vậy $d\rho$ nhân đôi mỗi vectơ và nhân thể tích với $8$, và $\rho$ nhận mỗi giá trị hai lần. Điều này cho $\frac12 \cdot 8 \cdot 2\pi^2 = 8\pi^2$.
:::

::: solution exr:lhaa-first-coordinate
Ta lập luận như trong @ex:lhaa-angle. Cho $u_1 = \cos\psi$ với $0 < \psi < \pi$. Các điểm với $\psi$ cố định tạo thành một mặt cầu có số chiều $n - 2$ và bán kính $\sin\psi$. Vậy mật độ của $\psi$ là một bội của $\sin^{n-2}\psi$. Với $x = \cos\psi$ và $|dx| = \sin\psi \, d\psi$, mật độ của $u_1$ là một bội của $(1 - x^2)^{(n-3)/2}$ trên $(-1, 1)$. Tổng khối lượng phải là $1$, nên ta được
$$ n = 2 \colon \; \frac{1}{\pi\sqrt{1 - x^2}} , \qquad n = 3 \colon \; \frac12 , \qquad n = 4 \colon \; \frac2\pi\sqrt{1 - x^2} . $$
Chỉ với $n = 3$ thì $u_1$ phân phối đều. Điều này khớp với $\cos\beta$ trong @ex:lhaa-euler.
:::

::: solution exr:lhaa-fixed-point
Chọn $x_0 \in C$, và cho $p = \int_G gx_0 \, dg \in \mathbb{R}^N$.

*$p$ nằm trong $C$.* Nếu không, cho $c$ là điểm của $C$ gần $p$ nhất, và cho $\ell(x) = \langle x - c, p - c \rangle$. Khi đó $\ell \le 0$ trên $C$ vì $C$ lồi, và $\ell(p) > 0$. Nhưng $\ell(p) = \int_G \ell(gx_0) \, dg \le 0$, mâu thuẫn.

*$p$ cố định.* Cho $h \in G$. Ta mở rộng $x \mapsto hx$ thành một ánh xạ affine. Chọn các điểm độc lập affine $c_0, \dots, c_k$ trong $C$ có cùng bao affine $E$ với $C$, và cho $T$ là ánh xạ affine trên $E$ với $Tc_i = hc_i$. Một điểm $x \in C$ là $\sum_i s_ic_i$ với $\sum_i s_i = 1$. Ta chuyển các số hạng với $s_i < 0$ sang vế của $x$ và chia cho tổng của các số ở một vế. Khi đó hai tổ hợp của các điểm của $C$ với các hệ số $\ge 0$ và có tổng $1$ bằng nhau. Ánh xạ $h$ tôn trọng các tổ hợp như vậy, bằng quy nạp theo số điểm. Vậy $hx = \sum_i s_i \, hc_i = Tx$. Bây giờ
$$ hp = Tp = \int_G T(gx_0) \, dg = \int_G hgx_0 \, dg = p . $$

*Định lý.* $G$ tác động tuyến tính lên không gian các dạng đối xứng (hoặc Hermite) $B$ trên $V$ bởi $(gB)(v, w) = B(\rho(g)^{-1}v, \rho(g)^{-1}w)$. Cho $B_0$ là một tích vô hướng, và cho $C$ là bao đóng của tập mọi tổng $\sum_i s_i \, g_iB_0$ với $s_i \ge 0$ và $\sum_i s_i = 1$. Nó lồi, và $G$ bảo toàn nó. Quỹ đạo của $B_0$ compact, nên $C$ bị chặn và do đó compact. Cố định một chuẩn trên $V$. Hàm liên tục $(gB_0)(v, v)$ trên tập compact gồm mọi $g \in G$ và $|v| = 1$ có giá trị nhỏ nhất $m > 0$. Vậy $B(v, v) \ge m$ với mọi $B \in C$ và $|v| = 1$. Một điểm bất động trong $C$ là một tích vô hướng bất biến.
:::

::: solution exr:lhaa-spheres
$S^0 = \{1, -1\}$, $S^1$ và $S^3 = SU(2)$ là các nhóm Lie. Cho $G$ là một nhóm Lie vi phôi với $S^n$ với $n \ge 2$. Nó compact và liên thông.

1. Cho $\alpha$ là một dạng tuyến tính trên $\mathfrak{g}$ bằng $0$ trên mọi móc. Xem như một $1$-dạng bất biến trái, nó đóng theo @eq:lgp-maurer-cartan, công thức nói rằng $d\alpha(X, Y) = -\alpha([X, Y])$. Vì $H^1(S^n) = 0$ (@thm:drc-spheres), $\alpha = df$ với một hàm $f$. Tại một điểm cực đại của $f$, dạng $\alpha$ là $0$, và vì nó bất biến trái, $\alpha = 0$. Vậy $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$.
2. Lấy một tích vô hướng bất biến dưới $\operatorname{Ad}(G)$, và cho $\varphi(X, Y, Z) = \langle [X, Y], Z \rangle$. Nó đổi dấu nếu ta đổi chỗ $X$ và $Y$. Theo @eq:lhaa-invariant, $\varphi(X, Y, Z) = -\langle Y, [X, Z] \rangle = -\varphi(X, Z, Y)$. Vậy $\varphi$ thay phiên. Nó khác $0$, vì một $[X, Y]$ nào đó khác $0$, và ta có thể lấy $Z = [X, Y]$. Ta cũng viết $\varphi$ cho $3$-dạng bất biến trái có giá trị này tại $e$. Theo chứng minh của @prop:lhaa-modular, $R_g^*\varphi$ là dạng bất biến trái có giá trị $\varphi(\operatorname{Ad}(g^{-1})X, \operatorname{Ad}(g^{-1})Y, \operatorname{Ad}(g^{-1})Z)$ tại $e$. Đây là $\varphi(X, Y, Z)$, vì $\operatorname{Ad}(g^{-1})$ bảo toàn móc và tích vô hướng.
3. Cho $\omega$ là một $k$-dạng bất biến từ cả hai phía, và $\iota(g) = g^{-1}$. Vì $\iota \circ L_g = R_{g^{-1}} \circ \iota$ và $\iota \circ R_g = L_{g^{-1}} \circ \iota$, dạng $\iota^*\omega$ cũng bất biến từ cả hai phía. Vi phân của $\iota$ tại $e$ là $-1$. Vậy $\iota^*\omega = (-1)^k\omega$ tại $e$, và do đó tại mọi điểm. Dạng $d\omega$ là một $(k + 1)$-dạng bất biến từ cả hai phía. Vậy $(-1)^{k+1}d\omega = \iota^*d\omega = d\iota^*\omega = (-1)^kd\omega$, và $d\omega = 0$.
4. Giả sử rằng $\varphi = d\eta$. Cho $\bar\eta = \int_G\int_G L_g^*R_h^*\eta \, dg \, dh$, với tích phân lấy theo các giá trị tại mỗi điểm. Biểu thức dưới dấu tích phân trơn và $G$ compact, nên ta có thể lấy đạo hàm dưới dấu tích phân. Ta được $d\bar\eta = \int_G\int_G L_g^*R_h^*\varphi \, dg \, dh = \varphi$. Dạng $\bar\eta$ bất biến từ cả hai phía, vì $dg$ và $dh$ bất biến như vậy. Theo bước 3, nó đóng, nên $\varphi = 0$, mâu thuẫn.

Vậy $\varphi$ là một dạng đóng nhưng không khớp, và $H^3(S^n) \ne 0$. Theo @thm:drc-spheres, $n = 3$.
:::

::: solution exr:lhaa-finite-quotient
Theo @thm:lhaa-quotient-measure, $\Delta_G = \Delta_H = 1$ trên $H$. Vậy $\delta(gH) = \Delta_G(g)$ là một hàm liên tục trên $G/H$. Cho $\nu(B) = \lambda(\delta^{-1}(B))$ với các tập Borel $B \subseteq (0, \infty)$. Đây là một độ đo hữu hạn và khác $0$. Vì $\delta(g \cdot xH) = \Delta_G(g)\delta(xH)$ và $\lambda$ bất biến, $\nu(\Delta_G(g)B) = \nu(B)$ với mọi $g \in G$.

Giả sử rằng $\Delta_G$ không phải là $1$ tại mọi điểm. Khi đó có một $g$ với $c = \Delta_G(g) > 1$. Các khoảng $[c^k, c^{k+1})$ với $k \in \mathbb{Z}$ rời nhau, phủ $(0, \infty)$ và có cùng độ đo đối với $\nu$. Vậy $\nu$ có tổng khối lượng $0$ hoặc $\infty$, mâu thuẫn.

Một nhóm con rời rạc $\Gamma$ đóng và đơn modula. Nhóm $G$ các ánh xạ $ax + b$ không đơn modula. Vậy không có nhóm con rời rạc $\Gamma$ nào mà $G/\Gamma$ có một độ đo bất biến với tổng khối lượng hữu hạn khác $0$.
:::

::: solution exr:lhaa-crofton
1\. Cho $u(\varphi) = (\cos\varphi, \sin\varphi)$ và $h_\varphi(s) = c(s) \cdot u(\varphi)$. Khi đó $n(p, \varphi)$ là số các $s$ với $h_\varphi(s) = p$. Cắt $[0, L]$ thành $2^m$ khoảng rời nhau $I_1, \dots, I_{2^m}$ có độ dài $L/2^m$, mỗi khoảng là một nửa của một khoảng ở bước trước. Cho $N_m(p, \varphi)$ là số các $j$ với $p \in h_\varphi(I_j)$. Các số $N_m$ tăng đến $n$, vì các nghiệm $s$ khác nhau nằm trong các khoảng khác nhau nếu $m$ lớn.

Tập các $(p, \varphi)$ với $p \in h_\varphi(I_j)$ là ảnh của $I_j \times [0, \pi)$ qua một ánh xạ liên tục. $I_j \times [0, \pi)$ là một hợp đếm được của các tập compact, nên ảnh là một tập Borel. Do đó $N_m$ và $n$ là các hàm Borel. Với $\varphi$ cố định và $h = h_\varphi$, tập $h(I_j)$ là một khoảng, và độ dài $l_j$ của nó thỏa mãn
$$ |h(b_j) - h(a_j)| \le l_j \le \int_{I_j} |h'(s)| \, ds , $$
ở đó $a_j$ và $b_j$ là các đầu mút của $I_j$. Theo định lý giá trị trung bình, vế trái là $|h'(\xi_j)|(b_j - a_j)$ với $\xi_j$ giữa $a_j$ và $b_j$. Vậy tổng theo $j$ của các vế trái là một tổng Riemann của $|h'|$, và nó tiến đến $\int_0^L |h'| \, ds$. Theo định lý hội tụ đơn điệu
$$ \int_{\mathbb{R}} n(p, \varphi) \, dp = \lim_m \sum_j l_j = \int_0^L |c'(s) \cdot u(\varphi)| \, ds . $$
Cho $c'(s) = u(\psi)$. Khi đó $c'(s) \cdot u(\varphi) = \cos(\varphi - \psi)$, và $\int_0^\pi |\cos(\varphi - \psi)| \, d\varphi = 2$. Vậy @thm:fub-tonelli cho
$$ \int_0^\pi\int_{\mathbb{R}} n(p, \varphi) \, dp \, d\varphi = \int_0^L\int_0^\pi |c'(s) \cdot u(\varphi)| \, d\varphi \, ds = 2L . $$

2\. Cố định $\varphi$. Các giá trị $x \cdot u(\varphi)$ với $x \in B$ tạo thành một đoạn $[p_1, p_2]$, và các giá trị ứng với $x$ là điểm trong tạo thành khoảng mở $(p_1, p_2)$. Vậy với hầu hết các đường thẳng gặp $B$, đường thẳng $\ell$ chứa một điểm $x$ là điểm trong. Khi đó $\ell \cap B$ là một đoạn thẳng có $x$ ở phần trong của nó. Mọi điểm của đoạn thẳng trừ hai đầu mút là các điểm trong của $B$, vì $B$ chứa tập lồi sinh bởi đầu mút và một hình tròn quanh $x$. Vậy $\ell$ gặp biên tại đúng hai điểm. Đường cong đi qua mỗi điểm biên một lần, trừ điểm $c(0) = c(L)$. Các đường thẳng qua $c(0)$ có độ đo không, vì có một $p$ cho mỗi $\varphi$. Vậy $n = 2$ với hầu hết các đường thẳng gặp $B$. Các đường thẳng không gặp $B$ có $n = 0$. Theo bước 1, độ đo của các đường thẳng gặp $B$ là $\frac12 \cdot 2L = L$.

3\. Mỗi đường thẳng gặp $B_1$ thì gặp $B_2$. Vậy $L_1 \le L_2$ theo bước 2.
:::

::: solution exr:lhaa-unitary-moments
Các trung bình không thay đổi nếu ta nhân $u$ từ bên trái hoặc từ bên phải với một ma trận unita cố định. Với các ma trận hoán vị, điều này nghĩa là ta có thể hoán vị các hàng và các cột.

1. Nhân với $e^{it}I$. Trung bình của $u_{ij}$ được nhân với $e^{it}$ với mọi $t$, nên nó là $0$. Nhân từ bên trái với $\operatorname{diag}(e^{it_1}, \dots, e^{it_n})$. Trung bình của $u_{ij}\overline{u_{kl}}$ được nhân với $e^{i(t_i - t_k)}$, nên nó là $0$ với $i \ne k$. Từ bên phải, ta được điều tương tự với $j \ne l$. Các trung bình của $|u_{ij}|^2$ đều bằng nhau, và tổng theo $j$ là $1$. Vậy trung bình của $u_{ij}\overline{u_{kl}}$ là $\frac1n$ với $(i, j) = (k, l)$ và là $0$ trong các trường hợp khác.
2. Cho $a$ và $b$ là trung bình của $|u_{11}|^4$ và, với $n \ge 2$, của $|u_{11}|^2|u_{12}|^2$. Xoay hai cột đầu tiên một góc $45^\circ$ thay $u_{11}$ bằng $(x + y)/\sqrt2$ với $x = u_{11}$, $y = u_{12}$. Vậy $4a$ là trung bình của
$$ |x + y|^4 = |x|^4 + |y|^4 + 2|x|^2|y|^2 + 4(\operatorname{Re} x\bar y)^2 + 4(|x|^2 + |y|^2)\operatorname{Re} x\bar y . $$
Ta có thể nhân $x$ với $e^{it}$ mà không làm thay đổi các trung bình. Vậy số hạng cuối có trung bình $0$, và $4(\operatorname{Re} x\bar y)^2 = 2|x|^2|y|^2 + 2\operatorname{Re}(x^2\bar y^2)$ có trung bình $2b$. Ta được $4a = 2a + 4b$, tức là $a = 2b$. Trung bình của $|u_{11}|^2\sum_j |u_{1j}|^2 = |u_{11}|^2$ là $a + (n - 1)b = \frac1n$. Vậy $b = \frac{1}{n(n + 1)}$ và $a = \frac{2}{n(n + 1)}$. Với $n = 1$, công thức thứ hai cho $a = 1$, và điều này đúng.
3. Cùng các bước đó, với các hàng và các cột đổi chỗ, cho thấy rằng trung bình của $|u_{11}|^2|u_{21}|^2$ cũng là $b$. Cho $e$ là trung bình của $|u_{11}|^2|u_{22}|^2$. Trung bình của $|u_{11}|^2\sum_j |u_{2j}|^2 = |u_{11}|^2$ là $b + (n - 1)e = \frac1n$. Vậy $e = \frac{1}{n^2 - 1}$. Hai hàng đầu tiên trực giao, nên $\sum_j u_{1j}\overline{u_{2j}} = 0$. Ta nhân đẳng thức này với $u_{22}\overline{u_{12}}$ và lấy trung bình. Số hạng với $j = 2$ cho $b$. Mỗi số hạng trong $n - 1$ số hạng còn lại cho cùng trung bình $f$ với số hạng $j = 1$, và số hạng đó là tích đang xét. Vậy $b + (n - 1)f = 0$ và $f = -\frac{1}{n(n^2 - 1)}$.
:::

::: solution exr:lhaa-two-laws
Gói mã `examples/G12/haar` có các hàm `AxisAngle` cho phân phối thứ nhất, `RandomRotation` cho phân phối thứ hai, `Turn` cho phép xoay $h$, và `Times` cùng `Angle`. Với hạt giống $1$, phép kiểm thử `TestTwoLaws` tìm được các góc trung bình sau:

| phân phối | góc trung bình của $g$ | góc trung bình của $hg$ |
| --- | --- | --- |
| trục đều và góc đều | $89.92^\circ$ | $114.15^\circ$ |
| độ đo Haar | $126.34^\circ$ | $126.57^\circ$ |

Các sai số chuẩn nằm giữa $0.11^\circ$ và $0.17^\circ$. Vậy phân phối thứ nhất không bất biến. Với phân phối thứ hai, cả hai trung bình khớp với $126.48^\circ$ trong phạm vi $1.3$ sai số chuẩn.
:::

::: solution exr:lhaa-lean
Thư viện có phép đổi biến $x \to cx$ cho các tích phân trên $(0, \infty)$. Ta áp dụng nó cho $f(x)/x$ và dùng $\frac{1}{cx} = \frac1c \cdot \frac1x$.

```lean
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open MeasureTheory Set

example (f : ℝ → ℝ) {c : ℝ} (hc : 0 < c) :
    ∫ x in Ioi 0, f (c * x) * x⁻¹ = ∫ x in Ioi 0, f x * x⁻¹ := by
  have h := integral_comp_mul_left_Ioi (fun x => f x * x⁻¹) 0 hc
  have e : ∀ x, f (c * x) * (c * x)⁻¹ = c⁻¹ * (f (c * x) * x⁻¹) := by
    intro x
    rw [mul_inv]
    ring
  simp only [e, integral_const_mul, mul_zero, smul_eq_mul] at h
  exact mul_left_cancel₀ (inv_ne_zero hc.ne') h
```
:::
