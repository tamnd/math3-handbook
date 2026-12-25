---
title: "Đường cong chính tắc và đường cong phẳng"
source: content/G6-riemann-surfaces/08-algebraic-curves/06-acrv-canonical.md
source_hash: "ea5f490f"
translator: agent
reviewed_by: ""
---

Các phép nhúng cho đến giờ đều phụ thuộc vào một ước. Các vi phân chỉnh hình của một mặt giống $g \geq 2$ cho một ánh xạ vào không gian xạ ảnh mà không cần chọn gì.

## Ánh xạ chính tắc

::: definition def:acrv-canonical-map (Ánh xạ chính tắc) {lean="none: định nghĩa cần sự kiện hệ tuyến tính chính tắc không có điểm cơ sở, điều này dựa trên định lý Riemann-Roch, và các ánh xạ vào không gian xạ ảnh, và Mathlib không có cả hai"}
Cho $X$ là một mặt Riemann compact giống $g \geq 2$, và cho $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$. **Ánh xạ chính tắc của một mặt Riemann** $X$ là ánh xạ chỉnh hình
$$ \varphi_K \colon X \to \mathbb{P}^{g - 1} , \qquad \varphi_K(p) = (\omega_1(p) : \dots : \omega_g(p)) , $$ {#eq:acrv-canonical-map}
trong đó, trong một bản đồ $z$ gần $p$, vi phân $\omega_j = F_j \, dz$ được thay bởi $F_j$. Nếu $\varphi_K$ là một phép nhúng, ảnh của nó là một *đường cong chính tắc*.
:::

Một bản đồ khác nhân mọi $F_j$ với cùng một nhân tử, và theo @prop:rroc-canonical, các $F_j$ không có không điểm chung. Đặt $K = \operatorname{div} \omega$ với một $\omega \in \Omega(X)$ khác không. Khi đó $f \mapsto f \omega$ là một đẳng cấu từ $L(K)$ lên $\Omega(X)$, nên $\varphi_K$ là ánh xạ của hệ $|K|$ theo nghĩa của Mục 5.6. Hệ này không có điểm cơ sở. Một cơ sở khác làm $\varphi_K$ thay đổi bởi một ánh xạ tuyến tính.

::: theorem thm:acrv-canonical (Ánh xạ chính tắc) {lean="none: chứng minh dùng ánh xạ chính tắc và định lý Riemann-Roch, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g \geq 2$. Ánh xạ chính tắc là một phép nhúng khi và chỉ khi $X$ không siêu eliptic.
:::

::: proof
Vì $|K|$ không có điểm cơ sở, $\varphi_K$ là một phép nhúng khi và chỉ khi $l(K - p - q) = g - 2$ với mọi $p, q \in X$ (@prop:acrv-separate). Theo @thm:rroc-riemann-roch, $l(p + q) - l(K - p - q) = 3 - g$. Vậy điều kiện nói rằng $l(p + q) = 1$ với mọi $p, q$. Nếu điều kiện không đúng, có một hàm $f$ không là hằng trong $L(p + q)$. Bậc của nó là $1$ hoặc $2$, và nó không bằng $1$ theo @cor:brc-simple-pole, vì $g \neq 0$. Vậy $X$ siêu eliptic. Ngược lại, nếu $f$ có bậc $2$ và có các cực điểm $p, q$ thì $1, f \in L(p + q)$ và $l(p + q) \geq 2$.
:::

::: proposition prop:acrv-hyperelliptic-canonical (Trường hợp siêu eliptic) {lean="none: chứng minh dùng định lý về ánh xạ chính tắc, điều này dựa trên định lý Riemann-Roch mà Mathlib không có"}
Cho $X$ siêu eliptic, có giống $g \geq 2$, và cho $f$ là một hàm bậc $2$ trên $X$. Trong một cơ sở thích hợp của $\Omega(X)$,
$$ \varphi_K = (1 : f : f^2 : \dots : f^{g - 1}) . $$ {#eq:acrv-hyperelliptic-canonical}
Vậy $\varphi_K$ là $f$ hợp với phép nhúng $\mathbb{P}^1$ thành đường cong hữu tỉ chuẩn tắc bậc $g - 1$. Mọi hàm bậc $2$ khác trên $X$ đều có dạng $(af + b)/(cf + e)$ với $ae - bc \neq 0$.
:::

::: proof
Gọi $E$ là ước các cực điểm của $f$, có bậc $2$. Các hàm $1, f, \dots, f^{g - 1}$ nằm trong $L((g - 1) E)$ và độc lập, nên $l((g - 1) E) \geq g$. Theo @thm:rroc-riemann-roch, $l(K - (g - 1) E) = l((g - 1) E) - 2(g - 1) - 1 + g \geq 1$. Ước $K - (g - 1) E$ có bậc $0$, và một hàm khác không trong không gian $L$ của nó cho thấy ước này tương đương với một ước hữu hiệu bậc $0$. Vậy $K \sim (g - 1) E$, và $l((g - 1) E) = l(K) = g$. Như vậy $g$ hàm trên là một cơ sở của $L((g - 1) E)$. Hai ước tương đương cho cùng một ánh xạ, sai khác một ánh xạ tuyến tính, vì $L(D') = u L(D)$ với một hàm $u$. Điều này cho @eq:acrv-hyperelliptic-canonical, và khẳng định thứ hai là @ex:divl-rational-normal-curve.

Cho $f'$ là một hàm bậc $2$ khác. Các thớ của $f$ và của $f'$ đều là các thớ của $\varphi_K$, nên $f' = m \circ f$ với một song ánh $m$ của $\mathbb{P}^1$. Gần một điểm của $\mathbb{P}^1$ không là điểm rẽ nhánh của $f$, ánh xạ $m$ là $f'$ hợp với một nghịch đảo địa phương của $f$, nên nó chỉnh hình. Nó là một đồng phôi, vì $f$ và $f'$ mở và liên tục. Vậy các điểm kỳ dị còn lại của nó là khử được, và $m$ là một tự đẳng cấu của $\mathbb{P}^1$ (@thm:rsurf-automorphisms).
:::

Với $g = 2$, không gian đích là $\mathbb{P}^1$, và $\varphi_K$ là một hàm bậc $2$. Vậy mỗi mặt giống $2$ đều siêu eliptic, như trong @prop:rroc-genus-two. Với $y^2 = h(x)$, cơ sở là $x^j \, dx/y$ với $0 \leq j \leq g - 1$ (@prop:sdf-hyperelliptic-differentials). Với $g = 3$, ảnh là một đường cônic, được phủ hai lần (@fig:acrv-canonical-hyperelliptic).

::: figure fig:acrv-canonical-hyperelliptic {fig=g6-acrv-canonical-hyperelliptic width=0.8}
Ánh xạ chính tắc của $y^2 = - (x^2 - 1)(x^2 - 4)(x^2 - 9)(x^2 - 16)$, có giống $3$, vẽ cho các điểm thực. Phía trên là đường cong thực với bốn ôvan của nó; trục $y$ được nén lại. Phía dưới là ảnh $(1 : x : x^2)$, một đường cônic. Hai điểm có cùng $x$ đi tới cùng một điểm của đường cônic. Các cung đậm là ảnh của các ôvan.
:::

::: proposition prop:acrv-genus-three (Giống 3) {lean="none: chứng minh dùng định lý về ánh xạ chính tắc, điều này dựa trên định lý Riemann-Roch mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $3$ không siêu eliptic. Ánh xạ chính tắc của nó là một ánh xạ song chỉnh hình lên một đường cong phẳng xạ ảnh trơn bậc $4$.
:::

::: proof
Theo @thm:acrv-canonical, $\varphi_K \colon X \to \mathbb{P}^2$ là một phép nhúng. Cho $L_0, L_1$ là các dạng tuyến tính không có không điểm chung trên $\varphi_K(X)$. Theo phần 3 của @thm:divl-linear-system-map, chúng đến từ các $f_0, f_1 \in L(K)$ sao cho các ước hữu hiệu $D_j = \operatorname{div} f_j + K$ không có điểm chung. Vậy $D_0$ là ước các cực điểm của $L_1/L_0 = f_1/f_0$, và bậc của hàm này là $\deg K = 4$. Khẳng định là @lem:acrv-plane-image.
:::

## Đường cong phẳng trơn

Chương 2 đã tìm giống của một đường cong phẳng trơn bằng cách đếm các điểm rẽ nhánh. Ước chính tắc cho một cách nhìn thứ hai. Cho $C$ là một đường cong phẳng xạ ảnh trơn $F = 0$ bậc $d$ với các tọa độ thuần nhất $(x : y : z)$. Cho $L = 0$ là một đường thẳng, với $L$ không bằng $0$ trên toàn bộ $C$. Ước $H$ của nó trên $C$ có tại mỗi điểm hệ số bằng cấp không điểm của $L/L'$, trong đó $L'$ là một dạng tuyến tính khác $0$ tại điểm đó.

::: proposition prop:acrv-plane-genus (Ước chính tắc của một đường cong phẳng) {lean="none: chứng minh dùng các vi phân trên một đường cong phẳng và phép chuẩn hóa của một đường cong phẳng, mà Mathlib không có"}
Cho $C$ là một đường cong phẳng xạ ảnh trơn bậc $d$, và cho $H$ là ước của một đường thẳng. Khi đó $\deg H = d$, và $(d - 3) H$ là một ước chính tắc. Vậy giống $g$ của $C$ thỏa mãn $2g - 2 = d(d - 3)$, tức là
$$ g = \frac{(d - 1)(d - 2)}{2} . $$ {#eq:acrv-plane-genus}
:::

::: proof
Ước của hai đường thẳng sai khác nhau ước của $L_1/L_2$, nên ta có thể lấy đường thẳng bất kỳ. Chọn tọa độ sao cho $(0 : 1 : 0) \notin C$, và cho $H$ là ước của $z = 0$. Khi đó $f(x, y) = F(x, y, 1)$ có bậc $d$ theo $y$, với hệ số cao nhất là hằng số. Hàm $x$ trên $C$ có bậc $d$. Tại những nơi $z = 0$ ta có $x \neq 0$, nên $H$ là ước các cực điểm của $x$, và $\deg H = d$. Đặt $\omega = dx/f_y$. Hàm $f_y$ không bằng $0$ trên toàn bộ $C$, vì $d$ giá trị của $y$ trên một $x$ tổng quát khác nhau. Vậy $\omega$ xác định và khác $0$.

*Các điểm có $z \neq 0$.* Từ $f_x \, dx + f_y \, dy = 0$ ta cũng có $\omega = - dy/f_x$. Tại những nơi $f_y \neq 0$, $x$ là một bản đồ. Tại những nơi $f_x \neq 0$, $y$ là một bản đồ. Vậy ở đây $\omega$ không có không điểm và không có cực điểm.

*Các điểm có $z = 0$.* Ở đây $x \neq 0$, và ta dùng $u = 1/x$, $v = y/x$ và $\hat{f}(u, v) = F(1, v, u)$. Từ $f(x, y) = x^d \hat{f}(u, v)$ ta được $f_y = x^{d - 1} \hat{f}_v$, và $dx = - du/u^2$. Vậy $\omega = - u^{d - 3} \, du/\hat{f}_v$. Như trên, $du/\hat{f}_v$ không có không điểm và không có cực điểm. Hàm $u = z/x$ có cấp $H(p)$ tại mỗi điểm $p$ như vậy. Vậy $\operatorname{div} \omega = (d - 3) H$. Bậc của nó là $2g - 2$ theo @thm:sdf-degree.
:::

Đây là **công thức giống cho đường cong phẳng**. Các giá trị với $d = 1, 2, 3, 4, 5, 6$ là $0, 0, 1, 3, 6, 10$.

::: proposition prop:acrv-not-plane (Giống 2 không phẳng) {lean="none: chứng minh dùng giống của một đường cong phẳng trơn, mà Mathlib không có"}
Không có mặt Riemann compact giống $2$ nào song chỉnh hình với một đường cong phẳng xạ ảnh trơn.
:::

::: proof
Với $d = 1$, giống bằng $0$. Với $d \geq 2$, số $(d - 1)(d - 2)/2$ tăng theo $d$, và nó nhảy từ $1$ tại $d = 3$ lên $3$ tại $d = 4$.
:::

Với $d = 4$, ước $H$ là ước chính tắc. Các hàm $x, y, 1$ trong $L(H)$ độc lập, vì $C$ không nằm trên đường thẳng nào, và $l(H) = 3$. Vậy phép bao hàm $C \to \mathbb{P}^2$ là ánh xạ chính tắc trong một cơ sở thích hợp: mỗi đường bậc bốn phẳng trơn là đường cong chính tắc của chính nó. Theo @thm:acrv-canonical, nó không siêu eliptic. Vậy các mặt giống $3$ không siêu eliptic chính là các đường bậc bốn phẳng trơn.

::: example ex:acrv-klein-canonical (Các vi phân của đường bậc bốn Klein)
Với $f = x^3 y + y^3 + x$, các vi phân chỉnh hình là $P \, dx/f_y$ với $\deg P \leq 1$ (@prop:rroc-plane-differentials). Với $f_y = x^3 + 3 y^2$, cơ sở $\omega_1 = x \, dx/f_y$, $\omega_2 = y \, dx/f_y$, $\omega_3 = dx/f_y$ cho $\varphi_K = (x : y : 1)$. Vậy các tọa độ thuần nhất là ba vi phân, sai khác một nhân tử chung. Đường thẳng $x = 0$ cắt đường cong tại những nơi $y^3 z = 0$. Gần $(0 : 0 : 1)$ ta có $x = - y^3 + \cdots$, và gần $(0 : 1 : 0)$ tọa độ $x$ là một bản đồ. Vậy $\operatorname{div} \omega_1 = 3 (0 : 0 : 1) + (0 : 1 : 0)$, có bậc $4 = 2g - 2$. Một tự đẳng cấu của mặt tác động lên $\Omega(X)$ bởi một ánh xạ tuyến tính khả nghịch. Vậy mỗi tự đẳng cấu của đường bậc bốn Klein là thu hẹp của một ánh xạ tuyến tính của $\mathbb{P}^2$.
:::

## Đường cong phẳng có điểm kỳ dị

Cho $F$ là một đa thức thuần nhất bất khả quy bậc $d$ theo $x, y, z$, và cho $C$ là tập không điểm của nó trong $\mathbb{P}^2$. Một điểm của $C$ là kỳ dị nếu $\nabla F = 0$ tại đó. Ta giả sử $f(x, y) = F(x, y, 1)$ có bậc dương theo $y$; điều này đúng sau một phép đổi tọa độ tuyến tính. Cho $X$ là mặt compact của $f$ từ @thm:brc-algebraic-function, và đặt $\nu = (x : y : 1) \colon X \to \mathbb{P}^2$. Cặp gồm $X$ và $\nu$ là *phép chuẩn hóa* của $C$.

::: lemma lem:acrv-normalization (Phép chuẩn hóa) {lean="none: chứng minh dùng định lý rằng một mặt Riemann compact là một đường cong đại số, mà Mathlib không có"}
Ảnh của $\nu$ là $C$, và $\nu$ đơn ánh ngoài một tập hữu hạn. Trên một điểm $q \in C$ không kỳ dị có đúng một điểm của $X$. Ánh xạ $\nu$ biến một lân cận của điểm đó một cách song chỉnh hình lên một lân cận của $q$ trong $C$.
:::

::: proof
Trên $X$ ta có $F(x, y, 1) = 0$, nên $\nu(X) \subseteq C$. Cho $G$ là một đa thức thuần nhất triệt tiêu trên $\nu(X)$. Theo @thm:acrv-primitive, $f$ chia hết $G(x, y, 1)$. Vì $z$ không chia hết $F$, $F$ chia hết $G$. Vậy $G$ triệt tiêu trên $C$. Theo phần 1 của @thm:acrv-algebraic, $C \subseteq \nu(X)$. Ngoài hữu hạn điểm của $X$, một điểm được xác định bởi các giá trị $(x, y)$ của nó.

Gần một điểm $q$ không kỳ dị, $C$ là một mặt Riemann theo @thm:rsurf-affine-curve, áp dụng trong một bản đồ afin. Gần một điểm $p$ nằm trên $q$, ánh xạ $\nu$ chỉnh hình vào mặt đó và không là hằng, nên ảnh của nó chứa một lân cận của $q$. Nếu có hai điểm nằm trên $q$, hoặc nếu $\nu$ có bội ít nhất $2$ tại $p$, thì vô số điểm của $C$ sẽ có hai nghịch ảnh.
:::

Trường $\mathcal{M}(X)$ được sinh bởi các thương của các tọa độ, nên theo @thm:acrv-equivalence, các tọa độ khác cho một mặt song chỉnh hình. Bao đóng của một đường cong $y^2 = h(x)$ cho thấy các điểm kỳ dị có thể làm giống giảm xuống dưới $(d - 1)(d - 2)/2$. Để đo phần mất đi, ta so sánh hai vành hàm gần một điểm kỳ dị.

::: definition def:acrv-delta (Số δ của một điểm) {lean="none: định nghĩa đếm các điểm của phép chuẩn hóa nằm trên một điểm kỳ dị, và Mathlib không có phép chuẩn hóa của một đường cong phẳng như một mặt Riemann"}
Cho $q \in C$, cho $p_1, \dots, p_r$ là các điểm của $X$ nằm trên $q$, và cho $a, b$ là các tọa độ afin của $\mathbb{P}^2$ có tâm tại $q$. Gọi $\tilde{\mathcal{O}}$ là vành các bộ $r$ phần tử $(h_1, \dots, h_r)$, trong đó $h_i$ là một mầm tại $p_i$ của một hàm chỉnh hình trên $X$. Gọi $\mathcal{O} \subseteq \tilde{\mathcal{O}}$ là vành con gồm các bộ mầm của $H(a, b) \circ \nu$ tại các $p_i$, với mọi chuỗi lũy thừa hội tụ $H$ theo hai biến. Khi đó
$$ \delta_q = \dim_{\mathbb{C}} \tilde{\mathcal{O}}/\mathcal{O} . $$ {#eq:acrv-delta}
:::

Tại một điểm không kỳ dị, $a$ hoặc $b$ là một bản đồ tại điểm duy nhất $p_1$, nên $\delta_q = 0$. Một *điểm nút* là một điểm $q$ có hai điểm $p_1, p_2$ của $X$ nằm trên nó, sao cho $\nu$ là một phép dìm tại cả hai điểm và hai tiếp tuyến khác nhau.

::: proposition prop:acrv-nodes (Điểm nút) {lean="none: chứng minh dùng số delta của một điểm và giống của một đường cong phẳng, mà Mathlib không có"}
Một điểm nút có $\delta_q = 1$. Nếu mọi điểm kỳ dị của $C$ đều là điểm nút, và có $k$ điểm như vậy, thì $X$ có giống $(d - 1)(d - 2)/2 - k$.
:::

::: proof
*Số $\delta$.* Chọn $a, b$ sao cho tiếp tuyến tại $p_1$ là $b = 0$ và tiếp tuyến tại $p_2$ là $a = 0$. Gần $p_1$, ảnh là một đồ thị $b = \beta(a)$ với $\beta'(0) = 0$, và gần $p_2$ nó là $a = \alpha(b)$ với $\alpha'(0) = 0$. Theo định lý hàm ngược, $a_1 = a - \alpha(b)$ và $b_1 = b - \beta(a)$ là các tọa độ chỉnh hình của $\mathbb{C}^2$ gần $0$. Các chuỗi lũy thừa theo $a, b$ chính là các chuỗi lũy thừa theo $a_1, b_1$. Gần $p_1$ ta có $b_1 = 0$, và $a_1$ là một bản đồ. Gần $p_2$ ta có $a_1 = 0$, và $b_1$ là một bản đồ. Vậy một cặp $(h_1, h_2)$ với $h_1(p_1) = h_2(p_2) = c$ là cặp ứng với $H = h_1(a_1) + h_2(b_1) - c$. Mỗi cặp trong $\mathcal{O}$ có giá trị bằng nhau tại $p_1$ và $p_2$. Vậy $\mathcal{O}$ được cho bởi một điều kiện tuyến tính, và $\delta_q = 1$.

*Giống.* Chọn tọa độ sao cho $(0 : 1 : 0) \notin C$, không có điểm nút nào nằm trên $z = 0$, và không có tiếp tuyến nào của một nhánh tại một điểm nút đi qua $(0 : 1 : 0)$. Đặt $\omega = dx/f_y$ trên $X$. Theo @lem:acrv-normalization, chứng minh của @prop:acrv-plane-genus vẫn đúng tại các điểm của $X$ không nằm trên các điểm nút. Hàm $x$ có bậc $d$ trên $X$, nên các điểm này đóng góp $d(d - 3)$ vào bậc của $\operatorname{div} \omega$. Cho $p_1, p_2$ nằm trên điểm nút $(x_0, y_0)$. Tại đó $x$ là một bản đồ tại cả hai điểm, và gần chúng ta có $y = y_1(x)$ và $y = y_2(x)$ với $y_1'(x_0) \neq y_2'(x_0)$. Với $t$ gần $x_0$, cho $p_1(t), \dots, p_d(t)$ là các điểm nằm trên $t$. Khi đó
$$ f(t, T) = A \prod_{i = 1}^d (T - y(p_i(t))) $$ {#eq:acrv-node-product}
với một hằng số $A \neq 0$, đúng với $t$ tổng quát theo định nghĩa của $X$ và với mọi $t$ do tính liên tục. Vậy tại $T = y_1(t)$ ta có $f_y = A (y_1(t) - y_2(t)) \prod_{i \geq 3} (y_1(t) - y(p_i(t)))$. Nhân tử thứ nhất có một không điểm đơn tại $x_0$. Các nhân tử còn lại khác $0$ tại đó, vì chỉ có $p_1$ và $p_2$ nằm trên điểm nút. Vậy $\omega$ có một cực điểm đơn tại $p_1$, và tương tự tại $p_2$. Do đó $2g - 2 = d(d - 3) - 2k$.
:::

Chẳng hạn, đường bậc ba $y^2 = x^3 + x^2$ của @fig:acrv-projection có một điểm nút, và phép chuẩn hóa của nó là $\mathbb{P}^1$, có giống $1 - 1 = 0$.

Với mọi đường cong phẳng bất khả quy $C$ bậc $d$, các số $\delta_q$ hữu hạn, và
$$ g = \frac{(d - 1)(d - 2)}{2} - \sum_{q} \delta_q , $$ {#eq:acrv-delta-genus}
trong đó tổng lấy trên các điểm kỳ dị. Ta phát biểu công thức tổng quát này mà không chứng minh; nó thường được gọi là công thức Noether [@kirwan1992]. @alg:acrv-genus dùng công thức này. Trong ví dụ tiếp theo, $\delta$ được tính ra và giống đã biết, nên có thể kiểm tra công thức.

::: proposition prop:acrv-hyperelliptic-closure (Bao đóng của một mặt giống 2)
Bao đóng xạ ảnh $C$: $y^2 z^3 = x^5 - z^5$ của đường cong $y^2 = x^5 - 1$ có một điểm kỳ dị duy nhất, $q = (0 : 1 : 0)$. Có đúng một điểm của $X$ nằm trên nó, và $\delta_q = 4$.
:::

::: proof
Đặt $F = y^2 z^3 - x^5 + z^5$. Khi đó $F_x = -5 x^4$, $F_y = 2 y z^3$ và $F_z = 3 y^2 z^2 + 5 z^4$. Tại một không điểm chung ta có $x = 0$. Nếu $z \neq 0$ thì $y = 0$ và $F_z = 5 z^4 \neq 0$. Vậy $z = 0$, và điểm đó là $q$, một điểm nằm trên $C$. Phép chuẩn hóa $X$ là mặt của $y^2 = x^5 - 1$, và chỉ có $\infty$ nằm trên $q$.

Các tọa độ afin tại $q$ là $a = x/y$ và $b = z/y = 1/y$. Tại $\infty$, chúng có cấp $-2 + 5 = 3$ và $5$. Đơn thức $a^i b^j$ có cấp $3i + 5j$. Các cấp này là
$$ 0, \ 3, \ 5, \ 6, \ 8, \ 9, \ 10, \ 11, \dots , $$ {#eq:acrv-semigroup}
tức mọi số nguyên $m \geq 0$ trừ $1, 2, 4, 7$. Gọi $\tilde{\mathcal{O}}_8$ là không gian các mầm tại $\infty$ có cấp ít nhất $8$.

*Bao hàm $\tilde{\mathcal{O}}_8 \subseteq \mathcal{O}$.* Cho $s$ là một bản đồ tại $\infty$ với $s^3 = a$. Sắp các số mũ của một chuỗi lũy thừa theo $s$ theo số dư của chúng modulo $3$, ta thấy mỗi mầm trong $\tilde{\mathcal{O}}_8$ có dạng $A_1(a) s^8 + A_2(a) s^9 + A_3(a) s^{10}$ với các chuỗi lũy thừa hội tụ $A_i$. Các mầm $e_1 = ab$, $e_2 = a^3$, $e_3 = b^2$ trong $\mathcal{O}$ có cấp $8, 9, 10$. Viết chúng dưới dạng này. Ma trận của chín hệ số là ma trận tam giác tại $a = 0$, với đường chéo khác không. Vậy nó có một ma trận nghịch đảo mà các phần tử là các chuỗi lũy thừa hội tụ theo $a$. Do đó $s^8, s^9, s^{10}$ là các tổ hợp của $e_1, e_2, e_3$ với các hệ số như vậy, và chúng nằm trong $\mathcal{O}$.

*Số chiều.* Không gian $\tilde{\mathcal{O}}/\tilde{\mathcal{O}}_8$ có số chiều $8$. Ảnh của $\mathcal{O}$ trong đó được sinh bởi các đơn thức có cấp nhỏ hơn $8$, tức là $1, a, b, a^2$. Các cấp $0, 3, 5, 6$ của chúng khác nhau, nên chúng độc lập. Vậy $\delta_q = 8 - 4 = 4$.
:::

::: lean prop:acrv-hyperelliptic-closure
:::

Bậc là $5$, và @eq:acrv-delta-genus cho $6 - 4 = 2$, giống đã biết của $X$. Ở đây $\delta$ là số các *khoảng trống* $1, 2, 4, 7$ trong @eq:acrv-semigroup. Phương trình gần $q$ là $b^3 = a^5 - b^5$, và điểm lùi $b^3 = a^5$ có cùng $\delta$ (@exr:acrv-cusp).

::: algorithm alg:acrv-genus (Giống của một đường cong phẳng)
Đầu vào: bậc $d \geq 1$ của một đường cong phẳng bất khả quy $C$, và các số $\delta_q$ tại các điểm kỳ dị của nó.

Đầu ra: giống của phép chuẩn hóa của $C$, hoặc một lỗi.

1. Đặt $g = (d - 1)(d - 2)/2$.
2. Với mỗi điểm kỳ dị $q$, trừ $\delta_q$ khỏi $g$.
3. Nếu $g < 0$, báo lỗi: không có đường cong bất khả quy nào có các dữ liệu này. Nếu không, xuất $g$.
:::

::: lean alg:acrv-genus
:::

*Tính đúng đắn.* Đây là @eq:acrv-delta-genus, được chứng minh ở đây cho các đường cong mà mọi điểm kỳ dị đều là điểm nút, và được trích dẫn trong trường hợp tổng quát. Hàm `Genus` trong gói `curves` thực hiện thuật toán này.

::: check chk:acrv-canonical
1. Với $y^2 = x^7 - 1$, viết ánh xạ chính tắc, và tìm các điểm tại đó nó không là một phép dìm.
2. Một đường cong phẳng bậc $4$ có ba điểm nút và không có điểm kỳ dị nào khác, và đa thức của nó bất khả quy. Giống của phép chuẩn hóa của nó bằng bao nhiêu?
3. Tìm $\operatorname{div} \omega_2$ cho đường bậc bốn Klein.
:::
