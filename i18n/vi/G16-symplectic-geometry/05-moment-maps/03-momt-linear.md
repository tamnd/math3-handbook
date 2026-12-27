---
title: "Các tác động tuyến tính"
source: content/G16-symplectic-geometry/05-moment-maps/03-momt-linear.md
source_hash: "dcdb3278"
translator: agent
reviewed_by: ""
---

Một tác động symplectic tuyến tính có một ánh xạ mômen là hàm toàn phương, và có một công thức cho tất cả chúng. Ta tính nó cho nhóm unita, cho xuyến và cho không gian xạ ảnh.

::: proposition prop:momt-linear (Các tác động tuyến tính) {lean="none: Mathlib has no moment maps"}
Cho nhóm Lie ma trận $G \subseteq \operatorname{Sp}(2n)$ tác động lên $(\mathbb{R}^{2n}, \omega_0)$ bởi $g \cdot z = gz$. Khi đó
$$ \langle\mu(z), \xi\rangle = \tfrac12\omega_0(\xi z, z) , \qquad \xi \in \mathfrak{g} \subseteq \mathfrak{sp}(2n) , $$ {#eq:momt-linear}
là một ánh xạ mômen đẳng biến. Nó là ánh xạ mômen duy nhất với $\mu(0) = 0$.
:::

::: proof
Với các ma trận, $\xi_M(z) = \xi z$. Đạo hàm của $\mu_\xi$ tại $z$ theo hướng $v$ là $\frac12\omega_0(\xi v, z) + \frac12\omega_0(\xi z, v)$. Với $\xi \in \mathfrak{sp}(2n)$ ta có $\omega_0(\xi v, z) = -\omega_0(v, \xi z) = \omega_0(\xi z, v)$. Vậy đạo hàm là $\omega_0(\xi z, v)$, đúng như @eq:momt-moment-map đòi hỏi. Với $g \in G$
$$ \mu_\xi(gz) = \tfrac12\omega_0(\xi gz, gz) = \tfrac12\omega_0(g^{-1}\xi gz, z) = \mu_{\operatorname{Ad}_{g^{-1}}\xi}(z) . $$
Hai ánh xạ mômen trên $\mathbb{R}^{2n}$ sai khác nhau một hằng số.
:::

Nếu $G$ tác động bởi một đồng cấu $\rho \colon G \to \operatorname{Sp}(2n)$, thì cũng công thức này đúng với $d\rho_e(\xi)$ ở chỗ của $\xi$.

## Nhóm unita

Nhóm $U(n)$ nằm trong $\operatorname{Sp}(2n)$ (@prop:slin-unitary). Đại số Lie $\mathfrak{u}(n)$ của nó là không gian các ma trận với $\xi^* = -\xi$. Với một [[self-adjoint-operator|ma trận Hermite]] $A$ và $\xi \in \mathfrak{u}(n)$, số $\operatorname{tr}(A\xi)$ là thuần ảo. Ta cố định phép ghép cặp
$$ \langle A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(A\xi) . $$ {#eq:momt-pairing}
Nếu $\langle A, \xi\rangle = 0$ với $\xi = iA$, thì $\operatorname{tr}(A^2) = 0$ và $A = 0$. Cả hai không gian có số chiều thực $n^2$. Vậy phép ghép cặp đồng nhất $\mathfrak{u}(n)^*$ với không gian các ma trận Hermite cỡ $n \times n$. Ta giữ phép ghép cặp này trong cả chương. Một hệ số khác sẽ làm thay đổi các diện tích trong @sec:momt-unitary-orbits.

::: example ex:momt-unitary (Ma trận của một vectơ)
Theo @eq:slin-hermitian, $\omega_0(v, w)$ là trừ phần ảo của $\sum_j v_j\bar w_j$. Với $v = \xi z$ và $w = z$, tổng này là số ảo $z^*\xi z = \operatorname{tr}(zz^*\xi)$. Vậy $\frac12\omega_0(\xi z, z) = \frac{i}{2}\operatorname{tr}(zz^*\xi)$, và
$$ \mu(z) = zz^* , \qquad (zz^*)_{jk} = z_j\bar z_k , $$ {#eq:momt-unitary}
là ánh xạ mômen của $U(n)$ trên $\mathbb{C}^n$. Nếu $U(n)$ tác động lên các ma trận $Z$ cỡ $n \times k$ bởi $gZ$, hãy cộng trên $k$ cột: ánh xạ mômen là $ZZ^*$. Nhóm $U(k)$ tác động lên cũng các ma trận đó từ bên trái bởi $g \cdot Z = Zg^{-1}$, và trường của $\xi$ là $-Z\xi$. Vì $\operatorname{tr}(Z\xi Z^*) = \operatorname{tr}(Z^*Z\xi)$, ánh xạ mômen này là $-Z^*Z$. Dấu trừ đến từ $g^{-1}$.
:::

::: example ex:momt-torus (Xuyến và góc tọa độ)
Cho $t \in T^n$ tác động lên $\mathbb{C}^n$ bởi $(t \cdot z)_j = e^{-2\pi it_j}z_j$. Phần tử $\tau \in \mathbb{R}^n$ của đại số Lie tác động như ma trận chéo có các phần tử $-2\pi i\tau_j$. Theo @eq:momt-unitary, $\mu_\tau(z) = \frac{i}{2}\sum_j(-2\pi i\tau_j)\lvert z_j\rvert^2$. Vậy
$$ \mu(z) = \bigl( \pi\lvert z_1\rvert^2, \dots, \pi\lvert z_n\rvert^2 \bigr) . $$ {#eq:momt-torus}
Mỗi thành phần là diện tích của một đĩa. Ảnh là góc tọa độ đóng gồm các điểm $a$ với mọi $a_j \ge 0$. Nghịch ảnh của $a$ là tập các $z$ với $\pi\lvert z_j\rvert^2 = a_j$ với mọi $j$. Nó là một quỹ đạo, và nó là một xuyến có số chiều bằng số các tọa độ $a_j$ khác $0$.
:::

@fig:momt-orthant cho thấy trường hợp $n = 2$. Mặt xuyến trên một điểm bên trong trở thành một đường tròn khi điểm đó đến một cạnh, và nó trở thành một điểm tại đỉnh.

::: figure fig:momt-orthant {fig=g16-momt-orthant width=0.9}
(a) Ảnh của $\mathbb{C}^2$ qua $\mu(z) = (\pi\lvert z_1\rvert^2, \pi\lvert z_2\rvert^2)$ với ba điểm: một điểm bên trong, một điểm trên một cạnh, và đỉnh. (b) Nghịch ảnh của ba điểm: một mặt xuyến, một đường tròn và một điểm duy nhất.
:::

::: example ex:momt-hopf (Ánh xạ Hopf)
Nhóm $SU(2)$ tác động lên $\mathbb{C}^2$. Đại số Lie của nó là phần của $\mathfrak{u}(2)$ có vết $0$. Một bội của $I$ ghép cặp với nó cho $0$, nên $\mathfrak{su}(2)^*$ là không gian các ma trận Hermite có vết $0$. Ánh xạ mômen là phần của $zz^*$ có vết $0$,
$$ zz^* - \tfrac12\lvert z\rvert^2I = \frac12\begin{pmatrix} \lvert z_1\rvert^2 - \lvert z_2\rvert^2 & 2z_1\bar z_2 \\ 2\bar z_1z_2 & \lvert z_2\rvert^2 - \lvert z_1\rvert^2 \end{pmatrix} . $$ {#eq:momt-hopf}
Các phần tử ở hàng thứ nhất là hai phần của ánh xạ Hopf $(2z_1\bar z_2, \lvert z_1\rvert^2 - \lvert z_2\rvert^2)$ của @prop:sie-hopf-map, sai khác hệ số $\frac12$. Vậy trên mặt cầu đơn vị $S^3$, ánh xạ mômen của $SU(2)$ là ánh xạ Hopf, sai khác hệ số này.
:::

## Không gian xạ ảnh

Dạng $\omega_{\mathrm{FS}}$ trên $\mathbb{C}P^n$ đến từ $\omega_0$ trên mặt cầu đơn vị của $\mathbb{C}^{n+1}$ (@prop:darb-fubini-study). Ánh xạ mômen cũng đến từ đó.

::: proposition prop:momt-projective (Nhóm unita trên không gian xạ ảnh) {lean="none: Mathlib has no Fubini-Study form"}
Nhóm $U(n + 1)$ tác động lên $(\mathbb{C}P^n, \omega_{\mathrm{FS}})$ với ánh xạ mômen đẳng biến
$$ \mu([z]) = \frac{zz^*}{\lvert z\rvert^2} . $$ {#eq:momt-projective}
:::

::: proof
Cho $\iota \colon S \to \mathbb{C}^{n+1}$ là phép bao hàm của mặt cầu đơn vị và $\pi \colon S \to \mathbb{C}P^n$ là phép chiếu, nên $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$. Các ánh xạ unita giữ nguyên $\omega_{\mathrm{FS}}$. Cho $\xi \in \mathfrak{u}(n + 1)$, $F(z) = \frac{i}{2}\operatorname{tr}(zz^*\xi)$ và $f([z]) = F(z)$ với $z \in S$. Hàm $f$ được xác định tốt và trơn, vì $F$ không thay đổi nếu ta nhân $z$ với $e^{it}$. Trường $z \mapsto \xi z$ tiếp xúc với $S$, và $d\pi$ đưa nó đến trường $\xi_{\mathbb{C}P^n}$. Theo @prop:momt-linear, $\omega_0(\xi z, \cdot) = dF$, nên
$$ \pi^*\bigl( \omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^n}, \cdot) \bigr) = \iota^*\bigl( \omega_0(\xi z, \cdot) \bigr) = d(F \circ \iota) = \pi^*df . $$
Các ánh xạ $d\pi$ là toàn ánh, nên $\omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^n}, \cdot) = df$. Ánh xạ $\mu$ đẳng biến vì $(gz)(gz)^* = g(zz^*)g^{-1}$, như trong @prop:momt-linear.
:::

::: example ex:momt-cpn-simplex (Đơn hình của không gian xạ ảnh)
Các ma trận chéo trong $U(n + 1)$ là một xuyến có số chiều $n + 1$, nhưng các phần tử $cI$ của nó tác động lên $\mathbb{C}P^n$ như ánh xạ đồng nhất. Ta lấy xuyến $T^n$ quay $n$ tọa độ cuối, $t \cdot [z_0 : z_1 : \dots : z_n] = [z_0 : e^{-2\pi it_1}z_1 : \dots : e^{-2\pi it_n}z_n]$. Như trong @ex:momt-torus, ánh xạ mômen của nó là
$$ \mu([z]) = \frac{\pi}{\lvert z\rvert^2}\bigl( \lvert z_1\rvert^2, \dots, \lvert z_n\rvert^2 \bigr) . $$ {#eq:momt-simplex}
Ảnh là đơn hình gồm các điểm $a$ với $a_j \ge 0$ và $a_1 + \dots + a_n \le \pi$. Với $n = 1$ nó là khoảng $[0, \pi]$, và độ dài của khoảng là diện tích $\pi$ của đường thẳng $\mathbb{C}P^1$, như trong @ex:momt-sphere.
:::

Với $n = 2$, ảnh là một tam giác (@fig:momt-simplex). Các đỉnh của nó là ảnh của ba điểm bất động $[1:0:0]$, $[0:1:0]$ và $[0:0:1]$. Các cạnh của nó là ảnh của ba đường thẳng mà trên đó một tọa độ bằng $0$. Diện tích của tam giác là $\frac{\pi^2}{2}$, và đây cũng là thể tích của $\mathbb{C}P^2$ (@exr:darb-volume-cpn).

::: figure fig:momt-simplex {fig=g16-momt-simplex width=0.6}
Ảnh của $\mathbb{C}P^2$ qua ánh xạ mômen của $T^2$. Trên một điểm bên trong có một mặt xuyến, trên một điểm của một cạnh mở có một đường tròn, và trên một đỉnh có một điểm bất động.
:::

::: check chk:momt-linear
1. Cho $S^1 = \mathbb{R}/\mathbb{Z}$ tác động lên $\mathbb{C}$ bởi $t \cdot z = e^{2\pi ikt}z$ với một số nguyên $k$. Ánh xạ mômen với $\mu(0) = 0$ là gì?
2. Những điểm nào của $\mathbb{C}P^2$ nằm trên trung điểm của cạnh $a_1 + a_2 = \pi$?
:::
