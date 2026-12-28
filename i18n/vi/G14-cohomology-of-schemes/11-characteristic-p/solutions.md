---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/11-characteristic-p/solutions.md
source_hash: "0c0d3fd8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dgen-opening

1. Chỉ có $z^4\,dz = d(2z^5)$. Hai dạng còn lại chứa $z^5\,dz$ và $z^2\,dz$, với các số mũ $\equiv 2$ modulo $3$.
2. Một cơ sở là $1, z, \dots, z^{p-1}$. Với các dạng, ta dùng $dz, z\,dz, \dots, z^{p-1}\,dz$. Vì $d(z^m) = m \cdot z^{m-1}\,dz$, ma trận có các phần tử $1, 2, \dots, p - 1$ ở phía trên đường chéo và các số $0$ ở những chỗ còn lại. Hạng của nó là $p - 1$.
3. Hạt nhân là $k[z^p, z^{-p}]$. Đối hạt nhân là tự do trên vành này với cơ sở $[z^{p-1}\,dz]$. Lớp của $\frac{dz}{z} = z^{-p} \cdot z^{p-1}\,dz$ cũng là một cơ sở.
:::

::: answer chk:dgen-cartier

1. Với $p = 5$, chỉ $z^4\,dz$ có đóng góp, và kết quả là $dz'$. Với $p = 3$, chỉ $6z^2\,dz = 0$ có đóng góp, và kết quả là $0$.
2. Ta có $d(u^{-1}\,du) = -u^{-2}\,du \wedge du = 0$. Ta cũng có $\frac{du}{u} = u^{-p} \cdot u^{p-1}\,du$, nên @eq:dgen-cartier-rules cho ta $C\bigl(\frac{du}{u}\bigr) = u'^{-1}\,du'$.
3. Ở đây $f^{(p-1)/2} = x^3 - x$ không có hạng tử $x^2$, nên $c = 0$. Mọi $x \in \mathbb{F}_3$ đều là nghiệm của $f$. Điều này cho ta ba điểm với $y = 0$ và điểm $O$, và $4 \equiv 1$ modulo $3$.
4. Ở bước 4, để có các tọa độ étale. Ta cũng dùng việc $\Omega^i_{B/k} = B \otimes_A \Omega^i_{A/k}$ là tự do. Các bước 1 và 2 dùng được cho mọi lược đồ trên $k$.
:::

::: answer chk:dgen-deligne-illusie

1. Ở đây $P(1, 2) = 1 \cdot 2 + 1 \cdot 4 = 6 = 0$. Vậy tổng là $(3, 3 - 0) = (0, 0)$, và tích là $(2,\ 1 \cdot 2 + 8 \cdot 1) = (2, 1)$. Các cặp $(1, 1)$, $(2, 2)$, $(2, 1)$ là $4$, $5$, $2$ modulo $9$. Thật vậy, $4 + 5 = 9$ và $4 \cdot 5 = 20 \equiv 2$.
2. Ta có $p\tilde{v} = p\tilde{w}$ khi và chỉ khi $\tilde{v} - \tilde{w} \in p\tilde{\mathcal{O}}$. Vậy ta chỉ biết thương này modulo $p$.
3. Ở đây $u_2(z) = z$, nên $f_2(dz') = z^{p-1}\,dz + dz$. Từ $G_2(z^2) = (z^p + pz)^2 = z^{2p} + 2p\,z^{p+1}$, ta được $u_2(z^2) = 2z^{p+1}$.
4. Ở bước 2, ta chia cho $i!$, nên $\Phi^i$ tồn tại với $i < p$. Ở bước 4, tổng của các $\Phi^i$ này phải bao gồm mọi $i$ với $\Omega^i_{X'} \neq 0$.
:::

::: answer chk:dgen-degeneration

1. Sau khi thu nhỏ, các số chiều trong @eq:dgen-constant là như nhau với mọi điểm $s$ và với $X$. Nếu công thức tổng đúng cho một thớ thì nó đúng cho $X$.
2. Tất cả các số này đều bằng $0$. Với $i = 2$ và $\Omega^2_X = \omega_X \cong \mathcal{O}_X$, định lý cho ta $h^j(X, \mathcal{L}) = 0$ với $j > 0$. Dạng đối ngẫu với $i = 0$ và $j = 1 < 2$ cho ta $h^1(X, \mathcal{L}^{-1}) = 0$.
3. Ta có $\Omega^1 = \mathcal{O}(-2)$. Với $\mathcal{M} = \mathcal{O}(1)$, hai vế là $2 \leq p + 1$ khi $m = 0$, $0 \leq p - 1$ khi $m = 1$, và $0 \leq 0$ khi $m = 2$. Với $\mathcal{M} = \mathcal{O}(-1)$, chúng là $0 \leq 0$, rồi $0 \leq p - 1$, và $2 \leq p + 1$ khi $m = 2$.
4. Vế phải của @eq:dgen-power chứa các nhóm $H^0(X, \Omega^m_X \otimes \mathcal{M}^p)$. Với $m \leq n$, các nhóm này khác $0$ với các lũy thừa lớn của $\mathcal{L}$, nên ta không kết luận được gì.
:::

## Bài tập

::: solution exr:dgen-closed-forms

1. Các số mũ $11$ và $5$ là $\equiv 2$ modulo $3$, và $z^3\,dz = d(z^4)$ vì $4 = 1$ trong $k$. Vậy $\omega = (z^{11} + 2z^5)\,dz + d(z^4)$ và $C(\omega) = (z'^3 + 2z')\,dz'$.
2. Ta có $d\omega = 3x^2y^2\,dy \wedge dx + 3x^2y^2\,dx \wedge dy = 0$. Theo @eq:dgen-cartier-rules, $C(y^3 \cdot x^2\,dx) = y'\,dx'$ và $C(x^3 \cdot y^2\,dy) = x'\,dy'$. Vậy $C(\omega) = y'\,dx' + x'\,dy' = d(x'y') \neq 0$, và $\omega$ không khớp. Với $h = xy$, ta được $h^2\,dh = x^2y^2(y\,dx + x\,dy) = \omega$. Điều này phù hợp với quy tắc $C(h^2\,dh) = dh'$.
:::

::: solution exr:dgen-witt-sum

1. Với $p = 2$, ta có $P(a, c) = ac$. Vậy $(1, 1) + (1, 0) = (0,\ 1 + 0 - 1) = (0, 0)$, và $(1, 1) = -1$ là số $3$.
2. Ta có $x^2 = (\alpha^2, 0)$ và $P(\alpha^2, \alpha) = \alpha^3 = 1$. Vậy $x^2 + x = (\alpha^2 + \alpha, -1) = (1, 1)$, và $x^2 + x + 1 = (1, 1) + (1, 0) = 0$ theo phần 1. Trong $W_2(\mathbb{F}_4)$, ta có $4 = 0$ theo @lem:dgen-witt. Vậy $T \mapsto x$ xác định một đồng cấu từ $(\mathbb{Z}/4)[T]/(T^2 + T + 1)$ đến $W_2(\mathbb{F}_4)$. Ảnh $S$ của nó chiếu lên toàn bộ $\mathbb{F}_4$. Với mỗi $a \in \mathbb{F}_4$, tập $S$ chứa một $(a, b)$ nào đó, do đó chứa $2(a, b) = (0, a^2)$. Đây là tất cả các cặp $(0, b)$, nên ánh xạ này là toàn ánh. Cả hai vành đều có $16$ phần tử, nên nó là song ánh.
:::

::: solution exr:dgen-twist

1. Các hệ số được thay bằng lũy thừa bậc $p$ của chúng, nên $X' : y^2 = x^3 + t^5x + 1$. Với $a \in \mathbb{F}_p$, ta có $a^p = a$. Khi đó các phương trình không thay đổi.
2. Các đạo hàm của $x^2 + xy + y^2 - tz^2$ theo $x$ và $y$ là $y$ và $x$. Nếu cả hai bằng $0$ tại một điểm thì $tz^2 = 0$, nên $z = 0$. Đây không phải là một điểm của $\mathbb{P}^2$, và $X$ là trơn. Cho $(x : y : z)$ là một điểm của $X(k)$. Ta có thể lấy các đa thức $x, y, z \in \mathbb{F}_2[t]$ không có nhân tử chung. Với $t = 0$, ta được $x(0)^2 + x(0)y(0) + y(0)^2 = 0$ trong $\mathbb{F}_2$. Điều này chỉ đúng khi $x(0) = y(0) = 0$. Vậy $t$ chia hết $x$ và $y$, và $t^2$ chia hết $tz^2$. Khi đó $t$ chia hết $z$, và đây là một mâu thuẫn. Phương trình của $X'$ là $x^2 + xy + y^2 = t^2z^2$, và $(t : 0 : 1)$ là một điểm của $X'(k)$.
:::

::: solution exr:dgen-cartier-map

1. Cả hai vế đều cộng tính theo $f$, và ở cả hai vế, các hệ số của $f$ chuyển thành chính chúng. Vậy ta có thể lấy $f = z^m$. Khi đó $D^{p-1}(z^m) = m(m - 1) \cdots (m - p + 2)\,z^{m-p+1}$. Tích này có $p - 1$ nhân tử liên tiếp. Nếu $m \not\equiv -1$ modulo $p$ thì một nhân tử chia hết cho $p$, và ta cũng có $C(z^m\,dz) = 0$. Nếu $m = pl + p - 1$ thì tích này là $(p - 1)! \equiv -1$ theo định lý Wilson. Vậy $-D^{p-1}(z^m) = z^{pl} = F^\ast(z'^l)$, và $C(z^m\,dz) = z'^l\,dz'$.
2. Đa thức này có bậc $8 < 9$, nên chỉ hệ số của $z^4$ có đóng góp. Các lũy thừa của $1 + z + z^2$ có các hệ số ở giữa là $1, 1, 3, 7, 19$. Vậy kết quả là $19\,dz' = 4\,dz'$.
3. Theo @eq:dgen-cartier-rules, $C(h^{p-1}\,dh) = dh' = g\,dz'$ với $F^\ast g = D(h)^p$. Thật vậy, với $h = \sum_m b_mz^m$, ta có $dh' = \sum_m mb_m^p\,z'^{m-1}\,dz'$, và $m = m^p$ trong $k$. Vậy $F^\ast g = \sum_m (mb_mz^{m-1})^p = D(h)^p$. Bây giờ ta dùng phần 1. Với $p = 2$, quy tắc tích cho ta $D(h\,D(h)) = D(h)^2 + h\,D^2(h)$. Ở đây $D^2(z^m) = m(m - 1)z^{m-2} = 0$, và $D(h)^2 = -D(h)^2$.
:::

::: solution exr:dgen-supersingular

1. Mọi số mũ trong $(x^3 + 1)^{(p-1)/2}$ đều chia hết cho $3$, và $p - 1 \equiv 1$ modulo $3$. Vậy $c = 0$. Vì $3$ và $p - 1$ không có nhân tử chung, $x \mapsto x^3$ là một song ánh của $\mathbb{F}_p$. Vậy với mỗi $y \in \mathbb{F}_p$, có đúng một $x$ với $x^3 = y^2 - 1$. Điều này cho ta $p$ điểm và điểm $O$.
2. Ta có $\frac{dx}{y} = \frac{y^4\,dx}{y^5} = y^{-5}(x^6 + 2x^3 + 1)\,dx$ và $d(y^{-5}) = 0$. Vậy ta lấy nguyên hàm của đa thức: $g = y^{-5}(3x^7 + 3x^4 + x)$. Thật vậy, $7 \cdot 3 = 21 = 1$ và $4 \cdot 3 = 12 = 2$ modulo $5$.
3. Đường cong $E$ có một phép nâng theo @exr:dgen-lift-affine, và $1 < p$. Vậy @thm:dgen-deligne-illusie áp dụng được. Ánh xạ $F^\ast$ trên các dạng bậc $1$ bằng $0$, vì $d(y^p) = 0$. Vậy trên đối đồng điều, nó là hợp thành
   $$ H^1_{\mathrm{dR}}(E'/k) \to H^1(E', \mathcal{O}_{E'}) \to H^1_{\mathrm{dR}}(E/k) . $$
   Ánh xạ thứ nhất là toàn ánh, vì dãy phổ của $E'$ suy biến. Ánh xạ thứ hai đến từ $\mathcal{O}_{E'} \to F_\ast\Omega^\bullet_E$. Đây là ánh xạ $\Phi^0$, tức là phép nhúng của một hạng tử trực tiếp trong @eq:dgen-sum-map, nên nó là đơn ánh. Vì $h^1(\mathcal{O}_{E'}) = 1$, ta được $\dim_k L = 1$.

   Hạt nhân của $H^1_{\mathrm{dR}}(E/k) \to H^1(E, \mathcal{O}_E)$ là $H^0(E, \Omega^1_E)$, có số chiều $1$. Vậy $L = H^0(E, \Omega^1_E)$ khi và chỉ khi hợp thành $H^1(E', \mathcal{O}) \to H^1(E, \mathcal{O})$ bằng $0$. Nó gửi cơ sở $[y'/x']$ đến $[(y/x)^p] = c \cdot [y/x]$ theo @prop:dgen-hasse.
:::

::: solution exr:dgen-hodge-twist

1. Khẳng định về các số Hodge là phần 3 của @lem:dgen-twist. Phức Čech toàn phần các dạng của $X'$ là phức của $X$, lấy tích tensor với $k$ dọc theo $c \mapsto c^p$. Phép toán này là khớp, nên nó không thay đổi các số chiều của đối đồng điều.
2. Đường cong $E'$ có phương trình $y^2 = f'(x)$, trong đó $f'$ có các hệ số là lũy thừa bậc $p$ của các hệ số của $f$. Ánh xạ $a \mapsto a^p$ là một đồng cấu, nên hệ số cần tìm là $c^p$.
3. Đặt $q = p^2$. Chứng minh của phần 3 của @prop:dgen-hasse dùng được cho $k$ với $q$ ở vị trí của $p$. Bậc của $f^{(q-1)/2}$ là $\frac{3}{2}(q - 1) < 2(q - 1)$. Vậy $\#E(k) \equiv 1 - a$, trong đó $a$ là hệ số của $x^{q-1}$ trong $f^{(q-1)/2}$. Vì $\frac{q-1}{2} = \frac{p-1}{2}(1 + p)$, đa thức này là tích của $\sum_l a_lx^l = f^{(p-1)/2}$ và lũy thừa bậc $p$ của nó $\sum_m a_m^px^{pm}$. Ta cần $l + pm = p^2 - 1$, nên $l \equiv -1$ modulo $p$. Từ $l \leq \frac{3}{2}(p - 1) < 2p - 1$, ta được $l = p - 1$ và $m = p - 1$. Vậy $a = c \cdot c^p$.

   Với $p = 5$ và $c = 2$, ta có $c^6 = 64 \equiv 4$ và $1 - 4 = -3 \equiv 2$. Ta cũng có $27 \equiv 2$ modulo $5$.
:::

::: solution exr:dgen-hasse-compute
Các hàm `Hasse` và `Points` của gói trong `examples/G14/cartier` cho ta các số này.

| $p$ | $3$ | $5$ | $7$ | $11$ | $13$ | $17$ | $19$ | $23$ |
|---|---|---|---|---|---|---|---|---|
| $c$ | $0$ | $2$ | $3$ | $9$ | $9$ | $0$ | $18$ | $19$ |
| $N$ | $4$ | $9$ | $5$ | $14$ | $18$ | $18$ | $21$ | $28$ |

| $p$ | $29$ | $37$ | $41$ | $43$ | $47$ | $53$ | $59$ | $61$ |
|---|---|---|---|---|---|---|---|---|
| $c$ | $23$ | $27$ | $7$ | $10$ | $35$ | $49$ | $56$ | $12$ |
| $N$ | $36$ | $48$ | $35$ | $34$ | $60$ | $58$ | $63$ | $50$ |

| $p$ | $67$ | $71$ | $73$ | $79$ | $83$ | $89$ | $97$ |
|---|---|---|---|---|---|---|---|
| $c$ | $12$ | $13$ | $2$ | $73$ | $77$ | $79$ | $1$ |
| $N$ | $56$ | $59$ | $72$ | $86$ | $90$ | $100$ | $97$ |

Vậy $c = 0$ với $p = 3$ và $p = 17$. Theo @thm:rrsf-weil-bound, $N$ nằm trong một khoảng có độ dài $4\sqrt{p}$. Với $p > 16$, độ dài này nhỏ hơn $p$, nên khoảng đó có nhiều nhất một số $\equiv 1 - c$ modulo $p$. Với $p = 97$, ta có $1 - c = 0$ và $|N - 98| \leq 19.7$, nên $N = 97$. Với $p = 31$, biệt thức $-16 \cdot 31$ bằng $0$, và đường cong không trơn.
:::

::: solution exr:dgen-lift-affine

1. Một điểm của $X$ có một lân cận mở afin với một vành trơn chuẩn $B = k[z_1, \dots, z_n]/(g_1, \dots, g_r)$. Nâng các hệ số của các $g_\nu$ lên $W_2(k)$, và gọi $\tilde{B}$ là thương của $W_2(k)[z_1, \dots, z_n]$ theo các đa thức mới. Định thức con Jacobi của @def:smo-smooth là khả nghịch modulo $p$. Vậy nó khả nghịch trong $\tilde{B}$, và $\tilde{B}$ trơn trên $W_2(k)$.

   Hai phép nâng của $U = \operatorname{Spec} B$ là afin (@cor:cech-reduced). Gọi $\tilde{B}_1$, $\tilde{B}_2$ là các vành của chúng. Đồng cấu $\tilde{B}_1 \to B = \tilde{B}_2/p\tilde{B}_2$ nâng được thành một đồng cấu $\psi : \tilde{B}_1 \to \tilde{B}_2$ trên $W_2(k)$. Lập luận là bước đầu tiên trong chứng minh của @lem:cohb-affine-deformation, với $W_2(k)$ là vành cơ sở. Modulo $p$, ánh xạ $\psi$ là ánh xạ đồng nhất của $B$. Theo @eq:dgen-divide, nó cũng là song ánh từ $p\tilde{B}_1$ đến $p\tilde{B}_2$. Vậy $\psi$ là song ánh.

   Theo @lem:smo-lifts, các ánh xạ $\tilde{B} \to \tilde{B}$ trên $W_2(k)$ là ánh xạ đồng nhất modulo $p$ chính là các ánh xạ $\tilde{y} \mapsto \tilde{y} + pD(y)$. Ở đây $D : B \to B$ là một phép suy dẫn trên $k$. Ánh xạ nghịch đảo là $1 - pD$.
2. Mọi $\psi$ là ánh xạ đồng nhất modulo $p$ và trên $p\mathcal{O}_X$. Vậy $\psi(1 + pD) = (1 + pD)\psi$. Ta tính $\psi_{\nu\rho}\psi_{\mu\nu}\psi_{\lambda\mu}$ trên bốn tập theo hai cách. Các kết quả là $\psi_{\lambda\rho}(1 + pD_{\lambda\mu\rho} + pD_{\mu\nu\rho})$ và $\psi_{\lambda\rho}(1 + pD_{\lambda\nu\rho} + pD_{\lambda\mu\nu})$. Vậy $D_{\mu\nu\rho} - D_{\lambda\nu\rho} + D_{\lambda\mu\rho} - D_{\lambda\mu\nu} = 0$, và $D$ là một đối chu trình. Theo phần 1, mọi cách chọn khác của các đẳng cấu là $\psi_{\lambda\mu}(1 + pE_{\lambda\mu})$. Cách chọn này cộng thêm $\check{d}E$ vào $D$. Mọi giao đều afin, vì $X$ là tách. Vậy $H^2(X, \mathcal{T}_X)$ là nhóm Čech (@thm:cech-compare).

   Nếu lớp này bằng $0$, ta chọn các đẳng cấu với $D = 0$. Khi đó các $A_\lambda$ dán lại thành một phép nâng của $X$. Ngược lại, cho $\tilde{\mathcal{O}}$ là một phép nâng. Theo phần 1, có các đẳng cấu $\theta_\lambda$ từ $A_\lambda$ đến $\tilde{\mathcal{O}}$ trên $U_\lambda$. Cách chọn $\psi_{\lambda\mu} = \theta_\mu^{-1}\theta_\lambda$ có $D = 0$.
3. Bó $\mathcal{T}_X$ là tựa mạch lạc. Vậy $H^2(X, \mathcal{T}_X) = 0$ với $X$ afin theo @thm:cech-affine, và với một đường cong theo @thm:shfc-vanishing.
:::

::: solution exr:dgen-product-curves

1. Gọi $\omega_1$, $\omega_2$ là các bó dạng trên hai đường cong. Bậc của $\omega_1 \otimes \mathcal{L}$ lớn hơn $2g_1 - 2$. Vậy $H^1(C_1, \omega_1 \otimes \mathcal{L}) = 0$ theo @cor:rrcv-vanishing, và tương tự $H^1(C_2, \omega_2 \otimes \mathcal{M}) = 0$. Ta có $\Omega^1_X = (\omega_1 \boxtimes \mathcal{O}) \oplus (\mathcal{O} \boxtimes \omega_2)$ và $\Omega^2_X = \omega_1 \boxtimes \omega_2$ (@prop:smo-sheaf-rules). Theo @thm:cech-kunneth,
   $$ H^2(X, \Omega^1_X \otimes \mathcal{N}) = H^1(\omega_1 \otimes \mathcal{L}) \otimes H^1(\mathcal{M}) \ \oplus\ H^1(\mathcal{L}) \otimes H^1(\omega_2 \otimes \mathcal{M}) = 0 . $$
   Mỗi hạng tử trực tiếp của $H^1(X, \Omega^2_X \otimes \mathcal{N})$ và của $H^2(X, \Omega^2_X \otimes \mathcal{N})$ có một nhân tử $H^1(\omega_1 \otimes \mathcal{L})$ hoặc $H^1(\omega_2 \otimes \mathcal{M})$, nên nó bằng $0$. Các nhóm khác với $i + j > 2$ bằng $0$ vì lý do số chiều.
2. Lấy $\mathcal{M} = \omega_2$. Bậc của nó là $2g_2 - 2 > 0$, và $H^1(C_2, \omega_2) \neq 0$ theo phần 2 của @cor:rrcv-vanishing. Theo phần 1 của cùng hệ quả đó, $h^0(\omega_1 \otimes \mathcal{L}) = g_1 - 1 + \deg\mathcal{L} \geq 1$. Vậy hạng tử trực tiếp $H^0(\omega_1 \otimes \mathcal{L}) \otimes H^1(\omega_2)$ của $H^1(X, \Omega^1_X \otimes \mathcal{N})$ khác $0$.

   Bó $\mathcal{N}$ là dồi dào. Để thấy điều này, lấy các phép nhúng đóng của $C_1$ và $C_2$ bởi các lũy thừa $\mathcal{L}^e$ và $\mathcal{M}^e$ vào các không gian xạ ảnh (@prop:rrcv-ample, @thm:lbd-ample). Phép nhúng Segre của tích của các không gian này cho thấy $\mathcal{N}^e$ là rất dồi dào. Vậy định lý triệt tiêu áp dụng được cho $\mathcal{N}$ với mọi $k$ có đặc số $0$, và cận của nó là chặt.
:::

::: solution exr:dgen-obstruction

1. Cho $\tilde{y}$ là một lát cắt của $A_\mu$, và cho $G_\lambda(\tilde{x}) = \tilde{x}^p + pu_\lambda(\tilde{x})$. Ánh xạ $\psi = \psi_{\lambda\mu}$ là ánh xạ đồng nhất trên $pA_\lambda = p\mathcal{O}_X = pA_\mu$. Vậy $\psi G_\lambda\psi^{-1}(\tilde{y}) = \tilde{y}^p + pu_\lambda(\psi^{-1}\tilde{y})$. Đây là một phép nâng Frobenius trên $A_\mu$, và theo @eq:dgen-divided, ánh xạ ứng với nó lại là $f_\lambda$. Phần 3 của @lem:dgen-frobenius-lift, áp dụng cho hai phép nâng $\psi G_\lambda\psi^{-1}$ và $G_\mu$, cho ta một ánh xạ tuyến tính $h_{\lambda\mu}$ với
   $$ p\,h_{\lambda\mu}(dy') = G_\mu(\tilde{y}) - \psi_{\lambda\mu}G_\lambda\psi_{\lambda\mu}^{-1}(\tilde{y}) , \qquad f_\mu - f_\lambda = d \circ h_{\lambda\mu} . $$
2. Ta liên hợp công thức thứ nhất với $\psi_{\mu\nu}$, điều này không thay đổi vế trái, rồi cộng thêm công thức cho $h_{\mu\nu}$. Trên $A_\nu$, ta được
   $$ p\,(h_{\lambda\mu} + h_{\mu\nu})(dy') = G_\nu(\tilde{y}) - \psi_{\lambda\nu}(1 + pD)G_\lambda(1 - pD)\psi_{\lambda\nu}^{-1}(\tilde{y}) , \qquad D = D_{\lambda\mu\nu} . $$
   Với $\tilde{x}$ trong $A_\lambda$, ta có $G_\lambda(pD(x)) = pD(x)^p$ và $D(x^p) = 0$. Vậy $(1 + pD)G_\lambda(1 - pD)(\tilde{x}) = G_\lambda(\tilde{x}) - pD(x)^p$. Do đó vế phải là $p\,h_{\lambda\nu}(dy') + pD(y)^p$.
3. Cho $\tilde{\mathcal{O}}$ là một phép nâng của $X$. Lấy $A_\lambda = \tilde{\mathcal{O}}|_{U_\lambda}$ và mọi $\psi_{\lambda\mu} = 1$. Khi đó $D = 0$, và $(f_\lambda, h_{\lambda\mu})$ là một phép chẻ.
4. Các dạng $\hat{f}_\lambda(\omega) - f_\lambda(\omega)$ là đóng và có lớp $0$. Vậy $\hat{f}_\lambda - f_\lambda$ là một ánh xạ tuyến tính từ $\Omega^1_{U'_\lambda}$ đến ảnh của $d : F_\ast\mathcal{O} \to F_\ast\Omega^1$. Trên tập afin $U'_\lambda$, môđun của $\Omega^1$ là xạ ảnh. Vậy có một ánh xạ tuyến tính $g_\lambda$ với $\hat{f}_\lambda - f_\lambda = d \circ g_\lambda$. Đặt $t_{\lambda\mu} = \hat{h}_{\lambda\mu} - h_{\lambda\mu} - g_\mu + g_\lambda$. Khi đó
   $$ d \circ t_{\lambda\mu} = (\hat{f}_\mu - \hat{f}_\lambda) - (f_\mu - f_\lambda) - (\hat{f}_\mu - f_\mu) + (\hat{f}_\lambda - f_\lambda) = 0 . $$
   Theo @thm:dgen-cartier với $i = 0$, hạt nhân của $d$ trên $F_\ast\mathcal{O}_X$ là $\mathcal{O}_{X'}$, nhúng bởi $F^\ast$. Vậy $t_{\lambda\mu}$ là một lát cắt của $\mathcal{T}_{X'}$. Các phần $\hat{h}$ và $g$ triệt tiêu trong $t_{\lambda\mu} + t_{\mu\nu} - t_{\lambda\nu}$, và theo phần 2, tổng này gửi $dy'$ đến $-D_{\lambda\mu\nu}(y)^p = -F^\ast\bigl(D_{\lambda\mu\nu}(y)'\bigr)$.

   Vì $k$ hoàn chỉnh, $W : X' \to X$ là một đẳng cấu các lược đồ. Vậy có các phép suy dẫn $E_{\lambda\mu}$ của $\mathcal{O}_X$ với $t_{\lambda\mu}(dy') = E_{\lambda\mu}(y)'$. Chúng tuyến tính trên $k$, vì $t_{\lambda\mu}(d(ay)') = a^pt_{\lambda\mu}(dy')$ với $a \in k$. Ta được $D = -\check{d}E$, và $X$ có một phép nâng theo @exr:dgen-lift-affine.

   Một phép chẻ với một phủ afin bất kỳ thu hẹp thành một phép chẻ với một phủ mịn hơn, với $\hat{h}_{\lambda\lambda} = 0$ và $\hat{h}_{\mu\lambda} = -\hat{h}_{\lambda\mu}$. Vậy ta có thể lấy một phủ có các phép nâng địa phương cùng với các phép nâng Frobenius của chúng.
:::

::: solution exr:dgen-lean
Quy tắc đạo hàm của một lũy thừa cho ta $d(f^p) = p \cdot f^{p-1}\,df$, và $p$ bằng $0$ trong $B$. Phát biểu thứ hai là quy tắc tích.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.CharP.Defs

open KaehlerDifferential

variable (k B : Type*) [CommRing k] [CommRing B] [Algebra k B]

theorem d_pow_char (p : ℕ) [CharP B p] (f : B) : D k B (f ^ p) = 0 := by
  rw [Derivation.leibniz_pow, ← Nat.cast_smul_eq_nsmul B, CharP.cast_eq_zero, zero_smul]

theorem d_pow_char_mul (p : ℕ) [CharP B p] (f g : B) :
    D k B (f ^ p * g) = f ^ p • D k B g := by
  rw [Derivation.leibniz, d_pow_char, smul_zero, add_zero]
```
:::
