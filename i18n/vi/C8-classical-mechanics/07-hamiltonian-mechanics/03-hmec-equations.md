---
title: "Các phương trình Hamilton"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/03-hmec-equations.md
source_hash: "43349158"
translator: agent
reviewed_by: ""
---

Các phương trình Lagrange là $n$ phương trình cấp hai cho $q(t)$. Theo các biến $(q, p)$ chúng trở thành $2n$ phương trình cấp một, và một hàm cho tất cả các phương trình đó.

## Hàm Hamilton

::: definition def:hmec-hamiltonian-function (Hàm Hamilton) {lean="none: math3-lean có định nghĩa này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $L$ là một Lagrangian siêu chính quy trên $Q$ và $E$ là hàm năng lượng của nó (@def:lagm-energy-function). Khi đó **hàm Hamilton** của $L$ là hàm $H = E \circ (\mathbb{F}L)^{-1}$ trên $T^*Q$. Trong một bản đồ tự nhiên
$$ H(q, p) = \sum_{i=1}^n p_iv^i - L(q, v) , \qquad \text{trong đó } v \text{ là nghiệm của } p = \frac{\partial L}{\partial v}(q, v) . $$ {#eq:hmec-hamiltonian}
Nếu $L$ phụ thuộc $t$, thì $H$ cũng vậy.
:::

Hàm năng lượng là $E = \sum v^i\,\partial L/\partial v^i - L$, nên hai cách mô tả trùng nhau. Nếu $v \mapsto L(q, v)$ lồi như trong @prop:hmec-legendre-involution, thì $p \mapsto H(q, p)$ là biến đổi Legendre của nó. Trong trường hợp đó biến đổi của $H$ cho lại $L$.

Với một hệ tự nhiên $p = Wv$ và $T = \frac12v \cdot Wv$. Theo @ex:hmec-quadratic,
$$ H(q, p) = \tfrac12p \cdot W(q)^{-1}p + U(q) , \qquad H = T + U . $$ {#eq:hmec-natural}

::: pitfall pit:hmec-express (H là một hàm của q và p)
Công thức $\sum p_iv^i - L$ chỉ cho $H$ sau khi $v$ được thay bằng biểu thức của nó theo $q$ và $p$. Đạo hàm riêng $\partial H/\partial q^i$ được lấy khi giữ $p$ cố định, còn $\partial L/\partial q^i$ khi giữ $v$ cố định. Với $L = \frac12mr^2\theta'^2$ đạo hàm thứ nhất là $\partial H/\partial r = -p_\theta^2/(mr^3)$ và đạo hàm thứ hai là $mr\theta'^2 = p_\theta^2/(mr^3)$. Chúng có dấu ngược nhau.
:::

## Các phương trình

::: theorem thm:hmec-hamilton-equations (Các phương trình Hamilton) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $L$ là một Lagrangian siêu chính quy trên $Q$, có thể phụ thuộc $t$, và cho $H$ là hàm Hamilton của nó.

1. Một đường cong $q(t)$ trong $Q$ là một chuyển động của $L$ khi và chỉ khi đường cong $(q, p)(t) = \mathbb{F}L(q(t), q'(t))$ trong $T^*Q$ thỏa mãn các **phương trình Hamilton** trong các bản đồ tự nhiên:
    $$ \frac{dq^i}{dt} = \frac{\partial H}{\partial p_i} , \qquad \frac{dp_i}{dt} = -\frac{\partial H}{\partial q^i} , \qquad i = 1, \dots, n . $$ {#eq:hmec-hamilton}
2. Mỗi nghiệm $(q, p)(t)$ của @eq:hmec-hamilton có dạng này. Vậy $q(t)$ là một chuyển động, và $p = \mathbb{F}L(q, q')$.
3. Dọc theo mỗi nghiệm $dH/dt = \partial H/\partial t$, và tại các điểm tương ứng $\partial H/\partial t = -\partial L/\partial t$. Nói riêng, $H$ không đổi dọc theo mỗi nghiệm nếu $L$ không phụ thuộc $t$.
:::

::: proof
Ta làm việc trong một bản đồ tự nhiên. Ánh xạ $(t, q, v) \mapsto (t, q, \partial L/\partial v)$ trơn và là song ánh lên ảnh của nó, và định thức của đạo hàm của nó là $\det W \ne 0$. Vậy theo @thm:inverse-function nghịch đảo của nó trơn, và có dạng $(t, q, p) \mapsto (t, q, V(t, q, p))$. Khi đó
$$ H = \sum_j p_jV^j - L(t, q, V) , \qquad p_j = \frac{\partial L}{\partial v^j}(t, q, V) . $$
Ta lấy đạo hàm. Trong mỗi đạo hàm các số hạng chứa đạo hàm của $V$ có thừa số $p_j - \partial L/\partial v^j = 0$. Phần còn lại là
$$ \frac{\partial H}{\partial p_i} = V^i , \qquad \frac{\partial H}{\partial q^i} = -\frac{\partial L}{\partial q^i} , \qquad \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t} , $$ {#eq:hmec-derivatives}
trong đó các đạo hàm của $L$ được lấy tại $(t, q, V)$.

1. Cho $p(t) = \partial L/\partial v$ dọc theo $q(t)$. Khi đó $V = q'$, nên nửa thứ nhất của @eq:hmec-hamilton đúng với mọi đường cong $q(t)$. Nửa thứ hai nói rằng $\frac{d}{dt}\partial L/\partial v^i = \partial L/\partial q^i$ dọc theo đường cong, và đó là các phương trình Lagrange @eq:lagm-lagrange.
2. Cho $(q, p)(t)$ là một nghiệm. Nửa thứ nhất nói rằng $q' = V(t, q, p)$, nên $p = \mathbb{F}L(q, q')$. Bây giờ áp dụng phần 1.
3. Theo quy tắc dây chuyền và @eq:hmec-hamilton,
    $$ \frac{dH}{dt} = \sum_i \Bigl( \frac{\partial H}{\partial q^i}\frac{\partial H}{\partial p_i} - \frac{\partial H}{\partial p_i}\frac{\partial H}{\partial q^i} \Bigr) + \frac{\partial H}{\partial t} = \frac{\partial H}{\partial t} . $$
    Khẳng định còn lại nằm trong @eq:hmec-derivatives.
:::

Phần 3 là @thm:lagm-energy theo các biến mới. Nếu $H$ không chứa $q^i$, thì nửa thứ hai cho ngay $p_i' = 0$: động lượng của một tọa độ cyclic là một [[first-integral|tích phân đầu]].

N4 đã nghiên cứu các hệ $\mathbf{x}' = J\nabla H(\mathbf{x})$ với $J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix}$ trên các tập mở của $\mathbb{R}^{2n}$ (@def:lyap-hamiltonian). Với $\mathbf{x} = (q, p)$ chúng là các phương trình @eq:hmec-hamilton với một $H$ không phụ thuộc $t$. N4 đã lấy dạng của chúng làm điều cho trước. Bây giờ ta biết nó đến từ đâu: mỗi Lagrangian siêu chính quy không phụ thuộc $t$ cho một hệ như vậy trong mỗi bản đồ tự nhiên.

::: example ex:hmec-pendulum (Con lắc, từ L đến H)
Cho $\nu > 0$ là tần số góc của các dao động nhỏ của một con lắc có khối lượng $m$ và độ dài $\ell$. Khi đó $L = \frac12m\ell^2q'^2 + m\ell^2\nu^2\cos q$, như trong @ex:lagm-pendulum, vì gia tốc trọng trường là $\ell\nu^2$. Ta tính theo bốn bước.

1. Động lượng là $p = m\ell^2q'$, tức mômen động lượng quanh điểm treo.
2. Đường quay lại là $q' = p/(m\ell^2)$.
3. Vậy $H = pq' - L = \dfrac{p^2}{2m\ell^2} - m\ell^2\nu^2\cos q$.
4. Các phương trình Hamilton là $q' = p/(m\ell^2)$ và $p' = -m\ell^2\nu^2\sin q$. Gộp lại chúng cho $q'' = -\nu^2\sin q$. Theo đơn vị thời gian mà $\nu = 1$, đây là @eq:nwtn-pendulum.

Ta đo thời gian theo đơn vị $1/\nu$, động lượng theo đơn vị $m\ell^2\nu$, và năng lượng theo đơn vị $m\ell^2\nu^2$. Khi đó $H = \frac12p^2 - \cos q$, với $q' = p$ và $p' = -\sin q$. Đây là hệ của @fig:hmec-opening.
:::

::: example ex:hmec-time (Một Lagrangian phụ thuộc thời gian)
Cho $L = e^{ct}\bigl( \frac12mv^2 - U(q) \bigr)$ trên đường thẳng, với các hằng số $m > 0$ và $c > 0$. Khi đó $p = e^{ct}mv$ và
$$ H = e^{-ct}\frac{p^2}{2m} + e^{ct}U(q) . $$ {#eq:hmec-time}
Các phương trình Hamilton là $q' = e^{-ct}p/m$ và $p' = -e^{ct}U'(q)$. Ta khử $p$ và được $mq'' = -U'(q) - cmq'$. Đây là một điểm có ma sát. Vậy ma sát có thể có một hàm Hamilton, nhưng $H$ phụ thuộc thời gian và $p$ không phải là $mv$. Năng lượng $\frac12mv^2 + U$ là $e^{-ct}H$, và nó giảm trong khi điểm chuyển động.
:::

::: check chk:hmec-equations
1. Giải các phương trình Hamilton với $H = \frac12(p^2 + \nu^2q^2)$ với $q(0) = a$ và $p(0) = 0$. $(q, p)$ đi trên đường cong nào, và theo chiều nào?
2. Hàm $L(q, v)$ nào trên đường thẳng có $H = \frac34\lvert p\rvert^{4/3} + U(q)$ là biến đổi theo $v$? $L$ này có chính quy không?
3. Cho $H(q, p)$ không phụ thuộc $t$, và cho $z_*$ là một trạng thái nghỉ. Mọi nghiệm xuất phát gần $z_*$ có thể đều dần tới $z_*$ khi $t \to \infty$ không?
:::
