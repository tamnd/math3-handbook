---
title: "Các quỹ đạo đối phụ hợp"
source: content/G16-symplectic-geometry/05-moment-maps/04-momt-coadjoint.md
source_hash: "9e4e045a"
translator: agent
reviewed_by: ""
---

Một nhóm Lie $G$ tác động lên $\mathfrak{g}^*$ bởi $(g \cdot \eta)(\xi) = \eta(\operatorname{Ad}_{g^{-1}}\xi)$. Các quỹ đạo của tác động này là các đa tạp symplectic, và dạng của chúng không dùng gì ngoài móc của $\mathfrak{g}$. Trong mục này $G$ là một nhóm Lie bất kỳ có cơ sở đếm được, và nó không nhất thiết phải compact hay liên thông.

## Các quỹ đạo như là đa tạp

::: lemma lem:momt-orbit (Các quỹ đạo là các đa tạp con dìm) {lean="none: the proof needs the closed subgroup theorem, which Mathlib does not have"}
Cho $G$ tác động trơn lên một đa tạp $N$, và cho $y \in N$ có quỹ đạo $\mathcal{O}$ và nhóm con ổn định $G_y$. Khi đó $\mathcal{O}$ có đúng một cấu trúc trơn mà với nó $\pi \colon G \to \mathcal{O}$, $\pi(g) = g \cdot y$, là một phép ngập. Với cấu trúc này, $\mathcal{O}$ là một đa tạp con dìm của $N$ với
$$ T_y\mathcal{O} = \{ \xi_N(y) : \xi \in \mathfrak{g} \} \cong \mathfrak{g}/\mathfrak{g}_y , \qquad \mathfrak{g}_y = \{ \xi : \xi_N(y) = 0 \} . $$ {#eq:momt-orbit-tangent}
Nếu $G$ compact, thì $\mathcal{O}$ là một đa tạp con nhúng.
:::

::: proof
Nhóm con ổn định là một nhóm con đóng. Theo phiên bản của @thm:lgp-closed-subgroup cho một nhóm Lie bất kỳ, nó là một nhóm con Lie nhúng, và đại số Lie của nó là $\mathfrak{g}_y$: nếu $\xi_N(y) = 0$, thì $y$ là một quỹ đạo hằng của dòng của $\xi_N$. Cho $S \subseteq G$ là một đa tạp con nhỏ qua $e$ với $T_eS \oplus \mathfrak{g}_y = \mathfrak{g}$. Ánh xạ $S \times G_y \to G$, $(s, h) \mapsto sh$, có đạo hàm song ánh tại $(e, e)$. Với $S$ nhỏ, đạo hàm của nó là song ánh tại mỗi $(s, e)$, và khi đó, nhờ các phép tịnh tiến phải, tại mỗi $(s, h)$. Ánh xạ này cũng đơn ánh với $S$ nhỏ: nếu $sh = s'h'$, thì $s^{-1}s'$ là một phần tử của $G_y$ ở gần $e$, và ở đó ánh xạ là đơn ánh. Vậy nó là một vi phôi lên một tập mở $SG_y$.

Với $g \in G$, ánh xạ $s \mapsto gs \cdot y$ từ $S$ đến $\mathcal{O}$ là đơn ánh. Ta lấy các ánh xạ này làm nghịch đảo của các bản đồ. Một phép đổi bản đồ là $s \mapsto g'^{-1}gs$, tiếp theo là phép chiếu từ $SG_y$ đến $S$, nên nó trơn. Trong các bản đồ này $\pi$ là phép chiếu $gSG_y \to S$, một phép ngập. Phép bao hàm vào $N$ là $s \mapsto gs \cdot y$. Hạt nhân tại $s$ của đạo hàm của $h \mapsto h \cdot y$, $G \to N$, gồm các tịnh tiến trái của $\mathfrak{g}_y$, và nó chỉ gặp $T_sS$ tại $0$. Vậy phép bao hàm là một phép dìm, và nó đơn ánh, nên $\mathcal{O}$ là một không gian Hausdorff. Nó có cơ sở đếm được, vì $\pi$ mở và toàn ánh. Một cấu trúc thứ hai bằng cấu trúc này theo @cor:sie-characteristic. Nếu $G$ compact, thì $\mathcal{O} = \pi(G)$ compact, và @thm:sie-proper-embedding áp dụng được.
:::

Nói chung, một quỹ đạo không nhất thiết phải đóng hay nhúng. Một đường thẳng có hệ số góc vô tỉ tác động lên một mặt xuyến bởi các phép tịnh tiến có các quỹ đạo trù mật (@prop:sie-dense-line).

## Dạng symplectic

Một quỹ đạo của tác động lên $\mathfrak{g}^*$ là một **quỹ đạo đối phụ hợp**. Với $\xi \in \mathfrak{g}$, viết $\xi \cdot \eta$ cho giá trị tại $\eta$ của trường của $\xi$ trên $\mathfrak{g}^*$. Theo phần 2 của @lem:momt-fields
$$ (\xi \cdot \eta)(\zeta) = \frac{d}{dt}\Big|_{t = 0} \eta\bigl( \operatorname{Ad}_{\exp(-t\xi)}\zeta \bigr) = -\langle\eta, [\xi, \zeta]\rangle . $$ {#eq:momt-coadjoint-field}

::: theorem thm:momt-kks (Dạng trên một quỹ đạo đối phụ hợp) {lean="none: Mathlib has no coadjoint orbits"}
Cho $\mathcal{O}$ là một quỹ đạo đối phụ hợp của $G$. Khi đó
$$ \omega_\eta(\xi \cdot \eta, \zeta \cdot \eta) = \langle\eta, [\xi, \zeta]\rangle , \qquad \eta \in \mathcal{O} , \ \xi, \zeta \in \mathfrak{g} , $$ {#eq:momt-kks}
xác định một dạng symplectic trên $\mathcal{O}$ mà $G$ giữ nguyên. Phép bao hàm $\mathcal{O} \to \mathfrak{g}^*$ là một ánh xạ mômen đẳng biến của tác động của $G$ lên $(\mathcal{O}, \omega)$.
:::

::: proof
*Được xác định tốt và không suy biến.* Theo @eq:momt-coadjoint-field, $\langle\eta, [\xi, \zeta]\rangle = -(\xi \cdot \eta)(\zeta)$. Vậy số này là $0$ với mọi $\zeta$ khi và chỉ khi $\xi \cdot \eta = 0$. Nó phản đối xứng theo $\xi$ và $\zeta$. Vậy nó chỉ phụ thuộc vào các vectơ $\xi \cdot \eta$ và $\zeta \cdot \eta$, và vectơ duy nhất với $\omega_\eta(\xi \cdot \eta, \cdot) = 0$ là $0$.

*Trơn.* Ở gần mỗi điểm, một số trường $\xi_{\mathcal{O}}$ lập thành một khung của $T\mathcal{O}$. Trên hai trường trong số đó, dạng có giá trị $\eta \mapsto \langle\eta, [\xi, \zeta]\rangle$, và đây là một hàm trơn.

*Bất biến.* Theo @lem:momt-fields, $g$ đưa $\xi \cdot \eta$ đến $\xi' \cdot g\eta$ với $\xi' = \operatorname{Ad}_g\xi$. Đạo hàm $\operatorname{Ad}_g$ của một đồng cấu giữ nguyên các móc (@thm:lgp-homomorphism). Vậy $\langle g \cdot \eta, [\operatorname{Ad}_g\xi, \operatorname{Ad}_g\zeta]\rangle = \langle\eta, [\xi, \zeta]\rangle$.

*Ánh xạ mômen.* Cho $\mu_\xi(\eta) = \langle\eta, \xi\rangle$. Theo @eq:momt-coadjoint-field, $d\mu_\xi(\zeta \cdot \eta) = -\langle\eta, [\zeta, \xi]\rangle = \omega_\eta(\xi \cdot \eta, \zeta \cdot \eta)$. Vậy $i_{\xi_{\mathcal{O}}}\omega = d\mu_\xi$. Phép bao hàm đẳng biến theo định nghĩa.

*Đóng.* Dòng của $\xi_{\mathcal{O}}$ giữ nguyên $\omega$. Vậy $0 = d\,i_{\xi_{\mathcal{O}}}\omega + i_{\xi_{\mathcal{O}}}d\omega = i_{\xi_{\mathcal{O}}}d\omega$, vì $i_{\xi_{\mathcal{O}}}\omega = d\mu_\xi$. Các trường $\xi_{\mathcal{O}}$ sinh ra mỗi không gian tiếp xúc, nên $d\omega = 0$.
:::

Dạng này là **dạng Kirillov-Kostant-Souriau**. Đồng nhất thức Jacobi ẩn trong từ *bất biến*, vì tính chất này dùng việc $\operatorname{Ad}_g$ giữ nguyên các móc. Một đa tạp symplectic có số chiều chẵn, nên mỗi quỹ đạo đối phụ hợp có số chiều chẵn. Hạng của ma trận $\langle\eta, [\xi_i, \xi_j]\rangle$ trong một cơ sở của $\mathfrak{g}$ là số chiều của quỹ đạo qua $\eta$.

::: example ex:momt-so3 (Các mặt cầu)
Với $SO(3)$, đồng nhất $\mathfrak{g}$ và $\mathfrak{g}^*$ với $\mathbb{R}^3$, với tích có hướng là móc và tích vô hướng là phép ghép cặp. Một phép quay $R$ tác động lên $\mathfrak{g}^*$ bởi $\eta \mapsto R\eta$. Các quỹ đạo là gốc tọa độ và các mặt cầu $\lvert\eta\rvert = r$. Dạng là
$$ \omega_\eta(a \times \eta, b \times \eta) = \eta \cdot (a \times b) . $$ {#eq:momt-so3}
Với $\eta = ru$, dạng diện tích của mặt cầu có giá trị $u \cdot \bigl( (a \times \eta) \times (b \times \eta) \bigr) = r^2\,u \cdot (a \times b)$. Vậy $\omega$ là dạng diện tích chia cho $r$, và tổng diện tích là $4\pi r$. Với $r = 1$ đây là mặt cầu của @eq:momt-sphere-bracket.
:::

@fig:momt-so3-orbits cho thấy ba trong số các mặt cầu này. Trên mỗi mặt cầu, dòng của một hàm tuyến tính $\eta \mapsto a \cdot \eta$ là phép quay quanh $a$.

::: figure fig:momt-so3-orbits {fig=g16-momt-so3-orbits width=0.55}
Các quỹ đạo đối phụ hợp của $SO(3)$: ba mặt cầu quanh gốc của $\mathfrak{so}(3)^* = \mathbb{R}^3$, được cắt mở ra. Các cung có mũi tên là các phần của các quỹ đạo của các phép quay quanh $a$. Các phép quay này giữ nguyên mỗi mặt cầu, và trường của chúng là Hamilton trên mỗi mặt cầu.
:::

::: example ex:momt-ax-b (Một nhóm có số chiều 2)
Cho $G$ là nhóm các ánh xạ $x \mapsto rx + s$ của đường thẳng, $r > 0$. Một cơ sở của $\mathfrak{g}$ là $\xi_1$ (phép co giãn) và $\xi_2$ (phép tịnh tiến), với $[\xi_1, \xi_2] = \xi_2$ (@eq:lgp-affine). Trên $\mathfrak{g}^*$ ta dùng các tọa độ $a = \langle\eta, \xi_1\rangle$ và $b = \langle\eta, \xi_2\rangle$. Một phép tính cho
$$ (r, s) \cdot (a, b) = \Bigl( a + \frac{s}{r}b,\; \frac{b}{r} \Bigr) . $$ {#eq:momt-ax-b}
Các quỹ đạo là các nửa mặt phẳng $b > 0$ và $b < 0$, có số chiều $2$, và mỗi điểm $(a, 0)$, có số chiều $0$. Không quỹ đạo nào có số chiều $1$. Trên một nửa mặt phẳng, $\omega(\xi_1 \cdot \eta, \xi_2 \cdot \eta) = b$, và với $\{a, b\} = b$ dạng là $\frac1b\,da \wedge db$. Hai nửa mặt phẳng không phải là các tập đóng (@fig:momt-ax-b).
:::

::: figure fig:momt-ax-b {fig=g16-momt-ax-b width=0.6}
Các quỹ đạo đối phụ hợp của nhóm các ánh xạ $x \mapsto rx + s$. Nửa mặt phẳng trên và nửa mặt phẳng dưới là hai quỹ đạo. Mỗi điểm của đường thẳng $b = 0$ là một quỹ đạo. Các mũi tên là trường của phép co giãn. Các hình chữ nhật tô nền có cùng diện tích đối với dạng $\frac1b\,da \wedge db$.
:::

## Các ánh xạ mômen tôn trọng các móc

::: proposition prop:momt-poisson-map (Các ánh xạ mômen là các ánh xạ Poisson) {lean="none: Mathlib has no moment maps"}
Cho $\mu$ là một ánh xạ mômen đẳng biến của một tác động của $G$ lên $(M, \omega)$. Khi đó với $\xi, \zeta \in \mathfrak{g}$ và với các hàm trơn $f_1, f_2$ trên $\mathfrak{g}^*$
$$ \{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]} , \qquad \{f_1 \circ \mu, f_2 \circ \mu\} = \{f_1, f_2\} \circ \mu , $$ {#eq:momt-poisson-map}
với móc Lie-Poisson trên $\mathfrak{g}^*$. Ngược lại, nếu $G$ liên thông, thì một ánh xạ mômen với $\{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]}$ với mọi $\xi, \zeta$ là đẳng biến.
:::

::: proof
Đạo hàm của $\mu(\exp(t\zeta) \cdot x) = \exp(t\zeta) \cdot \mu(x)$ là $d\mu_x(\zeta_M) = \zeta \cdot \mu(x)$. Ghép cặp nó với $\xi$ và dùng @eq:momt-coadjoint-field:
$$ \{\mu_\xi, \mu_\zeta\} = \omega(\xi_M, \zeta_M) = d\mu_\xi(\zeta_M) = -\langle\mu, [\zeta, \xi]\rangle = \mu_{[\xi, \zeta]} . $$
Tại $x$ cho $\xi_i = d_{\mu(x)}f_i \in \mathfrak{g}$. Theo quy tắc dây chuyền, $d(f_i \circ \mu)_x = d(\mu_{\xi_i})_x$. Vậy móc của $f_1 \circ \mu$ và $f_2 \circ \mu$ tại $x$ là $\langle\mu(x), [\xi_1, \xi_2]\rangle$, và đây là @eq:hflw-lie-poisson.

Với chiều ngược lại, đọc công thức trên từ bên phải: giả thiết cho $d\mu(\zeta_M) = \zeta \cdot \mu$ tại mỗi điểm. Vậy $t \mapsto \exp(-t\zeta) \cdot \mu(\exp(t\zeta) \cdot x)$ có đạo hàm $0$, và $\mu$ đẳng biến với mỗi $\exp\zeta$. Các phần tử này sinh ra $G$ (@lem:lgp-generated).
:::

Các dấu trong $[\xi_M, \zeta_M] = -[\xi, \zeta]_M$ và trong $[X_f, X_g] = -X_{\{f, g\}}$ triệt tiêu nhau ở đây. Bây giờ ta có thể giữ một lời hứa của @sec:hflw-poisson. Ở đó, lá symplectic của một điểm là tập các điểm mà ta đi tới được bởi hữu hạn dòng Hamilton.

::: theorem thm:momt-leaves (Các lá là các quỹ đạo) {lean="none: Mathlib has no Poisson manifolds"}
Cho $G$ liên thông. Các lá symplectic của $\mathfrak{g}^*$ với móc Lie-Poisson là các quỹ đạo đối phụ hợp. Trên mỗi quỹ đạo, móc của các hạn chế của $f_1$ và $f_2$ đối với dạng @eq:momt-kks là hạn chế của $\{f_1, f_2\}$.
:::

::: proof
Phát biểu thứ hai là @prop:momt-poisson-map cho phép bao hàm của quỹ đạo. Theo @eq:momt-coadjoint-field, trường Hamilton của $f$ tại $\eta$ là $\xi \cdot \eta$ với $\xi = d_\eta f$, vì
$$ \{f_1, f\}(\eta) = \langle\eta, [d_\eta f_1, \xi]\rangle = (\xi \cdot \eta)(d_\eta f_1) . $$
Cho $\eta(t)$, $t \in [0, 1]$, là một đường dòng của $f$, và cho $\xi(t) = d_{\eta(t)}f$. Cho $g(t)$ là đường cong trong $G$ với $g(0) = e$ mà vận tốc là tịnh tiến phải của $\xi(t)$. Nó tồn tại trên toàn bộ khoảng. Ở gần mỗi $t_0$ có một nghiệm có giá trị $e$ tại $t_0$, trên một khoảng có độ dài với một cận dưới dương, vì $[0, 1]$ compact. Ngoài ra, các tịnh tiến phải của một nghiệm là các nghiệm. Các đường cong $\eta(t)$ và $g(t) \cdot \eta(0)$ thỏa mãn cùng một phương trình $\dot\eta = \xi(t) \cdot \eta$ với cùng điểm đầu. Vậy chúng trùng nhau, và một lá nằm trong một quỹ đạo. Ngược lại, hàm tuyến tính $\xi$ có dòng $\eta \mapsto \exp(t\xi) \cdot \eta$, và các phần tử $\exp\xi$ sinh ra $G$. Vậy một quỹ đạo nằm trong một lá.
:::

Nếu $G$ không liên thông, thì các lá là các quỹ đạo của thành phần đơn vị của nó. Với một nhóm giao hoán, móc là $0$, và mỗi điểm là một lá và là một quỹ đạo.

::: check chk:momt-coadjoint
1. Vì sao quỹ đạo đối phụ hợp của $\eta$ là một điểm duy nhất khi và chỉ khi $\eta$ bằng $0$ trên $[\mathfrak{g}, \mathfrak{g}]$, với một nhóm liên thông $G$?
2. Một đại số Lie có số chiều $3$. Các quỹ đạo có thể có các số chiều nào?
:::
