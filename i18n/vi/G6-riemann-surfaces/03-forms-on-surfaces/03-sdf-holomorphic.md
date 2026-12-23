---
title: "Vi phân chỉnh hình và vi phân phân hình"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/03-sdf-holomorphic.md
source_hash: "c71f0731"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa trong trường hợp tổng quát các vi phân của Mục 3.1 và cấp của chúng. Sau đó nó viết ra $g$ vi phân độc lập tuyến tính không có cực điểm trên một mặt siêu eliptic giống $g$ và trên một đường cong phẳng trơn.

## Định nghĩa

::: definition def:sdf-holomorphic-differential (Vi phân chỉnh hình)
Một **vi phân chỉnh hình** trên một mặt Riemann $X$ là một dạng $\omega$ kiểu $(1, 0)$ mà trong mỗi bản đồ $z$ có dạng $f(z) \, dz$ với $f$ chỉnh hình. Không gian vectơ phức các vi phân chỉnh hình trên $X$ được ký hiệu là $\Omega(X)$.
:::

::: lean def:sdf-holomorphic-differential
:::

Theo @eq:sdf-chart-change, nếu $\omega = f \, dz = g \, dw$ thì $f = g \, w'$ với $w'$ chỉnh hình. Vậy chỉ cần kiểm tra các bản đồ của một tập bản đồ. Nếu $\omega$ chỉnh hình và $h$ là một hàm chỉnh hình thì $h \omega$ là một vi phân chỉnh hình, và theo @prop:sdf-holomorphic-dbar thì $dh$ cũng vậy.

::: definition def:sdf-meromorphic-differential (Vi phân phân hình)
Một **vi phân phân hình** trên $X$ là một vi phân chỉnh hình $\omega$ trên $X \setminus P$, trong đó $P \subset X$ là một tập không có điểm giới hạn trong $X$, với tính chất sau. Trong một bản đồ $z$ tại mỗi $p \in P$, hệ số $f$ của $\omega = f \, dz$ có một cực điểm tại $p$. Các điểm của $P$ là các cực điểm của $\omega$.
:::

::: lean def:sdf-meromorphic-differential
:::

::: definition def:sdf-order (Cấp của một vi phân)
Cho $\omega$ là một vi phân phân hình khác $0$, và cho $\omega = f \, dz$ trong một bản đồ $z$ tại $p$. Cấp $\operatorname{ord}_p \omega$ là cấp tại $p$ của hàm phân hình $f$ (@eq:rsurf-order). Điểm $p$ là một không điểm cấp $k$ nếu $\operatorname{ord}_p \omega = k > 0$, và là một cực điểm cấp $k$ nếu $\operatorname{ord}_p \omega = -k < 0$.
:::

::: lean def:sdf-order
:::

Trong một bản đồ khác ta có $g = f / w'$, và $w'$ chỉnh hình, khác $0$ tại $p$. Vậy cấp không phụ thuộc vào bản đồ. Cấp là hữu hạn: nếu $f$ bằng $0$ gần $p$ thì tập các điểm mà gần đó $\omega$ bằng $0$ là mở và khác rỗng. Theo @prop:rsurf-identity áp dụng trong các bản đồ, tập này cũng đóng, và $\omega$ sẽ bằng $0$ trên mặt liên thông $X$. Tương tự, các không điểm của $\omega$ không có điểm giới hạn. Vậy trên một mặt $X$ compact chỉ có hữu hạn không điểm và cực điểm.

::: proposition prop:sdf-quotient (Thương của hai vi phân) {lean="none: chứng minh rằng thương của hai vi phân không phụ thuộc bản đồ và phân hình trên cả mặt là dài và không có trong Mathlib"}
Cho $\omega$ và $\eta$ là các vi phân phân hình trên $X$ với $\eta \neq 0$. Có đúng một hàm phân hình $\varphi$ trên $X$ với $\omega = \varphi \, \eta$. Nếu $\omega \neq 0$ thì $\operatorname{ord}_p \omega = \operatorname{ord}_p \varphi + \operatorname{ord}_p \eta$ tại mỗi điểm.
:::

::: proof
Trong một bản đồ, $\omega = f \, dz$ và $\eta = h \, dz$, và $\varphi = f/h$ phân hình. Trong một bản đồ khác, cả $f$ và $h$ đều được chia cho cùng một hàm $w'$, nên thương không đổi. Các hàm này ghép lại thành $\varphi$ trên $X$. Quy tắc cho cấp là quy tắc cho thương của các hàm.
:::

Vậy một vi phân phân hình $\eta$ khác không cho ta tất cả các vi phân phân hình, dưới dạng các tích $\varphi \eta$. Trên $\mathbb{P}^1$, theo @prop:rsurf-sphere-functions, chúng là các dạng $R(z) \, dz$ với $R$ là một hàm hữu tỉ. Trên $\mathbb{C}/\Lambda$, chúng là các dạng $f \, dz$ với $f$ là một hàm eliptic.

## Vi phân của một hàm phân hình

Cho $f$ là một hàm phân hình trên $X$ khác hằng. Khi đó $df$ là một vi phân phân hình. Trong một bản đồ $z$ có tâm tại $p$, viết $f = c + a z^k + \cdots$ với $a \neq 0$ và $k \geq 1$ nếu $f(p) = c$ hữu hạn, và $f = a z^{-n} + \cdots$ nếu $p$ là một cực điểm cấp $n$. Lấy đạo hàm ta được
$$ \operatorname{ord}_p (df) = \begin{cases} k - 1 & \text{nếu } f(p) \text{ hữu hạn và } f \text{ có bội } k \text{ tại } p , \\ - n - 1 & \text{nếu } p \text{ là một cực điểm cấp } n . \end{cases} $$ {#eq:sdf-order-df}
Vậy $df$ không có cực điểm đơn. Thương $df/f$ chỉ có các cực điểm đơn, tại các không điểm và các cực điểm của $f$: nếu $m = \operatorname{ord}_p f \neq 0$ thì $f = z^m h$ với $h(p) \neq 0$, và $df/f = m \, dz/z + dh/h$.

## Mặt siêu eliptic

Cho $h$ là một đa thức có các nghiệm phân biệt, bậc $2g + 1$ hoặc $2g + 2$ với $g \geq 1$. Cho $X$ là mặt compact $y^2 = h(x)$, được dán như trong Mục 2.4 từ hai đường cong afin
$$ y^2 = h(x) , \qquad v^2 = k(u) = u^{2g + 2} \, h(1/u) , \qquad u = \frac{1}{x} , \quad v = \frac{y}{x^{g + 1}} . $$ {#eq:sdf-hyperelliptic-charts}
Đa thức $k$ cũng có các nghiệm phân biệt, và $X$ có giống $g$ (@prop:brc-hyperelliptic-genus).

::: proposition prop:sdf-hyperelliptic-differentials (Vi phân trên $y^2 = h(x)$) {lean="none: chứng minh cần các bản đồ của y² = h(x) và giống, mà Mathlib không có"}
Các vi phân
$$ \frac{dx}{y} , \quad \frac{x \, dx}{y} , \quad \dots , \quad \frac{x^{g - 1} \, dx}{y} $$ {#eq:sdf-hyperelliptic-differentials}
trên $X$ là chỉnh hình và độc lập tuyến tính. Với $j \geq g$, vi phân $x^j \, dx/y$ có một cực điểm phía trên $x = \infty$.
:::

::: proof
Trước hết xét đường cong afin $y^2 = h(x)$. Tại nơi $y \neq 0$, $x$ là một bản đồ, và $dx/y$ chỉnh hình, không có không điểm. Tại nơi $y = 0$, $y$ là một bản đồ và $h'(x) \neq 0$, và $2 y \, dy = h'(x) \, dx$ cho $dx/y = 2 \, dy/h'(x)$, cũng chỉnh hình và không có không điểm. Vậy $x^j \, dx/y$ chỉnh hình trên đường cong này với mỗi $j \geq 0$. Cùng lập luận đó trên $v^2 = k(u)$ cho thấy $du/v$ chỉnh hình và không có không điểm ở đó. Bây giờ $dx = - du/u^2$ và $y = v/u^{g + 1}$, nên
$$ \frac{x^j \, dx}{y} = - u^{-j} \, \frac{du}{u^2} \, \frac{u^{g + 1}}{v} = - u^{g - 1 - j} \, \frac{du}{v} . $$ {#eq:sdf-hyperelliptic-infinity}
Với $0 \leq j \leq g - 1$, vi phân này không có cực điểm tại các điểm có $u = 0$. Với $j \geq g$, nó có một cực điểm ở đó. Nếu $\sum c_j x^j \, dx/y = 0$ thì đa thức $\sum c_j x^j$ triệt tiêu tại vô hạn điểm, nên mọi $c_j$ đều bằng $0$.
:::

## Đường cong phẳng trơn

Cho $C \subset \mathbb{P}^2$ là một đường cong phẳng xạ ảnh trơn bậc $d$, cho bởi $F(X, Y, Z)$, và cho $f(x, y) = F(x, y, 1)$ xác định phần afin của nó. Theo @prop:brc-plane-curve-genus, $C$ liên thông, nên nó là một mặt Riemann compact, và giống của nó là $(d - 1)(d - 2)/2$. Trên phần afin ta có $f_x \, dx + f_y \, dy = 0$, vì ở đó $f = 0$. Vậy
$$ \frac{dx}{f_y} = - \frac{dy}{f_x} $$ {#eq:sdf-plane-form}
tại nơi cả hai mẫu số đều khác $0$. Với một đa thức $P(x, y)$, cho $\omega_P$ là vi phân trên phần afin bằng $P \, dx/f_y$ tại nơi $f_y \neq 0$ và bằng $- P \, dy/f_x$ tại nơi $f_x \neq 0$. Do tính trơn, hai tập này phủ phần afin. Khi $d \geq 2$, cả $f_x$ lẫn $f_y$ đều không bằng $0$ trên toàn bộ $C$. Chẳng hạn, nếu $f_y$ bằng $0$ trên toàn bộ $C$ thì $F$ bất khả quy sẽ chia hết $F_Y$, một đa thức có bậc thấp hơn, nên $F_Y = 0$. Khi đó $F$ là một đa thức theo $X$ và $Z$, và $(0 : 1 : 0)$ là một điểm kỳ dị của $C$.

::: theorem thm:sdf-plane-curve-differentials (Vi phân trên một đường cong phẳng trơn) {lean="none: chứng minh cần cấu trúc đa tạp phức trên một đường cong phẳng trơn, mà Mathlib không có"}
Cho $C$ là một đường cong phẳng xạ ảnh trơn bậc $d \geq 3$. Với mỗi đa thức $P(x, y)$ bậc không quá $d - 3$, $\omega_P$ mở rộng thành một vi phân chỉnh hình trên $C$. Nếu $P \neq 0$ thì $\omega_P \neq 0$. Vậy các $\omega_P$ tạo thành một không gian vectơ số chiều $(d - 1)(d - 2)/2$ trong $\Omega(C)$.
:::

::: proof
*Phần afin.* Tại nơi $f_y \neq 0$, $x$ là một bản đồ theo @thm:rsurf-affine-curve, và $\omega_P = P \, dx/f_y$ chỉnh hình. Tại nơi $f_x \neq 0$, $y$ là một bản đồ, và $- P \, dy/f_x$ chỉnh hình.

*Các điểm ở vô cực.* Một điểm như vậy có $Z = 0$, và $X \neq 0$ hoặc $Y \neq 0$. Việc đổi chỗ $x$ và $y$ thay $\omega_P$ bằng $- \omega_P$ cho các đa thức đã đổi chỗ, nên ta giả sử $X \neq 0$. Dùng các tọa độ $s = Y/X$ và $t = Z/X$, trong đó $C$ là $G(s, t) = F(1, s, t) = 0$ và $x = 1/t$, $y = s/t$. Vì $F$ thuần nhất bậc $d$ và $F_Y$ thuần nhất bậc $d - 1$,
$$ G_s(s, t) = F_Y(1, s, t) = t^{d - 1} f_y(1/t, s/t) . $$
Vì $\deg P \leq d - 3$, biểu thức $Q(s, t) = t^{d - 3} P(1/t, s/t)$ là một đa thức. Với $dx = - dt/t^2$,
$$ \omega_P = \frac{P \, dx}{f_y} = - \frac{t^{3 - d} \, Q}{t^{1 - d} \, G_s} \, \frac{dt}{t^2} = - \frac{Q \, dt}{G_s} . $$ {#eq:sdf-plane-infinity}
Đẳng thức này đúng tại nơi $t \neq 0$ và $G_s \neq 0$. Tại nơi $t \neq 0$ và $G_t \neq 0$, đẳng thức $G_s \, ds + G_t \, dt = 0$ biến nó thành $Q \, ds/G_t$. Theo bước thứ nhất, áp dụng cho $G$ và $Q$, hai biểu thức cuối xác định một vi phân chỉnh hình trên phần $X \neq 0$ của $C$, kể cả các điểm có $t = 0$. Vi phân này trùng với $\omega_P$ tại nơi $t \neq 0$ và $f_y \neq 0$, nên theo @prop:rsurf-identity nó trùng với $\omega_P$ ở mọi nơi có $t \neq 0$.

*Tính độc lập.* Cho $\omega_P = 0$. Gần một điểm của phần afin, một trong hai biểu thức $dx/f_y$ và $- dy/f_x$ là một vi phân không có không điểm, nên $P = 0$ tại mỗi điểm của phần afin, một tập vô hạn. Đa thức $f$ bất khả quy, vì $F$ bất khả quy (@exr:rsurf-irreducible) và không là bội của $Z$. Nếu $P \neq 0$ thì $f$ không chia hết $P$, vì $\deg P < d$. Khi đó $f$ và $P$ chỉ có hữu hạn không điểm chung, mâu thuẫn. Các đa thức bậc không quá $d - 3$ có cơ sở $x^a y^b$ với $a + b \leq d - 3$, gồm $\binom{d - 1}{2}$ phần tử.
:::

::: example ex:sdf-klein-fermat (Đường bậc bốn Klein và các đường cong Fermat)
Với đường bậc bốn Klein $f = x^3 y + y^3 + x$, ta có $d = 4$ và $f_y = x^3 + 3 y^2$. Ba vi phân $dx/f_y$, $x \, dx/f_y$ và $y \, dx/f_y$ chỉnh hình và độc lập tuyến tính, và giống bằng $3$. Trên đường cong Fermat $x^d + y^d = 1$ ta có $f_y = d \, y^{d - 1}$. Vậy các dạng $x^a y^b \, dx/y^{d - 1}$ với $a + b \leq d - 3$ là chỉnh hình. Với $d = 3$, đây là một dạng duy nhất $dx/y^2$.
:::

Trong cả hai họ, số vi phân tìm được đúng bằng giống $g$. Theo @exr:sdf-upper-bound ta có $\dim \Omega(X) \leq g$, nên @eq:sdf-hyperelliptic-differentials là một cơ sở của $\Omega(X)$, và các $\omega_P$ là toàn bộ $\Omega(C)$. Chương 4 chứng minh $\dim \Omega(X) = g$ với mỗi mặt compact $X$ giống $g$.

::: check chk:sdf-holomorphic
1. Tìm cấp của $z^2 \, dz/(z - 1)$ tại mỗi điểm của $\mathbb{P}^1$.
2. Viết một cơ sở của không gian @eq:sdf-hyperelliptic-differentials cho $y^2 = x^8 - 1$, và tìm các không điểm của $dx/y$.
3. Trên đường cong Fermat bậc $4$, viết ba dạng của @thm:sdf-plane-curve-differentials.
:::
