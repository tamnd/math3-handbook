---
title: Các phương trình Maxwell
source: content/G4-manifolds/08-forms-on-manifolds/07-dfm-maxwell.md
source_hash: "c2897134"
translator: agent
reviewed_by: ""
---

Một trường điện $E$ và một trường từ $B$ trong không gian là hai trường vectơ trên $\mathbb{R}^3$ thay đổi theo thời gian $t$. Bốn phương trình Maxwell liên hệ chúng với mật độ điện tích $\rho$ và mật độ dòng điện $J$. Trong giải tích vectơ, bốn phương trình trông khác nhau. Trong ngôn ngữ các dạng, $E$ và $B$ là một $2$-dạng duy nhất trên $\mathbb{R}^4$, và bốn phương trình trở thành hai: $dF = 0$ và $d{\star}F = j$. @fig:dfm-maxwell cho thấy dạng này dưới dạng một bảng, cùng đạo hàm của nó.

Ta dùng hệ đơn vị trong đó tốc độ ánh sáng và các hằng số của chân không bằng $1$. Các tọa độ của $\mathbb{R}^4$ là $(t, x, y, z)$, và $E \cdot dx$ là ký hiệu cho $E_x \, dx + E_y \, dy + E_z \, dz$.

::: figure fig:dfm-maxwell {fig=g4-dfm-maxwell width=1.0}
Dạng trường điện từ. (a) Các thành phần $F_{\mu\nu} = F(e_\mu, e_\nu)$ của $F$ trong @eq:dfm-maxwell-form, xếp thành một bảng $4 \times 4$ phản đối xứng theo thứ tự $(t, x, y, z)$. Hàng và cột của $t$ chứa trường điện $E$, và khối của $x$, $y$, $z$ chứa trường từ $B$. (b) Bốn thành phần của $3$-dạng $dF$. Hệ số của $dx \wedge dy \wedge dz$ là $\operatorname{div} B$, và các hệ số của $dy \wedge dz \wedge dt$, $dz \wedge dx \wedge dt$ và $dx \wedge dy \wedge dt$ là các thành phần của $\operatorname{curl} E + \partial_t B$.
:::

## Trường như một 2-dạng

Trong @sec:dfm-exterior-derivative, một trường vectơ $B$ trên $\mathbb{R}^3$ cho dạng thông lượng $\Phi_B$, và một trường vectơ $E$ cho dạng công $\omega_E = E \cdot dx$. Thông lượng của $B$ qua một mặt nhỏ và công của $E$ dọc theo một đường đi nhỏ là những gì các dụng cụ đo được. Trên $\mathbb{R}^4$, hai dạng này gộp thành một dạng.

**Dạng trường điện từ** của các trường $E$ và $B$ là $2$-dạng trên $\mathbb{R}^4$
$$ F = B_x \, dy \wedge dz + B_y \, dz \wedge dx + B_z \, dx \wedge dy + (E \cdot dx) \wedge dt . $$ {#eq:dfm-maxwell-form}
Sáu thành phần của nó là ba thành phần của $B$ và ba thành phần của $E$, như trong hình (a) của @fig:dfm-maxwell. Không gian $\Lambda^2((\mathbb{R}^4)^*)$ có số chiều $\binom{4}{2} = 6$ theo @prop:dfm-wedge-basis, nên mỗi $2$-dạng trên $\mathbb{R}^4$ là dạng trường của đúng một cặp $(E, B)$. Một phép đổi tọa độ không gian và thời gian tác động lên $F$ bằng kéo lùi, và nó trộn $E$ với $B$. Một người quan sát đang chuyển động thấy một phần của một trường điện thuần túy như một trường từ.

::: proposition prop:dfm-maxwell (Các phương trình Maxwell thuần nhất)
Cho $E$ và $B$ là các trường trơn trên một tập mở của $\mathbb{R}^4$, và cho $F$ là dạng trường của chúng. Khi đó
$$ dF = (\operatorname{div} B) \, dx \wedge dy \wedge dz + \sum_{\mathrm{cyc}} (\operatorname{curl} E + \partial_t B)_x \, dy \wedge dz \wedge dt , $$ {#eq:dfm-maxwell-df}
trong đó tổng chạy qua các hoán vị vòng $(x, y, z)$, $(y, z, x)$ và $(z, x, y)$. Vậy $dF = 0$ khi và chỉ khi
$$ \operatorname{div} B = 0 , \qquad \operatorname{curl} E + \partial_t B = 0 . $$
:::

::: proof
Trong $d(B_x \, dy \wedge dz)$, từ $dB_x$ chỉ còn lại $\partial_x B_x \, dx$ và $\partial_t B_x \, dt$. Số hạng thứ nhất cho $\partial_x B_x \, dx \wedge dy \wedge dz$. Số hạng thứ hai cho $\partial_t B_x \, dt \wedge dy \wedge dz = \partial_t B_x \, dy \wedge dz \wedge dt$, vì chuyển $dt$ qua hai nhân tử không làm đổi dấu. Trong $d(E_x \, dx \wedge dt)$ chỉ còn lại $\partial_y E_x$ và $\partial_z E_x$. Chúng cho $-\partial_y E_x \, dx \wedge dy \wedge dt$ và $\partial_z E_x \, dz \wedge dx \wedge dt$. Điều tương tự đúng với các hoán vị vòng. Gom hệ số của $dy \wedge dz \wedge dt$ cho $\partial_y E_z - \partial_z E_y + \partial_t B_x$, thành phần $x$ của $\operatorname{curl} E + \partial_t B$. Các hệ số khác được tính theo cùng cách. Bốn $3$-dạng cơ sở là độc lập, và điều này cho khẳng định cuối.
:::

Phương trình thứ nhất nói rằng không có từ tích. Phương trình thứ hai là định luật Faraday: một trường từ thay đổi theo thời gian sinh ra một trường điện chạy quanh một vòng. Chứng minh này là @eq:dfm-grad-curl-div trong bốn chiều.

## Toán tử sao và các nguồn

Hai phương trình còn lại cần đến mêtric của không gian và thời gian. Mêtric Minkowski $-dt^2 + dx^2 + dy^2 + dz^2$ có toán tử sao Hodge riêng của nó, định nghĩa bởi $\alpha \wedge \star\beta = \langle \alpha, \beta \rangle \, \mathrm{vol}$ với $\mathrm{vol} = dt \wedge dx \wedge dy \wedge dz$ và $\langle dt, dt \rangle = -1$. Mêtric này không xác định dương, nên định nghĩa này mở rộng @def:wedge-hodge-star của A2 cho một tích trong. Trên các $2$-dạng của $\mathbb{R}^4$, nó là ánh xạ tuyến tính với
$$ {\star}(dy \wedge dz) = -\, dx \wedge dt , \qquad {\star}(dx \wedge dt) = dy \wedge dz , $$ {#eq:dfm-minkowski-star}
và tương tự với các hoán vị vòng. Vậy ${\star}F$ là $F$ với $E$ được thay bởi $-B$ và $B$ được thay bởi $E$, và ${\star}{\star}F = -F$. Điện tích và dòng điện gộp thành $3$-dạng
$$ j = \rho \, dx \wedge dy \wedge dz - (J_x \, dy \wedge dz + J_y \, dz \wedge dx + J_z \, dx \wedge dy) \wedge dt . $$
Theo @eq:dfm-maxwell-df với $E$ và $B$ được thay thế như vậy, $d{\star}F$ có hệ số $\operatorname{div} E$ tại $dx \wedge dy \wedge dz$, và các thành phần của $\partial_t E - \operatorname{curl} B$ tại ba phần tử còn lại. Vậy $d{\star}F = j$ là cặp phương trình
$$ \operatorname{div} E = \rho , \qquad \operatorname{curl} B - \partial_t E = J . $$
Đây là định luật Gauss và định luật Ampère với hiệu chỉnh của Maxwell. Vì $d^2 = 0$, phương trình $d{\star}F = j$ buộc $dj = 0$. Một phép tính ngắn cho
$$ dj = -(\partial_t \rho + \operatorname{div} J) \, dx \wedge dy \wedge dz \wedge dt , $$ {#eq:dfm-charge}
nên $dj = 0$ là định luật bảo toàn điện tích, $\partial_t \rho + \operatorname{div} J = 0$. Số hạng $\partial_t E$, dòng điện dịch của Maxwell, làm cho các phương trình tương thích với định luật này. Ông đưa nó vào trong các năm 1861 và 1862, ở Phần III của bài “On Physical Lines of Force”, từ một mô hình cơ học của môi trường.

Một điện tích điểm tĩnh $q$ tại gốc tọa độ có trường $E = q \, p / (4\pi r^3)$ và $B = 0$. Tại một thời điểm cố định, phần không gian của ${\star}F$ là dạng thông lượng của $E$, tức là $q \sigma / 4\pi$ với $\sigma$ là dạng đóng của @prop:dfm-area-form-closed. Tích phân của nó trên mỗi mặt cầu tâm gốc tọa độ bằng $q$, do diện tích $4\pi$ của $S^2$.

## Thế {#sec:dfm-maxwell-link-n2 link=N2}

Trên toàn bộ $\mathbb{R}^4$, vốn là hình sao, dạng đóng $F$ là khớp theo @thm:poincare-lemma-forms. Vậy $F = dA$ với một $1$-dạng $A$, gọi là thế. Viết $A = -\phi \, dt + A_x \, dx + A_y \, dy + A_z \, dz$, với một hàm $\phi$ và một trường $\vec{A} = (A_x, A_y, A_z)$. Khi đó
$$ dA = \Phi_{\operatorname{curl} \vec{A}} + \big( (-\nabla\phi - \partial_t \vec{A}) \cdot dx \big) \wedge dt , $$
nên $B = \operatorname{curl} \vec{A}$ và $E = -\nabla\phi - \partial_t \vec{A}$. Đây là thế vô hướng và [[vector-potential|thế vectơ]] của N2. Thế không duy nhất. Với mỗi hàm $f$ trên $\mathbb{R}^4$, thế $A + df$ cho cùng một trường, vì $d(df) = 0$. Phép thay đổi $A$ này là một phép biến đổi chuẩn. Gói kiểm tra cả $dF = 0$ với $F = dA$ lẫn sự tự do chuẩn trong $20$ phép thử của nó.

Trên một tập mở không phải hình sao, một $F$ đóng không nhất thiết có thế. Một đơn cực từ cường độ $g$ tại gốc tọa độ sẽ có $B = g \, p / r^3$ và $E = 0$. Khi đó $F = g \sigma$ trên $(\mathbb{R}^3 \setminus \{0\}) \times \mathbb{R}$, đóng nhưng không khớp, theo @sec:dfm-closed-exact. Trong vật lý, một trường như vậy được mô tả bởi hai thế, mỗi thế xác định ngoài một nửa của trục $z$, được dán trên phần giao bằng một phép biến đổi chuẩn.

::: check chk:dfm-maxwell
1. Viết dạng trường $F$ của các trường hằng $E = (0, 0, 1)$ và $B = (0, 0, 2)$. $dF = 0$ không?
2. Tìm một thế $A$ cho $F = 2 \, dx \wedge dy$, trường từ hằng $B = (0, 0, 2)$.
3. Tính ${\star}{\star}(dx \wedge dt)$ từ @eq:dfm-minkowski-star.
:::
