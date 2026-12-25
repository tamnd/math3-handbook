---
title: "Các tích phân từ tính đối xứng"
source: content/C8-classical-mechanics/05-symmetry-noether/01-symn-opening.md
source_hash: "79b8df68"
translator: agent
reviewed_by: ""
---

Vì sao một trường không thay đổi dưới các phép tịnh tiến dọc theo $z$ lại giữ thành phần theo $z$ của động lượng? Trong dạng của Newton câu trả lời rất ngắn. Lực dọc theo $z$ là $-\partial U/\partial z = 0$, nên $mz'' = 0$. Dạng Lagrange của lập luận này đúng cho mọi tọa độ, kể cả cho một góc [@landau1976, §7; @arnold1989, Chapter 3].

## Các tọa độ cyclic

Cho $(Q, L)$ là một [[lagrangian-system|hệ Lagrangian]] và $q = (q^1, \dots, q^n)$ là một bản đồ của $Q$, với bản đồ tự nhiên $(q, v)$ của $TQ$. Hàm
$$ p_i = \frac{\partial L}{\partial v^i} $$ {#eq:symn-momentum}
là động lượng suy rộng của tọa độ $q^i$. Với một điểm có khối lượng $m$, $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$ và các tọa độ Descartes, $p_i = mv^i$ là một thành phần của động lượng thông thường.

::: definition def:symn-cyclic (Tọa độ cyclic)
Tọa độ $q^1$ của một bản đồ là một **tọa độ cyclic** của $L$ nếu $\partial L/\partial q^1 = 0$ trong bản đồ tự nhiên. Nó còn được gọi là một tọa độ bỏ qua được. Vận tốc $v^1$ vẫn có thể xuất hiện trong $L$.
:::

::: lean def:symn-cyclic
:::

::: proposition prop:symn-cyclic (Động lượng của một tọa độ cyclic)
Cho $q^1$ là một tọa độ cyclic của $L$. Khi đó $p_1$ không đổi dọc theo mỗi chuyển động, chừng nào chuyển động còn ở trong bản đồ. Ngược lại, giả sử $L$ không phụ thuộc vào $t$, ma trận $W = (\partial^2L/\partial v^i\partial v^j)$ khả nghịch trên $TQ$, và $p_1$ không đổi dọc theo mỗi chuyển động trong bản đồ. Khi đó $q^1$ là cyclic.
:::

::: proof
Dọc theo một chuyển động, phương trình Lagrange @eq:lagm-lagrange với $i = 1$ là
$$ \frac{dp_1}{dt} = \frac{\partial L}{\partial q^1}(q, q', t) . $$ {#eq:symn-p-rate}
Nếu $q^1$ là cyclic, thì vế phải bằng $0$. Với chiều ngược lại, lấy một điểm bất kỳ $(q_0, v_0)$ của bản đồ tự nhiên. Theo @prop:lagm-second-order-field có một chuyển động xuất phát từ đó. Với nó, vế trái của @eq:symn-p-rate bằng $0$ lúc xuất phát, nên $\partial L/\partial q^1 = 0$ tại $(q_0, v_0)$.
:::

::: lean prop:symn-cyclic
:::

Khi $W$ khả nghịch, các chuyển động là các đường cong tích phân của một trường $Z$ trên $TQ$ (@prop:lagm-second-order-field). Khi đó một hàm trên $TQ$ không đổi dọc theo mỗi chuyển động là một [[first-integral|tích phân đầu]] của $Z$ theo nghĩa của @def:exu-first-integral. Ta thường nói gọn là tích phân, kể cả với các hàm phụ thuộc vào $t$.

## Phép tịnh tiến và phép quay

Các phép tịnh tiến. Cho $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$, và giả sử $U$ không thay đổi dưới các phép tịnh tiến dọc theo $z$. Khi đó $z$ là cyclic, và $p_z = mz'$ không đổi. Nếu $U$ không thay đổi dưới mọi phép tịnh tiến trong mặt phẳng $(y, z)$, thì hai thành phần của động lượng không đổi.

Các phép quay. Lấy tọa độ cực $x = r\cos\theta$, $y = r\sin\theta$ trong mặt phẳng, và một thế năng $U(r)$. Theo @eq:nwtn-polar-velocity,
$$ L = \tfrac12m\bigl( r'^2 + r^2\theta'^2 \bigr) - U(r) , \qquad p_\theta = mr^2\theta' . $$ {#eq:symn-polar}
Trường không thay đổi dưới các phép quay quanh gốc tọa độ, nên góc $\theta$ là cyclic. Động lượng $p_\theta$ của nó là mômen động lượng $M$ của @eq:nwtn-m-polar. @fig:symn-cyclic cho thấy một chuyển động trong cả hai bản đồ.

::: figure fig:symn-cyclic {fig=c8-symn-cyclic width=1.0}
Một chuyển động trong trường xuyên tâm $U = \frac12r^2$, với $m = 1$. (a) Trong mặt phẳng, với một số vị trí của nó cách đều nhau về thời gian. (b) Cùng chuyển động đó trong bản đồ cực. Một phép tịnh tiến thẳng đứng của đường cong trong (b) cho một chuyển động khác, vì $\theta$ không xuất hiện trong $L$. Góc tăng chậm ở nơi $r$ lớn, và $r^2\theta'$ không đổi.
:::

Vậy động lượng của một góc là một mômen động lượng, và động lượng của một độ dài là một động lượng thông thường. Hai định luật là một định luật, nhìn trong hai bản đồ. Việc chọn bản đồ là quan trọng: trong tọa độ Descartes cả $x$ lẫn $y$ đều không là cyclic trong @eq:symn-polar, và cùng đối xứng đó thì khó thấy.

::: example ex:symn-two-shifts (Hai vật trên một đường thẳng)
Cho hai điểm trên một đường thẳng hút nhau, với $L = \frac12m_1v_1^2 + \frac12m_2v_2^2 - U(x_1 - x_2)$. Không tọa độ nào là cyclic. Dùng vị trí tương đối $x = x_1 - x_2$ và $X = x_2$. Các vận tốc là $v_1 = x' + X'$ và $v_2 = X'$, nên $X$ không xuất hiện trong $L$, và
$$ p_X = m_1(x' + X') + m_2X' = m_1v_1 + m_2v_2 . $$
Động lượng toàn phần không đổi. Tọa độ mới $X$ dời cả hai điểm cùng nhau, và đây là đối xứng của hệ.
:::

::: pitfall pit:symn-momentum (Động lượng không phải lúc nào cũng là $mv$)
Với một điện tích trong từ trường $\mathbf{B} = B\mathbf{e}_3$, lấy $\mathbf{A} = B(0, x, 0)$ trong @eq:lagm-charge-l và không có điện trường. Khi đó $L = \frac12m\lvert\mathbf{v}\rvert^2 + eBxv_y$, và $y$ và $z$ là cyclic. Hằng số ứng với $y$ là $p_y = my' + eBx$, còn $my'$ thì thay đổi. Hãy tính $\partial L/\partial v^i$ mỗi lần.
:::

Phương pháp này cần một bản đồ trong đó đối xứng tịnh tiến một tọa độ. Với một phần nhỏ của $Q$ thường có một bản đồ như vậy, nhưng có thể khó tìm ra nó, và nó hiếm khi phủ cả $Q$. Các mục tiếp theo bỏ bản đồ đi. Chúng bắt đầu từ các ánh xạ, không phải từ các tọa độ.

::: check chk:symn-opening
1. Cho $L = \frac12m(x'^2 + y'^2 + z'^2) - U(x^2 + y^2)$. Những tọa độ nào là cyclic trong bản đồ $(x, y, z)$, và những tọa độ nào trong tọa độ trụ $(r, \theta, z)$?
2. Cho $L = \frac12(1 + q_1^2)v_2^2 + \frac12v_1^2$. Hãy tìm tọa độ cyclic và động lượng của nó. $v_2$ có không đổi không?
3. Một vật rơi với $L = \frac12mz'^2 - mgz$. $z$ có là cyclic không? $p_z$ thay đổi thế nào?
:::
