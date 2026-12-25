---
title: "Phép nghịch đảo Jacobi"
source: content/G6-riemann-surfaces/07-abel-jacobi/06-ajac-inversion.md
source_hash: "b6492fb1"
translator: agent
reviewed_by: ""
---

Định lý Abel mô tả hạt nhân của ánh xạ $A$ trên các ước bậc $0$. Ảnh là toàn bộ đa tạp Jacobi, và chỉ cần các ước hữu hiệu bậc $g$ là đủ. Trước hết ta biến tập các ước này thành một đa tạp phức.

## Lũy thừa đối xứng

Cho $d \geq 1$. Nhóm đối xứng $S_d$ tác động lên $X^d$ bằng các hoán vị tọa độ. Một quỹ đạo chính là một ước hữu hiệu $p_1 + \dots + p_d$ bậc $d$.

::: definition def:ajac-symmetric-power (Lũy thừa đối xứng)
**Lũy thừa đối xứng của một mặt** $X$ với cấp $d$ là không gian $\operatorname{Sym}^d X = X^d / S_d$ với tôpô thương. Các điểm của nó là các ước hữu hiệu bậc $d$ trên $X$.
:::

::: lean def:ajac-symmetric-power
:::

Tại một điểm có hai thành phần bằng nhau, các tọa độ của $X^d$ không cho các bản đồ. Với $X = \mathbb{C}$ và $d = 2$, cặp không thứ tự $\{z_1, z_2\}$ được xác định khi biết $z_1 + z_2$ và $z_1 z_2$. Ý tưởng này dùng được trong trường hợp tổng quát.

Cho $D = m_1 p_1 + \dots + m_r p_r$ với các điểm $p_i$ khác nhau và $m_i \geq 1$. Chọn các đĩa bản đồ rời nhau $U_i$ quanh $p_i$ với các bản đồ $z_i$. Cho $\mathcal{U}$ là tập các ước trong $\operatorname{Sym}^d X$ có đúng $m_i$ điểm trong $U_i$ với mỗi $i$. Nếu $x_1, \dots, x_{m_i}$ là các điểm trong $U_i$ của một ước $E$ như vậy, đặt
$$ P_i(T) = \prod_{k=1}^{m_i} \big( T - z_i(x_k) \big) = T^{m_i} - s_{i1} T^{m_i - 1} + \dots + (-1)^{m_i} s_{i m_i} . $$ {#eq:ajac-symmetric-chart}
Các số $s_{i1}, \dots, s_{i m_i}$ là các hàm đối xứng sơ cấp của các tọa độ. Gộp tất cả các $i$ lại, ta có $d$ số.

::: proposition prop:ajac-symmetric-power (Lũy thừa đối xứng là một đa tạp) {lean="none: Mathlib không có cấu trúc đa tạp trên thương của một đa tạp theo một nhóm hữu hạn có điểm bất động"}
1. Không gian $\operatorname{Sym}^d X$ là một không gian Hausdorff compact, liên thông. Các ánh xạ $E \mapsto (s_{ik})$ trên các tập $\mathcal{U}$ là các bản đồ biến nó thành một đa tạp phức số chiều $d$. Ánh xạ thương $X^d \to \operatorname{Sym}^d X$ là chỉnh hình.
2. Ánh xạ $A_d \colon \operatorname{Sym}^d X \to \operatorname{Jac} X$, $A_d(p_1 + \dots + p_d) = A(p_1) + \dots + A(p_d)$, là chỉnh hình.
:::

::: proof
*Không gian.* Thương $\operatorname{Sym}^d X$ compact và liên thông, vì $X^d$ có các tính chất đó. Hai quỹ đạo khác nhau là các tập hữu hạn rời nhau trong không gian Hausdorff $X^d$. Chúng có các lân cận mở rời nhau, và giao của các ảnh của những lân cận này qua mọi hoán vị là các tập rời nhau, mở và bất biến. Vậy thương là Hausdorff.

*Các bản đồ là phép đồng phôi.* Tập các điểm của $X^d$ có $m_i$ tọa độ trong $U_i$ là mở, nên $\mathcal{U}$ mở. Nó được đồng nhất với tích của các không gian $U_i^{m_i}/S_{m_i}$. Vậy ta xét một đĩa $U = \{ |z| < 1 \}$ và một số $m$. Ánh xạ $s \colon \mathbb{C}^m \to \mathbb{C}^m$ gửi $(z_1, \dots, z_m)$ tới các hàm đối xứng sơ cấp của nó là liên tục. Nó là toàn ánh, vì mỗi đa thức monic là tích của các nhân tử tuyến tính, và các thớ của nó là các quỹ đạo của $S_m$. Các nghiệm của một đa thức bị chặn theo các hệ số của nó, nên nghịch ảnh của một tập compact là compact. Do đó $s$ là một ánh xạ đóng, và nó cho một phép đồng phôi $\mathbb{C}^m/S_m \to \mathbb{C}^m$. Tập $U^m$ mở và bất biến, nên ảnh của nó là mở, và $s$ thu hẹp thành một phép đồng phôi từ $U^m/S_m$ lên ảnh này.

*Các phép đổi bản đồ là chỉnh hình.* Cho $F$ là một hàm chỉnh hình trên một lân cận của một điểm $q \in U_i$. Cho $V \subset U_i$ là một đĩa nhỏ quanh $q$ mà trên bao đóng của nó $F$ chỉnh hình. Cho trước một ước $E$ không có điểm nào nằm trên đường tròn $\partial V$. Với mọi ước $E'$ gần $E$, định lý thặng dư cho
$$ \sum_{x \in E', \, x \in V} F(x) = \frac{1}{2 \pi i} \int_{\partial V} F(z) \, \frac{P_i'(z)}{P_i(z)} \, dz , $$ {#eq:ajac-power-sum}
trong đó mỗi điểm được lặp lại theo bội của nó, và $z = z_i$. Các hệ số của $P_i$ là các tọa độ $\pm s_{ik}$ của $E'$, và $P_i$ không có không điểm trên $\partial V$. Vậy vế phải là một hàm chỉnh hình của các tọa độ này. Bây giờ cho $z'_j$ là một bản đồ của một hệ thứ hai trên $U'_j$. Cho $E$ là một ước nằm trong cả hai hệ, và lấy các đĩa nhỏ $V$ quanh các điểm của $E$ trong $U'_j$. Lấy tổng của @eq:ajac-power-sum trên các $V$ này, với $F = (z'_j)^n$. Ta thấy các tổng lũy thừa của các tọa độ $z'_j$ của các điểm trong $U'_j$ là các hàm chỉnh hình của các tọa độ cũ gần $E$. Theo các hằng đẳng thức Newton, các hàm đối xứng sơ cấp là các đa thức theo các tổng lũy thừa. Vậy phép đổi bản đồ là chỉnh hình.

*Hai ánh xạ.* Trong các bản đồ, ánh xạ thương được cho bởi các đa thức $s_{ik}$. Với $A_d$, cho $H_i$ là vectơ các nguyên hàm của $\omega_1, \dots, \omega_g$ trên $U_i$ với $A = H_i \bmod \Lambda$. Khi đó $A_d(E') = \sum_i \sum_{x \in E', \, x \in U_i} H_i(x) \bmod \Lambda$ gần $E$, và tổng này chỉnh hình theo @eq:ajac-power-sum.
:::

@fig:ajac-symmetric-square cho thấy trường hợp $d = 2$. Nếu các điểm của $D$ khác nhau thì mọi $m_i$ bằng $1$, và các tọa độ của bản đồ chính là các số $z_i(x_i)$.

::: figure fig:ajac-symmetric-square {fig=g6-ajac-symmetric-square width=0.9}
Bình phương đối xứng. (a) Tích của một đường cong với chính nó, vẽ thành một hình vuông với các tọa độ thực. Các cặp $(x_1, x_2)$ và $(x_2, x_1)$ nằm ở các vị trí đối xứng gương, và đường chéo được giữ cố định. (b) Ảnh trong các tọa độ $s_1 = x_1 + x_2$ và $s_2 = x_1 x_2$. Đường chéo đi tới parabol $s_1^2 = 4 s_2$. Ảnh của các cặp thực kết thúc ở đó. Bên kia parabol là các cặp số phức liên hợp.
:::

## Định lý

::: theorem thm:ajac-inversion (Định lý nghịch đảo Jacobi) {lean="none: chứng minh dùng lũy thừa đối xứng như một đa tạp và định lý Abel, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g \geq 1$. Ánh xạ $A_g \colon \operatorname{Sym}^g X \to \operatorname{Jac} X$ là toàn ánh. Vậy với mỗi $x \in \operatorname{Jac} X$ có các điểm $p_1, \dots, p_g \in X$ với
$$ A(p_1) + \dots + A(p_g) = x . $$ {#eq:ajac-inversion}
:::

Đây là **định lý nghịch đảo Jacobi**.

::: proof
*Bước 1. Các điểm tổng quát.* Ta chọn các điểm $p_1, \dots, p_g$ sao cho không có $\omega \in \Omega(X)$ khác không nào triệt tiêu tại tất cả các điểm đó. Cho $\Omega_k$ là không gian gồm mọi $\omega \in \Omega(X)$ triệt tiêu tại $p_1, \dots, p_k$, với $\Omega_0 = \Omega(X)$. Nếu $\Omega_k \neq 0$, chọn một dạng khác không trong đó và một điểm $p_{k+1}$ tại đó dạng này khác $0$. Các giá trị tại $p_{k+1}$ trong một bản đồ cho một ánh xạ tuyến tính khác không $\Omega_k \to \mathbb{C}$, nên $\dim \Omega_{k+1} = \dim \Omega_k - 1$. Do đó $\Omega_g = 0$. Các điểm này khác nhau, vì dạng được chọn cho $p_{k+1}$ triệt tiêu tại các điểm trước đó.

*Bước 2. Một tập mở trong ảnh.* Đặt $D_0 = p_1 + \dots + p_g$. Gần $D_0$, các tọa độ của $\operatorname{Sym}^g X$ là $(z_1, \dots, z_g)$ với các bản đồ $z_i$ tại $p_i$. Viết $\omega_j = h_{ij}(z_i) \, dz_i$ gần $p_i$. Theo @eq:ajac-derivative, đạo hàm của thành phần $j$ của $A_g$ theo $z_i$ tại $D_0$ là $h_{ij}(p_i)$. Một vectơ $t$ với $\sum_j h_{ij}(p_i) \, t_j = 0$ với mọi $i$ cho một dạng $\sum_j t_j \omega_j \in \Omega_g = 0$, nên $t = 0$. Vậy ma trận khả nghịch, và theo @thm:inverse-function, ảnh của $A_g$ chứa một tập mở $W$ với $A_g(D_0) \in W$.

*Bước 3. Mọi điểm.* Cho $x \in \operatorname{Jac} X$ là lớp của $v \in \mathbb{C}^g$. Với một số nguyên $N$ đủ lớn, điểm $A_g(D_0) + (v/N \bmod \Lambda)$ nằm trong $W$. Vậy nó bằng $A_g(D_1)$ với một ước hữu hiệu $D_1$ bậc $g$. Ước $E = N (D_1 - D_0) + g \, p_0$ có bậc $g$, và $A(E) = N \cdot (v/N \bmod \Lambda) = x$, vì $A(p_0) = 0$. Theo @thm:rroc-riemann-roch, $l(E) \geq g + 1 - g = 1$. Một $f \in L(E)$ khác không cho ước hữu hiệu $D = E + \operatorname{div} f$ bậc $g$. Theo @thm:ajac-abel, $A(\operatorname{div} f) = 0$, nên $A_g(D) = A(E) = x$.
:::

::: proposition prop:ajac-classes (Các lớp ước và đa tạp Jacobi) {lean="none: chứng minh dùng định lý Abel và định lý nghịch đảo Jacobi, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact. Ánh xạ $A$ cảm sinh một đẳng cấu nhóm $\operatorname{Cl}^0(X) \cong \operatorname{Jac} X$. Với $g \geq 1$ và một ước hữu hiệu $D$ bậc $g$, thớ của $A_g$ đi qua $D$ là hệ tuyến tính $|D|$. Nó có nhiều hơn một điểm khi và chỉ khi có một $\omega \in \Omega(X)$ khác không triệt tiêu trên $D$, tức là $\operatorname{div} \omega \geq D$.
:::

::: proof
Theo @thm:ajac-abel, $A$ được định nghĩa tốt và đơn ánh trên $\operatorname{Cl}^0(X)$. Khi $g = 0$, cả hai nhóm đều tầm thường. Với $g \geq 1$ và $x \in \operatorname{Jac} X$, lấy $D$ với $A_g(D) = x$. Khi đó $D - g \, p_0$ có bậc $0$ và có ảnh $x$. Hai ước hữu hiệu bậc $g$ có cùng ảnh qua $A_g$ đúng khi chúng tương đương tuyến tính. Nếu $l(D) = 1$ thì $|D| = \{D\}$. Nếu $l(D) \geq 2$ thì $|D|$ có nhiều hơn một điểm, vì hai hàm có cùng ước sai khác một thừa số hằng. Theo @thm:rroc-riemann-roch, $l(D) = 1 + l(K - D)$, và $l(K - D)$ là số chiều của không gian gồm các $\omega \in \Omega(X)$ với $\operatorname{div} \omega \geq D$, cùng với $0$.
:::

Ánh xạ $A_g$ không nhất thiết đơn ánh. Khi $g = 2$, các ước chính tắc hữu hiệu lập thành hệ $|K|$, một bản sao của $\mathbb{P}^1$ trong $\operatorname{Sym}^2 X$, vì $l(K) = 2$. Ánh xạ $A_2$ gửi toàn bộ $|K|$ tới một điểm. Trên $y^2 = x^5 - 1$, bản sao này gồm các cặp $p + \sigma(p)$.

## Giống 1

::: theorem thm:ajac-genus-one (Các mặt giống 1 là xuyến) {lean="none: chứng minh dùng định lý Abel và định lý nghịch đảo Jacobi, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $1$ với một $\omega \in \Omega(X)$ khác không và dàn chu kỳ $\Lambda$ của nó. Ánh xạ Abel-Jacobi $A \colon X \to \mathbb{C}/\Lambda$ là song chỉnh hình.
:::

::: proof
Ánh xạ $A$ chỉnh hình và đơn ánh theo @thm:ajac-embedding. Nó không phải là hằng, nên nó là toàn ánh theo @prop:rsurf-onto. Đạo hàm của nó khác $0$ tại mọi điểm, nên ánh xạ ngược là chỉnh hình.
:::

Theo @eq:ajac-change, các số $\tau$ của mọi cơ sở chính tắc của $X$ lập thành một quỹ đạo của $\operatorname{SL}_2(\mathbb{Z})$. Một ánh xạ song chỉnh hình chuyển cơ sở chính tắc thành cơ sở chính tắc, nên quỹ đạo này như nhau đối với các mặt song chỉnh hình. Vì $X \cong \mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$, hai mặt giống $1$ song chỉnh hình với nhau khi và chỉ khi chúng có cùng quỹ đạo. Định lý cũng cho một dàn ứng với mỗi đường bậc ba.

::: example ex:ajac-cubic (Dàn của một đường bậc ba)
Cho $a, b \in \mathbb{C}$ sao cho $4x^3 - ax - b$ có các nghiệm phân biệt, cho $X$ là mặt compact $y^2 = 4x^3 - ax - b$, và lấy $\omega = dx/y$ và $p_0 = \infty$. Cho $\Lambda$ là dàn các chu kỳ của $\omega$ và $z$ là tọa độ của $\mathbb{C}/\Lambda$. Theo @thm:ajac-genus-one, $x$ và $y$ là các hàm của $z$ trên $\mathbb{C}/\Lambda$, và $A^* dz = \omega$ cho $x'(z) = y$. Vậy $x'^2 = 4x^3 - ax - b$. Hàm $x$ có một cực điểm, cấp $2$, tại $z = 0$. Nó là hàm chẵn, vì $\sigma(x, y) = (x, -y)$ thỏa $\sigma^* \omega = - \omega$ và giữ cố định $\infty$. Thay $x = c z^{-2} + k + O(z^2)$ với $c \neq 0$ vào phương trình. Các số hạng chứa $z^{-6}$ cho $4c^2 = 4c^3$, nên $c = 1$. Các số hạng chứa $z^{-4}$ cho $0 = 12 k$. Vậy $x - \wp$ không có cực điểm và nhận giá trị $0$ tại $z = 0$. Nó bằng $0$, và theo @thm:ell-differential-equation, $x = \wp(z)$, $y = \wp'(z)$, $a = g_2(\Lambda)$ và $b = g_3(\Lambda)$. Nghịch đảo của phép tham số hóa là tích phân eliptic $z = \int_\infty^{(x, y)} dx/y$, sai khác các chu kỳ.
:::

::: check chk:ajac-inversion
1. Ước nào của $\operatorname{Sym}^3 \mathbb{C}$ có các tọa độ $s_1 = 3$, $s_2 = 3$, $s_3 = 1$? Ánh xạ thương $\mathbb{C}^3 \to \operatorname{Sym}^3 \mathbb{C}$ có đơn ánh gần một điểm nằm trên nó không?
2. Trong Bước 3 của chứng minh @thm:ajac-inversion, tại sao ta không lấy $D = E$?
3. Trên $y^2 = x^5 - 1$ với $p_0 = \infty$, tìm mọi ước hữu hiệu $D$ bậc $2$ với $A_2(D) = 0$.
:::
