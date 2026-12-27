---
title: "Giữa tiếp xúc và symplectic"
source: content/G16-symplectic-geometry/08-contact-manifolds/03-cntc-symplectization.md
source_hash: "4d43d384"
translator: agent
reviewed_by: ""
---

Một đa tạp tiếp xúc có số chiều lẻ. Thêm một chiều, và nó trở thành một đa tạp symplectic. Theo hướng ngược lại, một số siêu mặt của một đa tạp symplectic mang một dạng tiếp xúc, và các quỹ đạo Reeb của dạng này là các đường đặc trưng. Trong mục này $\dim N = 2n + 1$ và $\dim M = 2n + 2$.

## Phép symplectic hóa

::: definition def:cntc-symplectization (Phép symplectic hóa) {lean="none: Mathlib has no differential forms on manifolds"}
**Phép symplectic hóa** (symplectization) của $N$ với dạng tiếp xúc $\alpha$ là đa tạp $\mathbb{R} \times N$ với dạng $\omega = d(e^s\alpha)$, trong đó $s$ là tọa độ của $\mathbb{R}$.
:::

Ta cũng viết $\alpha$ cho dạng kéo lùi của nó về $\mathbb{R} \times N$. Khi đó $\omega = e^s(ds \wedge \alpha + d\alpha)$. Dạng $(d\alpha)^{n+1}$ bằng $0$ vì lý do bậc trên $N$, nên
$$ \omega^{n+1} = (n + 1)\,e^{(n+1)s}\,ds \wedge \alpha \wedge (d\alpha)^n . $$ {#eq:cntc-symplectization}
Vậy $\omega$ là symplectic đúng khi $\alpha$ là một dạng tiếp xúc.

Với $\alpha' = f\alpha$ và $f > 0$, ánh xạ $(s, x) \mapsto (s - \log f(x), x)$ kéo lùi $e^s\alpha'$ thành $e^s\alpha$. Vậy phép symplectic hóa không thay đổi khi ta nhân dạng với một thừa số dương. Nó thuộc về các siêu phẳng, cùng với phía dương của chúng. Chọn một dạng là chọn một siêu mặt là đồ thị trên $N$ trong không gian này.

Với mặt cầu đơn vị, phép symplectic hóa là $\mathbb{C}^{n+1} \setminus \{0\}$ với $\omega_0$, qua ánh xạ $(s, z) \mapsto e^{s/2}z$. Với $S^*Q$, nó là $T^*Q$ bỏ đi các đối vectơ không, qua $(s, p) \mapsto e^sp$, nhưng với dạng $d\lambda = -\omega$. Lý do của dấu này là ta đã chọn $\lambda$ làm dạng tiếp xúc, để trường Reeb là trường trắc địa chứ không phải là trường đối của nó.

## Các siêu mặt kiểu tiếp xúc

Trường $\partial_s$ trên phép symplectic hóa thỏa mãn $i_{\partial_s}\omega = e^s\alpha$. Vậy $L_{\partial_s}\omega = d(e^s\alpha) = \omega$, và dòng của nó nhân $\omega$ với thừa số $e^s$. Ta tìm những trường như vậy trên các đa tạp symplectic khác.

::: definition def:cntc-contact-type (Kiểu tiếp xúc) {lean="none: Mathlib has no symplectic manifolds"}
Một **trường vectơ Liouville** trên một tập mở của một đa tạp symplectic $(M, \omega)$ là một trường vectơ $Z$ với $L_Z\omega = \omega$. Một siêu mặt $S \subset M$ là một **siêu mặt kiểu tiếp xúc** nếu có một trường vectơ Liouville ở gần $S$ hoành với $S$ tại mỗi điểm.
:::

Vì $\omega$ đóng, $L_Z\omega = d(i_Z\omega)$. Vậy một trường Liouville làm cho $\omega$ khớp ở nơi trường được xác định, và mỗi 1-dạng $\beta$ với $d\beta = \omega$ cho một trường Liouville qua $i_Z\omega = \beta$.

::: proposition prop:cntc-contact-type (Dạng tiếp xúc của một siêu mặt) {lean="none: Mathlib has no symplectic manifolds"}
Cho $S$ là một siêu mặt trong $(M, \omega)$, cho $Z$ là một trường vectơ Liouville ở gần $S$, và cho $\alpha$ là hạn chế của $i_Z\omega$ lên $S$.

1. Dạng $\alpha$ là một dạng tiếp xúc trên $S$ khi và chỉ khi $Z$ hoành với $S$ tại mỗi điểm.
2. Trong trường hợp này, các quỹ đạo Reeb của $\alpha$ là các đường đặc trưng của $S$. Nếu $S$ là một mức chính quy của một hàm $H$ thì $R = -X_H/dH(Z)$ trên $S$.
3. Nếu $Z$ là hoành và $S$ compact thì có $\varepsilon > 0$ và một vi phôi $\Psi$ từ $(-\varepsilon, \varepsilon) \times S$ lên một lân cận của $S$ với $\Psi(0, x) = x$ và $\Psi^*\omega = d(e^s\alpha)$.
:::

::: proof
*Phần 1.* Ta có $d\alpha = \omega|_S$. Cho $r$ sinh ra đường thẳng $\ell_x = (T_xS)^\omega$, là hạt nhân của $\omega$ trên $T_xS$. Khi đó $\alpha(r) = \omega(Z, r)$ bằng $0$ đúng khi $Z(x) \in \ell_x^\omega = T_xS$.

Nếu $Z$ là hoành thì $\alpha(r) \ne 0$ tại mỗi điểm. Vậy $\alpha \ne 0$, và $\ker\alpha$ là một phần bù của $\ell_x$ trong $T_xS$. Một vectơ $v \in \ker\alpha$ với $\omega(v, w) = 0$ với mọi $w \in \ker\alpha$ có $\omega(v, w) = 0$ với mọi $w \in T_xS$. Vậy $v \in \ell_x \cap \ker\alpha = 0$, và $\alpha$ là một dạng tiếp xúc theo @lem:cntc-nondegenerate. Ngược lại, nếu $\alpha$ là một dạng tiếp xúc thì trường Reeb $R$ của nó nằm trong hạt nhân $\ell_x$ của $d\alpha$, và $\alpha(R) = 1 \ne 0$. Vậy $Z(x) \notin T_xS$.

*Phần 2.* Trường $R$ sinh ra $\ell_x$ tại mỗi $x$, nên các quỹ đạo của nó là các đường đặc trưng. Nếu $S$ là một mức của $H$ thì $X_H$ cũng sinh ra $\ell_x$ (@prop:hflw-characteristics). Từ $R = cX_H$ ta được $1 = \omega(Z, cX_H) = -c\,dH(Z)$.

*Phần 3.* Cho $\beta = i_Z\omega$ và cho $\psi_s$ là dòng của $Z$. Vì $i_Zi_Z\omega = 0$, ta có $L_Z\beta = i_Zd\beta = i_Z\omega = \beta$, và do đó $\psi_s^*\beta = e^s\beta$. Với $\varepsilon$ nhỏ, ánh xạ $\Psi(s, x) = \psi_s(x)$ được xác định trên $(-\varepsilon, \varepsilon) \times S$, vì $S$ compact. Đạo hàm của nó tại $(0, x)$ là một đẳng cấu, do tính hoành. Nó là đơn ánh với $\varepsilon$ nhỏ. Nếu không thì sẽ có các cặp khác nhau $(s_k, x_k)$ và $(s_k', x_k')$ có cùng ảnh và $s_k, s_k' \to 0$. Với một dãy con, $x_k \to x$, và khi đó $x_k' \to x$. Điều này mâu thuẫn với định lý hàm ngược tại $(0, x)$. Vậy với $\varepsilon$ nhỏ, ánh xạ này là một vi phôi lên một tập mở.

Dạng $\Psi^*\beta$ có giá trị $\beta(Z) = 0$ trên $\partial_s$, và trên $v \in T_xS$ nó là $(\psi_s^*\beta)(v) = e^s\alpha(v)$. Vậy $\Psi^*\beta = e^s\alpha$, và đạo hàm của đẳng thức này là khẳng định cần chứng minh.
:::

Vậy ở gần một siêu mặt compact kiểu tiếp xúc, đa tạp trông như một mảnh của phép symplectic hóa. Các siêu mặt $\{s\} \times S$ có, đối với các dạng $e^s\alpha$, các trường Reeb $e^{-s}R$. Tất cả chúng có cùng các đường đặc trưng. Điều này không đúng với các mức của một hàm bất kỳ, khi đó các mức ở gần nhau có thể có các quỹ đạo khác nhau.

Trên $\mathbb{C}^{n+1}$, trường $Z(z) = \frac12z$ là một trường Liouville, và $i_Z\omega_0 = \frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$. Một *siêu mặt hình sao* là một tập $S = \{\rho(u)u : |u| = 1\}$ với một hàm trơn $\rho > 0$ trên mặt cầu đơn vị. Hàm $H(z) = |z|^2/\rho(z/|z|)^2$ trơn với $z \ne 0$, và $S$ là mức $1$ của nó. Nó thỏa mãn $H(cz) = c^2H(z)$ với $c > 0$, nên
$$ dH(Z) = \frac12\,\frac{d}{dc}\Big|_{c=1}c^2H(z) = H(z) . $$ {#eq:cntc-euler}
Vậy $Z$ hoành với $S$, và $S$ có kiểu tiếp xúc. Theo phần 2, trường Reeb là $R = -X_H$. @fig:cntc-liouville cho thấy một đường cong hình sao. Một siêu mặt kiểu tiếp xúc không nhất thiết có hình sao, và không nhất thiết có một trường Liouville trên toàn bộ $M$. @exr:cntc-no-contact-type có một siêu mặt đóng không có kiểu tiếp xúc với bất kỳ cách chọn $Z$ nào.

::: figure fig:cntc-liouville {fig=g16-cntc-liouville width=0.95}
Một đường cong hình sao trong mặt phẳng với trường $Z = \frac12z$ trên nó. (a) Trường này cắt ngang đường cong từ trong ra ngoài tại mỗi điểm. (b) Dòng của $Z$ đưa đường cong, vẽ nét liền, đến các đường cong $s = \pm 0.2$ và $s = \pm 0.4$, vẽ nét đứt. Các diện tích bên trong tăng theo thừa số $e^s$.
:::

## Chu kỳ là diện tích

Cho $\gamma$ là một quỹ đạo Reeb đóng với chu kỳ $T$. Vì $\alpha(R) = 1$,
$$ \int_\gamma\alpha = T . $$ {#eq:cntc-period}
Trong $\mathbb{C}^{n+1}$ với $\alpha = i_Z\omega_0$, tích phân này là $\frac12\sum_j\oint(q_j \, dp_j - p_j \, dq_j)$. Đó là tổng các diện tích mà các hình chiếu của $\gamma$ lên các mặt phẳng tọa độ bao quanh, trong đó chiều ngược chiều kim đồng hồ được tính là dương. Vậy chu kỳ của một quỹ đạo Reeb là một diện tích. Nó không phụ thuộc vào một hàm $H$, trái với chu kỳ của một quỹ đạo Hamilton.

Nhắc lại ellipsoid $E(a, b) = \{\pi|z_1|^2/a + \pi|z_2|^2/b \le 1\}$ trong $\mathbb{C}^2$ với $a, b > 0$. Nó gặp mặt phẳng $z_2 = 0$ theo một đĩa có diện tích $a$, và $z_1 = 0$ theo một đĩa có diện tích $b$.

::: proposition prop:cntc-ellipsoid-orbits (Các quỹ đạo Reeb đóng của một ellipsoid) {lean="none: Mathlib has no flows of vector fields on hypersurfaces"}
Cho $\alpha$ là hạn chế của $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$ lên $\partial E(a, b)$. Dòng Reeb của nó là
$$ (z_1, z_2) \mapsto \big(e^{2\pi it/a}z_1, \, e^{2\pi it/b}z_2\big) . $$ {#eq:cntc-ellipsoid-flow}
Nếu $a/b$ là vô tỉ thì có đúng hai quỹ đạo đóng. Đó là các đường tròn $z_2 = 0$ và $z_1 = 0$, với các chu kỳ $a$ và $b$. Mỗi quỹ đạo khác trù mật trong một mặt xuyến mà trên đó $|z_1|$ và $|z_2|$ là hằng.
:::

::: proof
Biên là mức $1$ của $H = \pi|z_1|^2/a + \pi|z_2|^2/b$, và $dH(Z) = H = 1$ tại đó. Vậy $R = -X_H$. Từ $q_1' = 2\pi p_1/a$ và $p_1' = -2\pi q_1/a$, trường $X_H$ có thành phần thứ nhất là $-2\pi iz_1/a$, và thành phần thứ hai cũng tương tự. Điều này cho dòng.

Giả sử một điểm trở lại sau thời gian $T > 0$. Nếu $z_1 \ne 0$ thì $T/a$ là một số nguyên. Nếu $z_2 \ne 0$ thì $T/b$ là một số nguyên. Nếu cả hai đều khác $0$ thì $a/b$ là một thương của các số nguyên. Vậy với $a/b$ vô tỉ, các quỹ đạo đóng nằm trong $z_2 = 0$ hoặc trong $z_1 = 0$. Trong $z_2 = 0$ có một đường tròn, $\pi|z_1|^2 = a$, với chu kỳ nhỏ nhất $a$. Trong $z_1 = 0$, đường tròn có chu kỳ nhỏ nhất $b$. Trên một mặt xuyến mà ở đó $|z_1|$ và $|z_2|$ là các hằng số dương, dòng di chuyển hai góc với các tốc độ $1/a$ và $1/b$. Các quỹ đạo của nó là các đường thẳng có độ dốc vô tỉ, và chúng trù mật theo @prop:sie-dense-line.
:::

Dòng Reeb quay mỗi $z_j$ ngược chiều kim đồng hồ, còn dòng Hamilton của $H$ quay nó theo chiều kim đồng hồ. Các chu kỳ trùng với các diện tích của hai đĩa, như @eq:cntc-period đòi hỏi. @fig:cntc-ellipsoid cho thấy $\partial E(1, \sqrt2)$.

::: figure fig:cntc-ellipsoid {fig=g16-cntc-ellipsoid width=0.95}
Dòng Reeb trên $\partial E(1, \sqrt2)$. (a) Một mặt xuyến $|z_1| = c_1$, $|z_2| = c_2$ vẽ như một hình vuông với các góc $\theta_1$ và $\theta_2$ tính theo vòng. Một quỹ đạo có độ dốc $1/\sqrt2$ và không bao giờ khép kín. (b) Hai quỹ đạo đóng, vẽ trong các mặt phẳng của $z_1$ và $z_2$. Chúng là biên của các đĩa có diện tích $1$ và $\sqrt2$, và đó là các chu kỳ.
:::

Nếu $a/b = k/l$ là hữu tỉ, với các số nguyên dương $k$ và $l$ không có ước chung, thì mỗi quỹ đạo là đóng. Thời gian $la = kb$ là một chu kỳ của mọi điểm. Với $a = b = \pi$, đây là mặt cầu đơn vị của @ex:cntc-sphere.

## Các phân thớ đường tròn

Trên mặt cầu đơn vị, mọi quỹ đạo Reeb là đóng với cùng một chu kỳ, và không gian các quỹ đạo là $\mathbb{C}P^n$, một đa tạp symplectic. Đây là một sự kiện tổng quát. Cho đường tròn $\mathbb{R}/\mathbb{Z}$ tác động tự do lên một đa tạp $P$ với trường sinh $E$ và thương $\rho \colon P \to M$ (@thm:redu-quotient). Một dạng liên thông $\alpha$ là một 1-dạng bất biến với $\alpha(E) = 1$. Khi đó $d\alpha$ cũng bất biến, và $i_Ed\alpha = L_E\alpha - d(\alpha(E)) = 0$. Theo @lem:redu-basic-forms có một 2-dạng đóng $\beta$ trên $M$ với $d\alpha = \rho^*\beta$. Đó là dạng độ cong của @sec:redu-stages.

::: theorem thm:cntc-boothby-wang (Boothby và Wang) {lean="none: Mathlib has no principal bundles with a connection"}
1. Một dạng liên thông $\alpha$ trên $P$ là một dạng tiếp xúc khi và chỉ khi $\beta$ là symplectic. Trong trường hợp này, trường Reeb là $E$, và mỗi quỹ đạo là đóng với chu kỳ nhỏ nhất $1$.
2. Cho $\alpha$ là một dạng tiếp xúc trên $P$ sao cho mỗi quỹ đạo của trường Reeb là đóng với chu kỳ nhỏ nhất $1$. Khi đó dòng Reeb là một tác động tự do của $\mathbb{R}/\mathbb{Z}$, và $\alpha$ là một dạng liên thông của nó.
:::

::: proof
*Phần 1.* Ta có $i_Ed\alpha = i_E\rho^*\beta = 0$, vì $d\rho(E) = 0$. Tại mỗi điểm, $\ker\alpha$ là một phần bù của đường thẳng của $E$, và đường thẳng này là hạt nhân của $d\rho$. Vậy $d\rho$ ánh xạ $\ker\alpha_x$ đẳng cấu lên $T_{\rho(x)}M$, và nó đưa $d\alpha$ trên $\ker\alpha_x$ thành $\beta$. Vậy $d\alpha$ không suy biến trên $\ker\alpha$ tại mỗi điểm đúng khi $\beta$ không suy biến tại mỗi điểm của $\rho(P) = M$. Khẳng định thứ nhất suy ra từ @lem:cntc-nondegenerate. Trường $E$ thỏa mãn @eq:cntc-reeb, nên nó là trường Reeb. Tác động là tự do, nên mỗi quỹ đạo có chu kỳ nhỏ nhất $1$.

*Phần 2.* Dòng $\varphi_t$ tồn tại với mọi thời gian, và $\varphi_1$ là ánh xạ đồng nhất. Vậy $\varphi_t$ chỉ phụ thuộc vào $t$ theo modulo $1$, và nó là một tác động của $\mathbb{R}/\mathbb{Z}$. Nếu $\varphi_t(x) = x$ thì $t$ là một số nguyên, vì chu kỳ nhỏ nhất là $1$. Vậy tác động là tự do. Trường sinh của nó là $R$. Dạng $\alpha$ bất biến theo @lem:cntc-reeb, và $\alpha(R) = 1$.
:::

Với mặt cầu $S^{2n+1}$, lấy dạng $\frac1\pi\alpha$ của @ex:cntc-sphere. Trường Reeb của nó là $2\pi iz$, với tác động $z \mapsto e^{2\pi it}z$, và $\beta = \frac1\pi\omega_{\mathrm{FS}}$. Tích phân của $\beta$ trên một đường thẳng trong $\mathbb{C}P^n$ là $1$. Trong @exr:redu-hopf-class, đường tròn tác động theo chiều ngược lại, nên dấu ở đó là ngược lại.

Những dạng symplectic nào trên một đa tạp đóng $M$ xuất hiện như $\beta$? Một điều kiện cần và đủ là lớp của $\beta$ trong $H^2(M; \mathbb{R})$ đến từ một lớp trong $H^2(M; \mathbb{Z})$. Ta phát biểu điều này mà không chứng minh. Nếu lớp của $\omega$ là hữu tỉ thì một bội của $\omega$ thỏa mãn điều kiện đó. Định lý này bắt nguồn từ bài báo của Boothby và Wang năm 1958 [@boothbywang1958].

::: check chk:cntc-symplectization
1. Kiểm tra @eq:cntc-symplectization với $n = 1$.
2. Các chu kỳ của các quỹ đạo Reeb đóng trên $\partial E(2, 3)$ là gì?
3. Cho $S$ có kiểu tiếp xúc với $Z$. Với một hàm $K$ trên $M$, $S$ có kiểu tiếp xúc với $Z + X_K$ không?
4. Vì sao không có trường vectơ Liouville nào trên một đa tạp symplectic đóng có số chiều dương?
:::
