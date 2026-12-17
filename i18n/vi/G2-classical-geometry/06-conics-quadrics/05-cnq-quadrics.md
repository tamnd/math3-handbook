---
title: Mặt bậc hai trong không gian
source: content/G2-classical-geometry/06-conics-quadrics/05-cnq-quadrics.md
source_hash: "11d14047"
translator: agent
reviewed_by: ""
---

Quay elip $x^2/4 + z^2 = 1$ quanh trục $z$. Nó quét ra một mặt kín có hình hạt đậu lăng, với phương trình $(x^2 + y^2)/4 + z^2 = 1$. Quay hypebol $x^2 - z^2 = 1$ quanh cùng trục đó, và bạn được một mặt có eo, $x^2 + y^2 - z^2 = 1$. Cả hai phương trình đều có bậc $2$ theo ba biến. Phương pháp của @sec:cnq-affine dùng được cho mọi phương trình như vậy với thêm một biến: các ma trận lớn lên thành $3 \times 3$ và $4 \times 4$, và danh sách các loại tăng từ chín lên mười bảy.

::: definition def:cnq-quadric (Mặt bậc hai)
Một **mặt bậc hai** là một đa thức
$$ q(x) = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c $$
theo $x = (x_1, x_2, x_3)$, với một ma trận đối xứng $3 \times 3$ $A \ne 0$, một vectơ $b \in \mathbb{R}^3$ và một số $c$, sai khác một thừa số khác không. Ma trận của nó là ma trận đối xứng $4 \times 4$
$$ \hat A = \begin{pmatrix} A & b \\ b^{\mathsf T} & c \end{pmatrix} , $$
và $q(x) = \hat x^{\mathsf T} \hat A \hat x$ với $\hat x = (x_1, x_2, x_3, 1)$. Tập $Z(q)$ các không điểm của $q$ là tập các điểm của nó.
:::

Một ánh xạ afin $x = M x' + t$ của không gian đổi các ma trận thành $\hat M^{\mathsf T} \hat A \hat M$ và $M^{\mathsf T} A M$, bằng cùng phép tính như với @eq:cnq-change. Vậy luật quán tính Sylvester cho cùng bất biến như trong mặt phẳng. Ta chọn dấu của $q$ theo quy tắc của @sec:cnq-affine, và gọi hai ký số là cặp ký số của $q$.

::: theorem thm:cnq-quadric-classification (Phân loại afin của mặt bậc hai)
Với mỗi mặt bậc hai có một ánh xạ afin, sau khi nhân với một thừa số khác không, đưa nó về đúng một trong mười bảy mặt bậc hai của bảng. Hai mặt bậc hai được đưa về cùng một mặt bậc hai khi và chỉ khi chúng có cùng cặp ký số.

| | Dạng chuẩn | Các điểm | Ký số của $A$ | Ký số của $\hat A$ |
| --- | --- | --- | --- | --- |
| 1 | $x^2 + y^2 + z^2 - 1$ | mặt ellipsoid | $(3, 0)$ | $(3, 1)$ |
| 2 | $x^2 + y^2 + z^2 + 1$ | không có | $(3, 0)$ | $(4, 0)$ |
| 3 | $x^2 + y^2 - z^2 - 1$ | mặt hyperboloid một tầng | $(2, 1)$ | $(2, 2)$ |
| 4 | $x^2 + y^2 - z^2 + 1$ | mặt hyperboloid hai tầng | $(2, 1)$ | $(3, 1)$ |
| 5 | $x^2 + y^2 + z^2$ | một điểm | $(3, 0)$ | $(3, 0)$ |
| 6 | $x^2 + y^2 - z^2$ | mặt nón | $(2, 1)$ | $(2, 1)$ |
| 7 | $x^2 + y^2 - z$ | mặt paraboloid eliptic | $(2, 0)$ | $(3, 1)$ |
| 8 | $x^2 - y^2 - z$ | mặt paraboloid hyperbolic | $(1, 1)$ | $(2, 2)$ |
| 9 | $x^2 + y^2 - 1$ | mặt trụ eliptic | $(2, 0)$ | $(2, 1)$ |
| 10 | $x^2 + y^2 + 1$ | không có | $(2, 0)$ | $(3, 0)$ |
| 11 | $x^2 - y^2 - 1$ | mặt trụ hyperbolic | $(1, 1)$ | $(2, 1)$ |
| 12 | $x^2 + y^2$ | một đường thẳng | $(2, 0)$ | $(2, 0)$ |
| 13 | $x^2 - y^2$ | hai mặt phẳng cắt nhau | $(1, 1)$ | $(1, 1)$ |
| 14 | $x^2 - y$ | mặt trụ parabolic | $(1, 0)$ | $(2, 1)$ |
| 15 | $x^2 - 1$ | hai mặt phẳng song song | $(1, 0)$ | $(1, 1)$ |
| 16 | $x^2 + 1$ | không có | $(1, 0)$ | $(2, 0)$ |
| 17 | $x^2$ | mặt phẳng kép | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
Theo định lý phổ, một phép quay làm cho $A$ thành ma trận đường chéo $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, với các trị riêng khác không đứng trước. Sau đó bổ sung thành bình phương theo mỗi biến $x_k$ có $\lambda_k \ne 0$. Một phép co giãn mỗi trục làm cho mỗi $\lambda_k$ khác không bằng $\pm 1$.

Nếu $A$ có hạng $3$, ta được $\pm x^2 \pm y^2 \pm z^2 + k$. Sau khi đổi dấu $q$ và sắp lại thứ tự các trục, các dấu là $+ + +$ hoặc $+ + -$. Co giãn với hệ số $1/|k|$ khi $k \ne 0$ cho các hàng 1 đến 6. Nếu $A$ có hạng $2$, ta được $\pm x^2 \pm y^2 + 2 \beta z + k$. Nếu $\beta \ne 0$, một phép tịnh tiến theo $z$ khử $k$, và một phép co giãn $z$ cho hàng 7 hoặc hàng 8. Nếu $\beta = 0$, ta được các hàng 9 đến 13. Nếu $A$ có hạng $1$, ta được $x^2 + 2 \beta_2 y + 2 \beta_3 z + k$. Một phép quay trong mặt phẳng $(y, z)$ biến $(\beta_2, \beta_3)$ thành $(\beta, 0)$ với $\beta = (\beta_2^2 + \beta_3^2)^{1/2}$. Nếu $\beta \ne 0$, một phép tịnh tiến và một phép co giãn theo $y$ cho hàng 14. Nếu $\beta = 0$, ta được các hàng 15 đến 17.

Các ký số trong bảng có thể đọc ra như trong chứng minh của @thm:cnq-affine-classification. Mười bảy cặp đều khác nhau, nên không có ánh xạ afin nào đưa một hàng về một hàng khác. Như trong mặt phẳng, một mặt bậc hai với một cặp ký số cho trước được đưa về hàng có cặp đó.
:::

Một mặt bậc hai được một ánh xạ afin đưa về hàng 1 là một **mặt ellipsoid**, về hàng 3 là một **mặt hyperboloid một tầng** và về hàng 4 là một **mặt hyperboloid hai tầng**. Một mặt được đưa về hàng 7 là một **mặt paraboloid eliptic**, và một mặt được đưa về hàng 8 là một **mặt paraboloid hyperbolic**. Đây là năm hàng có điểm thực và $\det \hat A \ne 0$, và @fig:cnq-quadrics cho thấy chúng. Các hàng khác là các mặt nón, các mặt trụ trên các cônic của @thm:cnq-affine-classification, và các cặp mặt phẳng. Các hàng 9, 11 và 14 là **mặt trụ eliptic**, **mặt trụ hyperbolic** và **mặt trụ parabolic**.

::: figure fig:cnq-quadrics {fig=g2-cnq-quadrics width=1.0}
Năm mặt bậc hai không suy biến có điểm thực, với một lưới các đường cong trên mỗi mặt. Hàng trên: một mặt ellipsoid, một mặt hyperboloid một tầng và một mặt hyperboloid hai tầng. Hàng dưới: một mặt paraboloid eliptic và một mặt paraboloid hyperbolic.
:::

Một mặt phẳng cắt một mặt bậc hai theo một cônic, hoặc nằm trong nó: thế $x = p + s u + t v$ vào $q$ để được một đa thức bậc nhiều nhất $2$ theo $s$ và $t$. Chẳng hạn, các mặt phẳng $z = h$ cắt mặt hyperboloid $x^2 + y^2 - z^2 = 1$ theo các đường tròn, và mặt phẳng $y = 0$ cắt nó theo hypebol $x^2 - z^2 = 1$. Mặt paraboloid hyperbolic $z = x^2 - y^2$ còn được gọi là mặt yên ngựa. Phép quay $x = (u - v)/\sqrt2$, $y = (u + v)/\sqrt2$ biến $x^2 - y^2$ thành $-2uv$, nên mặt yên ngựa $z = xy$ cũng thuộc hàng 8.

::: example ex:cnq-quadric-type (Loại của một mặt bậc hai)
Cho $q = x^2 + 2y^2 + 2yz + 2z^2 - 4x + 3$. Khối của $A$ theo $y$ và $z$ có các hàng $(2, 1)$ và $(1, 2)$, với các trị riêng $3$ và $1$, nên $A$ có ký số $(3, 0)$. Tâm là nghiệm của $A t = -b = (2, 0, 0)$, nên $t = (2, 0, 0)$, và $q(t) = 4 - 8 + 3 = -1$. Vậy quanh tâm $q = x'^{\mathsf T} A x' - 1$, và $q$ là một mặt ellipsoid.
:::

## Các đường thẳng trên mặt bậc hai

Một mặt trụ và một mặt nón là hợp của các đường thẳng. Hai trong năm mặt của @fig:cnq-quadrics cũng chứa các đường thẳng, dù chúng cong theo hai hướng.

::: definition def:cnq-ruling (Họ đường sinh thẳng)
Một **họ đường sinh thẳng** của một mặt $S$ trong $\mathbb{R}^3$ là một họ các đường thẳng nằm trong $S$ sao cho mỗi điểm của $S$ nằm trên đúng một đường thẳng của họ.
:::

::: theorem thm:cnq-rulings (Hai họ đường sinh thẳng)
Mặt hyperboloid một tầng $x^2 + y^2 - z^2 = 1$ và mặt yên ngựa $z = xy$ mỗi mặt có hai họ đường sinh thẳng. Qua mỗi điểm của mỗi mặt có đúng hai đường thẳng của mặt đó, mỗi đường thuộc một họ.
:::

::: proof
Trước hết là mặt yên ngựa. Đường thẳng $x = \lambda$, $z = \lambda y$ nằm trong mặt với mỗi $\lambda \in \mathbb{R}$, và điểm $(x_0, y_0, x_0 y_0)$ nằm trên đường thẳng với $\lambda = x_0$ và không nằm trên đường nào khác. Các đường thẳng $y = \mu$, $z = \mu x$ cũng như vậy. Bây giờ cho $p + t v$ là một đường thẳng bất kỳ nằm trong mặt. Khi đó $p_3 + t v_3 = (p_1 + t v_1)(p_2 + t v_2)$ với mọi $t$, và hệ số của $t^2$ cho $v_1 v_2 = 0$. Nếu $v_1 = 0$, đường thẳng nằm trong một mặt phẳng $x = \lambda$, và nó là đường thẳng $z = \lambda y$ của mặt phẳng đó. Nếu $v_2 = 0$, nó là một đường thẳng của họ thứ hai.

Bây giờ là mặt hyperboloid. Viết một điểm của không gian dưới dạng $(w, z)$ với $w \in \mathbb{R}^2$, và cho $J$ là phép quay của $\mathbb{R}^2$ một góc $\pi/2$. Một đường thẳng nằm ngang $(w + t u, z)$ không nằm trong mặt, vì $|w + t u|^2 - z^2$ có hệ số $|u|^2 \ne 0$ ở $t^2$. Vậy ta có thể viết mỗi đường thẳng đi qua điểm $(w, z)$ dưới dạng $(w + t u, z + t)$, và trên nó
$$ |w + t u|^2 - (z + t)^2 - 1 = \bigl( |w|^2 - z^2 - 1 \bigr) + 2t (w \cdot u - z) + t^2 \bigl( |u|^2 - 1 \bigr) . $$
Cho $(w, z)$ nằm trên mặt. Khi đó đường thẳng nằm trong mặt khi và chỉ khi $|u| = 1$ và $w \cdot u = z$. Vì $|w|^2 = 1 + z^2 > z^2$, đường thẳng $w \cdot u = z$ của mặt phẳng $u$ cách $0$ một khoảng $|z| / |w| < 1$, nên nó cắt đường tròn đơn vị tại hai điểm:
$$ u_{\pm} = \frac{z w \pm J w}{1 + z^2} . $$
Thật vậy $w \cdot u_{\pm} = z |w|^2 / (1 + z^2) = z$, và $|u_{\pm}|^2 = (z^2 + 1) |w|^2 / (1 + z^2)^2 = 1$. Vậy có đúng hai đường thẳng của mặt đi qua mỗi điểm của nó.

Bây giờ là các họ đường sinh thẳng. Cho $R_\varphi$ là phép quay của $\mathbb{R}^2$ một góc $\varphi$. Qua điểm $(\cos\varphi, \sin\varphi, 0)$ của đường tròn eo, cho $L_\varphi$ là đường thẳng có phương $(-\sin\varphi, \cos\varphi, 1)$, và $M_\varphi$ là đường thẳng có phương $(\sin\varphi, -\cos\varphi, 1)$. Điểm của $L_\varphi$ ở độ cao $z$ là $(R_\varphi(1, z), z)$, và điểm của $M_\varphi$ ở độ cao $z$ là $(R_\varphi(1, -z), z)$. Cả hai nằm trên mặt, vì $|(1, \pm z)|^2 = 1 + z^2$. Một điểm $(w, z)$ của mặt có $|w|^2 = 1 + z^2$, nên có đúng một phép quay $R_\varphi$ đưa $(1, z)$ về $w$, và điểm đó nằm trên đúng một đường thẳng $L_\varphi$. Vậy các đường thẳng $L_\varphi$ tạo thành một họ đường sinh thẳng, và tương tự các đường thẳng $M_\varphi$ tạo thành một họ đường sinh thẳng thứ hai. Không đường thẳng $L_\varphi$ nào là một đường thẳng $M_\psi$: cả hai cắt mặt phẳng $z = 0$ tại một điểm, nên $\psi = \varphi$, và phương của chúng khác nhau. Vì có đúng hai đường thẳng của mặt đi qua mỗi điểm, chúng là các đường thẳng $L_\varphi$ và $M_\psi$ của điểm đó.
:::

@fig:cnq-rulings cho thấy cả hai họ đường sinh thẳng. Hai đường thẳng của cùng một họ trên mặt hyperboloid không bao giờ cắt nhau, và hai đường thẳng của hai họ khác nhau thì cắt nhau hoặc song song (@exr:cnq-ruling-meet). Một tháp làm mát hay một tháp nước có thể có hình dạng một mặt hyperboloid một tầng, và khi đó khung của nó có thể dựng từ các thanh thép thẳng.

::: figure fig:cnq-rulings {fig=g2-cnq-rulings width=1.0}
Các đường thẳng trên mặt bậc hai. (a) Mười sáu đường thẳng của mỗi họ đường sinh thẳng của mặt hyperboloid $x^2 + y^2 - z^2 = 1$, đi qua các điểm cách đều nhau của đường tròn eo. (b) Các đường thẳng $x = \lambda$, $z = \lambda y$ và $y = \mu$, $z = \mu x$ trên mặt yên ngựa $z = xy$.
:::

Một mặt ellipsoid không chứa đường thẳng nào, vì nó bị chặn. Một mặt hyperboloid hai tầng và một mặt paraboloid eliptic cũng không chứa đường thẳng nào (@exr:cnq-no-lines).

::: check chk:cnq-quadrics
1. Tìm loại afin của mặt bậc hai $x^2 + y^2 - z^2 - 2z$.
2. Tìm hai đường thẳng của mặt yên ngựa $z = xy$ đi qua điểm $(1, 1, 1)$.
3. Những hàng nào của @thm:cnq-quadric-classification có $\det \hat A > 0$?
:::
