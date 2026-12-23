---
title: "Vi phân điều hòa"
source: content/G6-riemann-surfaces/04-hodge-decomposition/02-hodg-harmonic.md
source_hash: "92cc1797"
translator: agent
reviewed_by: ""
---

Như mục này sẽ chỉ ra, một hàm điều hòa trên một mặt compact là hằng. Vì vậy trên một mặt compact, đối tượng thích hợp không phải là các hàm điều hòa mà là các dạng có dạng địa phương $du$ với $u$ điều hòa. Trừ khi nói khác đi, mọi dạng trong chương này đều trơn và có hệ số phức.

## Định nghĩa

::: definition def:hodg-harmonic-differential (Vi phân điều hòa) {lean="none: Mathlib không có dạng vi phân trên đa tạp, cũng không có đạo hàm ngoài hay toán tử sao trên chúng"}
Cho $X$ là một mặt Riemann. Một **vi phân điều hòa** trên $X$ là một $1$-dạng trơn $\omega$ trên $X$ thỏa

$$ d\omega = 0 \qquad \text{và} \qquad d \star \omega = 0 . $$ {#eq:hodg-harmonic}
:::

Trong một bản đồ, viết $\omega = P \, dx + Q \, dy$, khi đó $\star \omega = - Q \, dx + P \, dy$. Ta có $d\omega = (Q_x - P_y) \, dx \wedge dy$ và $d \star \omega = (P_x + Q_y) \, dx \wedge dy$. Vậy $\omega$ là điều hòa khi và chỉ khi

$$ P_y = Q_x \qquad \text{và} \qquad P_x = - Q_y . $$ {#eq:hodg-harmonic-chart}

Khi $P$ và $Q$ là thực, đây chính là các phương trình Cauchy-Riemann cho $P - iQ$. Một vi phân điều hòa cũng thỏa $P_{xx} + P_{yy} = - Q_{yx} + Q_{xy} = 0$, và tương tự $Q$ là điều hòa.

::: proposition prop:hodg-harmonic-local (Dạng địa phương) {lean="none: phát biểu dùng các vi phân điều hòa trên một mặt, mà Mathlib không có"}
Một $1$-dạng trơn $\omega$ trên $X$ là điều hòa khi và chỉ khi mỗi điểm của $X$ có một lân cận $U$ và một hàm điều hòa phức $u$ trên $U$ sao cho $\omega = du$ trên $U$.
:::

::: proof
Với một hàm trơn $u$ trong một bản đồ, ta có $d \star du = (u_{xx} + u_{yy}) \, dx \wedge dy$. Nếu $\omega = du$ với $u$ điều hòa thì $d\omega = 0$ và $d \star \omega = 0$. Ngược lại, cho $\omega$ là điều hòa. Trên một đĩa bản đồ, dạng đóng $\omega$ bằng $du$ với một hàm trơn $u$, theo bổ đề Poincaré (@thm:drc-poincare-lemma) áp dụng cho phần thực và phần ảo của nó. Khi đó đẳng thức $0 = d \star du$ nói rằng $u$ là điều hòa.
:::

Gần mỗi điểm, một hàm điều hòa thực $u$ là phần thực của một hàm chỉnh hình (@thm:harm-conjugate-exists). Điều này chỉ đúng ở mức địa phương. Trên $\mathbb{C} \setminus \{ 0 \}$, hàm $\log |z|$ là điều hòa, nhưng nó không là phần thực của một hàm chỉnh hình nào trên đó.

::: lemma lem:hodg-harmonic-constant (Hàm điều hòa trên một mặt compact)
Một hàm điều hòa trên một mặt Riemann compact là hằng.
:::

::: proof
Phần thực và phần ảo đều điều hòa, nên ta có thể giả sử $u$ là thực. Vì $X$ compact nên $u$ đạt giá trị lớn nhất $M$. Tập $\{ u = M \}$ đóng và khác rỗng. Nó cũng mở: nếu $u(p) = M$ thì nguyên lý cực đại (@thm:harm-maximum) trong một đĩa bản đồ tại $p$ cho thấy $u = M$ trên đĩa này. Vì $X$ liên thông nên $u = M$ trên $X$.
:::

::: lean lem:hodg-harmonic-constant
:::

Vậy trên một mặt compact, một vi phân điều hòa có dạng $df$ với một hàm toàn cục $f$ thì bằng $0$. Các vi phân điều hòa của một mặt compact được tìm thông qua các chu kỳ của chúng, chứ không thông qua các hàm.

## Phần chỉnh hình và phần phản chỉnh hình

Theo @prop:sdf-star-conformal, $\star$ nhân các dạng kiểu $(1, 0)$ với $-i$ và các dạng kiểu $(0, 1)$ với $i$. Vậy hai phần của một $1$-dạng $\omega$ là

$$ \omega^{1, 0} = \tfrac{1}{2} (\omega + i \star \omega) , \qquad \omega^{0, 1} = \tfrac{1}{2} (\omega - i \star \omega) . $$ {#eq:hodg-parts-star}

::: proposition prop:hodg-harmonic-split (Điều hòa là chỉnh hình cộng phản chỉnh hình) {lean="none: phát biểu dùng các vi phân điều hòa và toán tử sao trên một mặt, mà Mathlib không có"}
Một $1$-dạng trơn $\omega$ trên $X$ là điều hòa khi và chỉ khi $\omega = \alpha + \bar\beta$ với $\alpha, \beta \in \Omega(X)$. Các dạng $\alpha$ và $\beta$ là duy nhất. Nếu $\omega$ là điều hòa thì $\star \omega$ và $\bar\omega$ cũng vậy.
:::

::: proof
Cho $\omega$ là điều hòa. Theo @eq:hodg-parts-star, dạng $\omega^{1, 0}$ là đóng, nên $\alpha = \omega^{1, 0}$ thuộc $\Omega(X)$ theo @thm:sdf-closed. Tương tự, $\omega^{0, 1}$ là đóng, và liên hợp $\beta$ của nó là một dạng đóng kiểu $(1, 0)$, nên $\beta \in \Omega(X)$.

Ngược lại, cho $\alpha \in \Omega(X)$. Khi đó $d\alpha = 0$ theo cùng định lý đó và $d \star \alpha = - i \, d\alpha = 0$, nên $\alpha$ là điều hòa. Các phương trình @eq:hodg-harmonic là tuyến tính, và $\star \bar\omega = \overline{\star \omega}$, nên $\bar\omega$ là điều hòa khi $\omega$ là điều hòa, và $\alpha + \bar\beta$ là điều hòa. Vì $\alpha$ có kiểu $(1, 0)$ và $\bar\beta$ có kiểu $(0, 1)$ nên chúng là hai phần của $\omega$, và hai phần này là duy nhất. Cuối cùng, $\star \star \omega = - \omega$ là đóng khi $\omega$ đóng, nên $\star \omega$ là điều hòa.
:::

Chẳng hạn, $\mathbb{P}^1$ không có vi phân chỉnh hình nào ngoài $0$ (@prop:sdf-sphere-dz). Vậy nó không có vi phân điều hòa nào ngoài $0$. Mặt $X_{a, b}$ của @ex:hodg-l-shape có các vi phân điều hòa $dz$ và $d\bar z$, do đó có cả $dx$ và $dy$. Ta sẽ thấy rằng không gian các vi phân điều hòa của nó còn thêm hai chiều nữa.

::: proposition prop:hodg-torus (Vi phân điều hòa trên một xuyến) {lean="none: Mathlib không có đối đồng điều de Rham và không có dạng vi phân trên đa tạp"}
Các vi phân điều hòa trên $X = \mathbb{C}/\Lambda$ là các dạng $a \, dx + b \, dy$ với $a, b \in \mathbb{C}$. Mỗi lớp trong $H^1(X; \mathbb{C})$ chứa đúng một dạng như vậy.
:::

::: proof
Các dạng $dx$ và $dy$ bất biến dưới các phép tịnh tiến, nên chúng là các dạng trên $X$, và chúng là điều hòa. Theo @prop:sdf-torus-dz, mỗi $\alpha \in \Omega(X)$ bằng $c \, dz$ với $c \in \mathbb{C}$. Theo @prop:hodg-harmonic-split, các vi phân điều hòa là các dạng $c \, dz + c' \, d\bar z$, và đó chính là các tổ hợp của $dx$ và $dy$ (@fig:hodg-harmonic-torus).

Không gian $H^1(X; \mathbb{C})$ có số chiều $2$ (@prop:drc-torus). Dạng $a \, dx + b \, dy$ có chu kỳ $a \operatorname{Re} \lambda + b \operatorname{Im} \lambda$ dọc theo đoạn thẳng từ $0$ đến $\lambda \in \Lambda$. Nếu chu kỳ này bằng $0$ với hai giá trị $\lambda$ độc lập trên $\mathbb{R}$ thì $a = b = 0$. Vậy ánh xạ từ các vi phân điều hòa vào $H^1(X; \mathbb{C})$ là đơn ánh giữa hai không gian có số chiều $2$, và do đó nó là song ánh.
:::

Ở đây $H^1(X; \mathbb{C})$ là không gian các $1$-dạng phức đóng modulo các dạng $df$ với $f$ phức. Một dạng phức là đóng hay khớp khi và chỉ khi phần thực và phần ảo của nó cũng vậy, nên $\dim_{\mathbb{C}} H^1(X; \mathbb{C}) = \dim_{\mathbb{R}} H^1(X)$.

::: figure fig:hodg-harmonic-torus {fig=g6-hodg-harmonic-torus width=0.92}
Ba dạng đóng trên xuyến vuông, vẽ trên hình vuông đơn vị. Mũi tên tại một điểm có các thành phần $P$ và $Q$ của $P \, dx + Q \, dy$. (a) Dạng điều hòa $dx$. (b) Dạng điều hòa $dy = \star dx$. (c) Dạng $dx + df$ với $f = \frac{1}{8} \sin(2 \pi x) \cos(2 \pi y)$. Nó có cùng các chu kỳ với $dx$, và có chuẩn lớn hơn.
:::

## Dạng ngắn nhất trong một lớp

::: example ex:hodg-shortest (Chuẩn nhỏ nhất trên xuyến vuông)
Cho $X = \mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$, và cho $f$ là một hàm trơn trên $X$. Theo định lý Fubini và tính tuần hoàn của $f$, ta có $\langle df, dx \rangle = \int_0^1 \int_0^1 f_x \, dx \, dy = 0$. Vậy

$$ \| dx + df \|^2 = \| dx \|^2 + \| df \|^2 \ge \| dx \|^2 = 1 . $$

Mọi dạng đóng có các chu kỳ của $dx$ đều có dạng $dx + df$. Vậy $dx$ là dạng ngắn nhất trong lớp của nó. Với hàm $f$ của @fig:hodg-harmonic-torus, ta có $f_x = \frac{\pi}{4} \cos(2 \pi x) \cos(2 \pi y)$ và $f_y = - \frac{\pi}{4} \sin(2 \pi x) \sin(2 \pi y)$. Trung bình của mỗi bình phương bằng $\frac{\pi^2}{16} \cdot \frac{1}{4}$, nên $\| df \|^2 = \pi^2/32 \approx 0.31$.
:::

Đây là khuôn mẫu cho mọi mặt compact. Dạng điều hòa của một lớp là dạng đóng có chuẩn nhỏ nhất trong lớp đó, tức là chân đường vuông góc hạ từ $0$ xuống tập mọi dạng $\omega + df$. Để tìm chân các đường vuông góc, ta cần một không gian đầy đủ.

::: check chk:hodg-harmonic
1. Dạng $x \, dx - y \, dy$ có điều hòa trên $\mathbb{C}$ không? Dạng $x \, dy$ thì sao? Còn $y \, dx + x \, dy$?
2. Hãy viết $dx$ trên $\mathbb{C}$ dưới dạng $\alpha + \bar\beta$ với các vi phân chỉnh hình $\alpha$ và $\beta$.
3. Trên $\mathbb{C} \setminus \{ 0 \}$, cho $\omega = d \log |z|$. Hãy tìm $\star \omega$ và phần chỉnh hình $\omega^{1, 0}$.
:::
