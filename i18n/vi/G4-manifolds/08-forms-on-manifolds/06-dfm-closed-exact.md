---
title: Dạng đóng và dạng khớp
source: content/G4-manifolds/08-forms-on-manifolds/06-dfm-closed-exact.md
source_hash: "bbf1b61f"
translator: agent
reviewed_by: ""
---

Hãy đi một vòng quanh gốc tọa độ của mặt phẳng và theo dõi góc. Bạn trở về điểm xuất phát, nhưng góc đã tăng thêm $2\pi$. Hãy đi quanh một vòng không bao gốc tọa độ, và góc trở về giá trị ban đầu. @fig:dfm-angle cho thấy cả hai vòng. Dạng góc $d\theta$ có $d(d\theta) = 0$, nhưng nó không phải là vi phân của một hàm trên mặt phẳng bỏ đi gốc tọa độ. Khoảng cách giữa “đóng” và “khớp” đo các lỗ thủng của đa tạp.

::: figure fig:dfm-angle {fig=g4-dfm-angle width=1.0}
Dạng góc trên $\mathbb{R}^2 \setminus \{0\}$. (a) Các tia mức của góc $\theta$ tại các bội của $\pi/6$, cùng hai vòng kín. Vòng $A$ là elip $(0.2 + 1.3 \cos s, -0.1 + 0.9 \sin s)$ bao quanh gốc tọa độ. Vòng $B$ là đường tròn bán kính $0.5$ tâm $(1.6, 1.2)$, không đi quanh gốc tọa độ. (b) Góc được đo liên tục dọc theo mỗi vòng, như một hàm của $s \in [0, 2\pi]$. Dọc theo $A$ nó tăng thêm $2\pi$, là tích phân của $d\theta$ trên $A$. Dọc theo $B$ nó tăng lên, giảm xuống và trở về giá trị ban đầu, nên tích phân trên $B$ bằng $0$.
:::

## Đóng và khớp

Hai từ này là các từ của N2 (@def:closed-form, @def:exact-form), giờ đặt trên một đa tạp.

::: definition def:dfm-closed (Dạng đóng) {lean="none: định nghĩa dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Một dạng $\omega \in \Omega^k(M)$ là đóng nếu $d\omega = 0$.
:::

::: definition def:dfm-exact (Dạng khớp) {lean="none: định nghĩa dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Một dạng $\omega \in \Omega^k(M)$ với $k \ge 1$ là khớp nếu $\omega = d\eta$ với một $\eta \in \Omega^{k-1}(M)$ nào đó.
:::

Mỗi dạng khớp đều đóng, vì $d(d\eta) = 0$ theo @thm:dfm-dd-zero. Cả hai tính chất đều được bảo toàn qua kéo lùi: nếu $d\omega = 0$ thì $d(F^*\omega) = F^*(d\omega) = 0$, và nếu $\omega = d\eta$ thì $F^*\omega = d(F^*\eta)$, theo @thm:dfm-pullback-d. Mỗi $k$-dạng với $k = \dim M$ đều đóng, vì không có dạng khác không nào có bậc cao hơn. Vậy dạng diện tích $\omega$ của $S^2$ và dạng $d\theta \wedge d\varphi$ của $T^2$ là đóng. Một $0$-dạng đóng là một hàm với $df = 0$, tức là hằng trên mỗi thành phần liên thông của $M$.

Các dạng đóng bậc $k$ tạo thành một không gian vectơ, và các dạng khớp tạo thành một không gian con. Câu hỏi của mục này là khi nào hai không gian trùng nhau.

## Dạng góc

Dạng góc $d\theta = (-y \, dx + x \, dy)/(x^2 + y^2)$ trên $\mathbb{R}^2 \setminus \{0\}$ là đóng, và nó không khớp (@prop:tlie-angle-form). Kéo lùi của nó lên đường tròn $S^1$ là $1$-dạng $d\theta$ của đường tròn. Trên $S^1$ mọi $1$-dạng đều đóng, và ta có thể liệt kê các dạng đóng.

::: proposition prop:dfm-angle-form (Các dạng đóng của đường tròn) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\eta$ là một $1$-dạng trên $S^1$, và cho $c = \frac{1}{2\pi} \int_{S^1} \eta$, tích phân đường của @def:tlie-line-integral đi một vòng theo chiều $\theta$ tăng. Khi đó có một hàm trơn $f$ trên $S^1$, duy nhất sai khác một hằng số, với
$$ \eta = c \, d\theta + df . $$ {#eq:dfm-circle-forms}
Vậy $\eta$ là khớp khi và chỉ khi tích phân của nó bằng $0$, và $d\theta$ không khớp.
:::

::: proof
Vì $d\theta$ không có không điểm, $\eta = g \, d\theta$ với một hàm trơn $g$ trên $S^1$. Viết $\gamma(t) = (\cos t, \sin t)$. Khi đó $\int_{S^1} \eta = \int_0^{2\pi} g(\gamma(t)) \, dt$, và $\int_0^{2\pi} \big( g(\gamma(t)) - c \big) \, dt = 0$. Đặt $f(\gamma(t)) = \int_0^t \big( g(\gamma(s)) - c \big) \, ds$. Hàm dưới dấu tích phân có chu kỳ $2\pi$, và tích phân trên một chu kỳ bằng $0$. Vậy vế phải có chu kỳ $2\pi$, và $f$ là một hàm xác định tốt trên $S^1$. Nó trơn, vì $f \circ \gamma$ trơn và $\gamma$ có một nghịch đảo địa phương trơn gần mỗi điểm của $S^1$, một bản đồ góc. Khi đó $df = (g - c) \, d\theta$, và điều này cho @eq:dfm-circle-forms. Nếu $df_1 = df_2$, thì $f_1 - f_2$ là hằng, vì $S^1$ liên thông. Tích phân của $df$ trên vòng kín bằng $0$ theo @def:tlie-line-integral, nên $\eta$ là khớp khi và chỉ khi $c = 0$. Với chính $d\theta$, $c = 1$.
:::

Như vậy các $1$-dạng đóng của $S^1$ modulo các dạng khớp tạo thành một đường thẳng, sinh bởi lớp của $d\theta$. Số $c$ chính là số mà hình (b) của @fig:dfm-angle đọc được dọc theo một vòng. Trên xuyến $T^2 = S^1 \times S^1$, cùng lập luận đó, làm trên từng nhân tử, cho thấy $d\theta$ và $d\varphi$ là đóng và không tổ hợp $a \, d\theta + b \, d\varphi$ nào với $(a, b) \ne (0, 0)$ là khớp. Các tích phân trên hai đường tròn của xuyến cho $2\pi a$ và $2\pi b$. Chương 10 biến các phép đếm này thành đối đồng điều de Rham của $S^1$ và $T^2$.

## Dạng diện tích của mặt cầu

Dạng diện tích $\omega$ của $S^2$ là đóng. Nó là kéo lùi của một dạng đóng trên $\mathbb{R}^3 \setminus \{0\}$, là dạng thông lượng của trường $p/\lvert p \rvert^3$ của một điện tích điểm.

::: proposition prop:dfm-area-form-closed (Dạng diện tích là đóng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $r = \lvert p \rvert$, và cho $\sigma = \Phi / r^3$ trên $\mathbb{R}^3 \setminus \{0\}$, với $\Phi$ như trong @eq:dfm-area-form-r3.

1. $\sigma$ là đóng.
2. Kéo lùi của $\sigma$ lên $S^2$ là dạng diện tích $\omega$, và nó đóng.
3. Kéo lùi $h^*\omega$ theo ánh xạ Hopf $h \colon S^3 \to S^2$ là khớp trên $S^3$:
$$ h^*\omega = d\alpha , \qquad \alpha = -2 \, (x_1 \, dy_1 - y_1 \, dx_1 + x_2 \, dy_2 - y_2 \, dx_2) . $$ {#eq:dfm-hopf-exact}
:::

::: proof
Với 1, $d(r^{-3}) = -3 r^{-5} (x \, dx + y \, dy + z \, dz)$, và $(x \, dx + y \, dy + z \, dz) \wedge \Phi = r^2 \, dx \wedge dy \wedge dz$. Với $d\Phi = 3 \, dx \wedge dy \wedge dz$ từ @eq:dfm-d-phi, quy tắc tích cho
$$ d\sigma = -3 r^{-3} \, dx \wedge dy \wedge dz + 3 r^{-3} \, dx \wedge dy \wedge dz = 0 . $$
Với 2, $r = 1$ trên $S^2$, nên kéo lùi của $\sigma$ là kéo lùi của $\Phi$, và đó là $\omega$ theo @sec:dfm-forms. Nó đóng, vì là kéo lùi của một dạng đóng và vì là một dạng bậc cao nhất. Với 3, $d(x_j \, dy_j - y_j \, dx_j) = 2 \, dx_j \wedge dy_j$, nên $d\alpha = -4 (dx_1 \wedge dy_1 + dx_2 \wedge dy_2)$ trên $\mathbb{R}^4$. Kéo lùi của nó lên $S^3$ là $h^*\omega$ theo @eq:dfm-hopf-pullback.
:::

$\omega$ có khớp trên $S^2$ không? Nếu $\omega = d\eta$, thì định lý Stokes của Chương 9 cho $\int_{S^2} \omega = 0$. Nhưng diện tích của $S^2$ là $4\pi$. Vậy $\omega$ đóng nhưng không khớp, và mặt cầu có một lỗ thủng số chiều $2$, như mặt phẳng bỏ đi gốc tọa độ có một lỗ thủng số chiều $1$. Cùng lập luận đó cho thấy $\sigma$ không khớp trên $\mathbb{R}^3 \setminus \{0\}$. Phần 3 cho thấy ánh xạ Hopf xóa lỗ thủng: dạng đóng $\omega$ không khớp trên $S^2$ kéo lùi thành một dạng khớp trên $S^3$. Chương 10 chứng minh rằng mọi $2$-dạng đóng trên $S^3$ đều khớp.

## Bổ đề Poincaré {#sec:dfm-closed-exact-link-n2 link=N2}

Trên một tập mở hình sao của $\mathbb{R}^n$, mỗi $k$-dạng đóng với $k \ge 1$ đều khớp (@thm:poincare-lemma-forms). N2 phát biểu điều này với một toán tử nón $K$ lấy tích phân dọc theo các tia xuất phát từ tâm, và chứng minh trường hợp $k = 1$. Chương 10 chứng minh nó với mọi $k$ (@thm:drc-poincare-lemma). Vì mỗi điểm của một đa tạp có một bản đồ lên một quả cầu, một dạng đóng trên $M$ là khớp gần mỗi điểm. Vật cản đối với tính khớp trên toàn bộ $M$ mang tính toàn cục, như dạng góc và dạng diện tích cho thấy. Việc dán các nguyên hàm địa phương thất bại trong các ví dụ đó vì các nguyên hàm sai khác nhau những dạng đóng trên các phần giao, và các dạng này không nhất thiết khớp. Về các dạng của N2, xem [[closed-form|dạng đóng]] và [[exact-form|dạng khớp]].

::: check chk:dfm-closed-exact
1. $\eta = x \, dy - y \, dx$ có đóng trên $\mathbb{R}^2$ không? Kéo lùi của nó lên $S^1$ có khớp không?
2. Tìm một hàm $f$ trên $S^1$ với $\iota^*\big( (1 + x) \, d\theta \big) = d\theta + df$.
3. $x \, dy \wedge dz$ có khớp trên $\mathbb{R}^3$ không? Nếu có, hãy tìm một nguyên hàm.
:::
