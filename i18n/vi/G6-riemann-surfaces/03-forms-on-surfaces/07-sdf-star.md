---
title: "Toán tử sao và tích trong"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/07-sdf-star.md
source_hash: "b3428dc7"
translator: agent
reviewed_by: ""
---

Trên một mặt Riemann, độ dài của vectơ tiếp xúc không có ý nghĩa, nhưng góc thì có, vì các ánh xạ chuyển là bảo giác. Như vậy đủ để quay một đối vectơ đi một góc vuông và để định nghĩa tích phân của $|\omega|^2$ trên mặt.

## Toán tử sao trên 1-dạng

Trên một không gian tích trong có định hướng số chiều $n$, [[hodge-star|toán tử sao Hodge]] biến $\Lambda^k V$ vào $\Lambda^{n - k} V$ (@def:wedge-hodge-star). Với $n = 2$ và $k = 1$, cho $e_1, e_2$ là một cơ sở trực chuẩn dương. Khi đó $\star e_1 = e_2$ và $\star e_2 = - e_1$: toán tử sao là phép quay một góc $+\pi/2$. Điều này cần góc và định hướng, không cần độ dài (@fig:sdf-star).

::: definition def:sdf-star (Toán tử sao) {lean="none: Mathlib không có dạng vi phân trên đa tạp, nên không có toán tử sao trên chúng"}
Cho $X$ là một mặt Riemann. *Toán tử sao* biến một $1$-dạng $\omega$ trên $X$ thành $1$-dạng $\star \omega$ mà trong mỗi bản đồ $z = x + iy$ là
$$ \star (P \, dx + Q \, dy) = - Q \, dx + P \, dy . $$ {#eq:sdf-star}
Theo @prop:sdf-star-conformal, nó không phụ thuộc vào bản đồ.
:::

Vậy $\star dx = dy$ và $\star dy = - dx$, $\star \star = -1$, và $\star$ tuyến tính trên các hàm trơn. Theo tính tuyến tính,
$$ \star dz = dy - i \, dx = - i \, dz , \qquad \star d\bar{z} = dy + i \, dx = i \, d\bar{z} . $$ {#eq:sdf-star-dz}

::: proposition prop:sdf-star-conformal (Toán tử sao chỉ phụ thuộc vào cấu trúc phức) {lean="none: phát biểu dùng toán tử sao trên các dạng trên một mặt, mà Mathlib không có"}
1. Dạng $\star \omega$ của @eq:sdf-star là như nhau trong mọi bản đồ. Nó bằng $- i \, \omega^{1,0} + i \, \omega^{0,1}$.
2. Với một ánh xạ chỉnh hình $F \colon X \to Y$, ta có $F^*(\star \omega) = \star F^* \omega$.
3. Cho $m$ là một mêtric Riemann trên $X$ mà trong mỗi bản đồ có dạng $\lambda \, (dx^2 + dy^2)$ với một hàm $\lambda > 0$. Toán tử sao Hodge của $m$ trên các đối vectơ chính là $\star$.
:::

::: proof
1. Theo @eq:sdf-star-dz, $\star$ nhân các dạng kiểu $(1, 0)$ với $-i$ và các dạng kiểu $(0, 1)$ với $i$. Hai phần của $\omega$ không phụ thuộc vào bản đồ.
2. Phép kéo lùi $F^*$ bảo toàn kiểu, nên điều này suy ra từ phần 1.
3. Đối với $m$, các đối vectơ $\sqrt{\lambda} \, dx$ và $\sqrt{\lambda} \, dy$ tạo thành một cơ sở trực chuẩn dương. Vậy toán tử sao Hodge biến $\sqrt{\lambda} \, dx$ thành $\sqrt{\lambda} \, dy$ và $\sqrt{\lambda} \, dy$ thành $- \sqrt{\lambda} \, dx$. Chia cho $\sqrt{\lambda}$ ta được @eq:sdf-star.
:::

::: figure fig:sdf-star {fig=g6-sdf-star width=0.9}
Toán tử sao quay mỗi đối vectơ $P \, dx + Q \, dy$, vẽ như mũi tên $(P, Q)$, đi một góc vuông. (a) Dạng $\omega = x \, dx + y \, dy$ tại tám điểm, với $\star \omega = - y \, dx + x \, dy$ vẽ bằng màu nhấn. (b) Cũng hai dạng đó trong bản đồ $w = z^2/2$ của một phần tư mặt phẳng. Các góc vuông vẫn là góc vuông.
:::

Với một hàm thực $f$ trong một bản đồ, $\star df = - f_y \, dx + f_x \, dy$. Vậy $d \star df = (f_{xx} + f_{yy}) \, dx \wedge dy$, và theo @eq:sdf-laplace thì dạng này bằng $2 i \, \partial \bar{\partial} f$. Vậy $f$ điều hòa khi $\star df$ đóng.

## Tích trong

Cho $\omega = P \, dx + Q \, dy$ và $\eta = R \, dx + S \, dy$ là các $1$-dạng với hệ số phức. Khi đó $\star \bar{\eta} = - \bar{S} \, dx + \bar{R} \, dy$, và
$$ \omega \wedge \star \bar{\eta} = (P \bar{R} + Q \bar{S}) \, dx \wedge dy . $$ {#eq:sdf-pointwise}

::: definition def:sdf-inner-product (Tích trong của các 1-dạng) {lean="none: định nghĩa lấy tích phân các 2-dạng trên mặt, và Mathlib không có dạng vi phân trên đa tạp"}
Cho $X$ là một mặt Riemann. Với các $1$-dạng trơn $\omega$ và $\eta$ có giá compact trên $X$,
$$ \langle \omega, \eta \rangle = \int_X \omega \wedge \star \bar{\eta} , \qquad \| \omega \| = \sqrt{\langle \omega, \omega \rangle} . $$ {#eq:sdf-inner-product}
:::

Nếu $X$ compact thì mọi dạng đều có giá compact, và tích trong được định nghĩa cho mọi $1$-dạng trơn trên $X$. Theo @eq:sdf-pointwise, nó tuyến tính theo $\omega$, $\langle \eta, \omega \rangle = \overline{\langle \omega, \eta \rangle}$, và về mặt địa phương $\langle \omega, \omega \rangle$ là tích phân của $(|P|^2 + |Q|^2) \, dx \wedge dy$. Các bản đồ đều dương, nên $\langle \omega, \omega \rangle \geq 0$. Nó chỉ bằng $0$ khi $\omega = 0$, vì hàm dưới dấu tích phân liên tục. Vậy đây là một tích trong trên không gian các $1$-dạng trơn có giá compact. Chương 4 làm đầy đủ không gian này. Với một hàm thực $f$ có giá compact trong một bản đồ, $\| df \|^2 = \int (f_x^2 + f_y^2) \, dx \, dy$, tức là tích phân Dirichlet. Toán tử sao bảo toàn tích trong, $\langle \star \omega, \star \eta \rangle = \langle \omega, \eta \rangle$, vì nó biến $(P, Q)$ thành $(-Q, P)$.

::: theorem thm:sdf-positivity (Tính dương) {lean="none: phát biểu dùng tích trong của các 1-dạng trên một mặt, mà Mathlib không có"}
Cho $\omega$ là một $1$-dạng trơn kiểu $(1, 0)$ có giá compact trên một mặt Riemann $X$. Khi đó
$$ \| \omega \|^2 = i \int_X \omega \wedge \bar{\omega} . $$ {#eq:sdf-positivity}
Nếu $X$ compact và $\omega \neq 0$ là một vi phân chỉnh hình trên $X$ thì $i \int_X \omega \wedge \bar{\omega} > 0$.
:::

::: proof
Dạng $\bar{\omega}$ có kiểu $(0, 1)$, nên theo @prop:sdf-star-conformal thì $\star \bar{\omega} = i \bar{\omega}$. Điều này cho @eq:sdf-positivity. Nếu $X$ compact thì mỗi vi phân chỉnh hình đều trơn và có giá compact, nên $\| \omega \|^2 > 0$ với $\omega \neq 0$.
:::

Trong một bản đồ, với $\omega = f \, dz$, đẳng thức @eq:sdf-area cho $i \, \omega \wedge \bar{\omega} = 2 |f|^2 \, dx \wedge dy$.

::: proposition prop:sdf-orthogonal (Tính trực giao của các kiểu) {lean="none: phát biểu dùng tích trong của các 1-dạng trên một mặt, mà Mathlib không có"}
Cho $\omega$ có kiểu $(1, 0)$ và $\eta$ có kiểu $(0, 1)$, cả hai đều trơn và có giá compact trên $X$. Khi đó $\langle \omega, \eta \rangle = 0$. Nói riêng, trên một mặt compact, các vi phân chỉnh hình trực giao với các vi phân *phản chỉnh hình*, tức là các dạng $\bar{\theta}$ với $\theta \in \Omega(X)$.
:::

::: proof
Dạng $\bar{\eta}$ có kiểu $(1, 0)$, nên $\star \bar{\eta} = - i \bar{\eta}$ cũng có kiểu $(1, 0)$. Tích ngoài của hai dạng kiểu $(1, 0)$ bằng $0$.
:::

Vậy trên một mặt compact ta có $\Omega(X) \cap \overline{\Omega(X)} = 0$, và tổng $\Omega(X) \oplus \overline{\Omega(X)}$ gồm các dạng đóng. @exr:sdf-upper-bound chứng minh rằng không có dạng khác không nào trong tổng này bằng $dF$ với một hàm trơn $F$. Chương 4 chứng minh rằng tổng này lấp đầy toàn bộ đối đồng điều bậc nhất với hệ số phức.

::: example ex:sdf-norms (Chuẩn trên hai mặt)
Trên $X = \mathbb{C}/\Lambda$, ta có $\| dz \|^2 = 2 \int_X dx \wedge dy$, bằng hai lần diện tích một hình bình hành chu kỳ. Với $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ và $\operatorname{Im}(\omega_2/\omega_1) > 0$, số này bằng $2 \operatorname{Im}(\bar{\omega}_1 \omega_2)$. Vậy chuẩn được cho bởi các chu kỳ, một điều mà Chương 7 mở rộng cho mọi mặt compact.

Trên $y^2 = x^5 - 1$, cho $\zeta = e^{2 \pi i/5}$ và $\sigma(x, y) = (\zeta x, y)$, một tự đẳng cấu của đường cong afin. Nó mở rộng đến $\infty$, nơi nó có dạng $(u, v) \mapsto (\zeta^{-1} u, \zeta^{-3} v)$. Cho $\omega = dx/y$ và $\eta = x \, dx/y$. Khi đó $\sigma^* \omega = \zeta \omega$ và $\sigma^* \eta = \zeta^2 \eta$. Vì $\sigma$ song chỉnh hình nên theo @prop:sdf-star-conformal nó bảo toàn tích trong. Vậy $\langle \omega, \eta \rangle = \zeta \, \overline{\zeta^2} \, \langle \omega, \eta \rangle = \zeta^{-1} \langle \omega, \eta \rangle$, và $\langle \omega, \eta \rangle = 0$.
:::

::: check chk:sdf-star
1. Tính $\star (dz/z)$ trên $\mathbb{C} \setminus \{ 0 \}$ trong tọa độ cực, và từ đó đọc ra $\star (dr/r)$ và $\star d\theta$.
2. Cho $\omega = P \, dx + Q \, dy$ là một dạng thực. Chứng minh rằng $\omega + i \star \omega$ có kiểu $(1, 0)$, và viết nó dưới dạng một bội của $dz$.
3. Tìm $\| dx \|$ và $\langle dx, dz \rangle$ trên xuyến vuông $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$.
:::
