---
title: "Thời gian và năng lượng"
source: content/C8-classical-mechanics/05-symmetry-noether/05-symn-time.md
source_hash: "e16878da"
translator: agent
reviewed_by: ""
---

Chương 2 đã chứng minh rằng năng lượng không đổi khi $L$ không phụ thuộc vào $t$. Đây là một đối xứng dưới các phép tịnh tiến thời gian. Nhưng một phép tịnh tiến như vậy không phải là một ánh xạ của $Q$. Ta thêm thời gian vào không gian cấu hình [@arnold1989, §20].

## Thời gian như một tọa độ

Cho $L$ là một Lagrangian trên $Q$ có thể phụ thuộc vào $t$. Mô tả một đường cong trong $Q$ bằng một tham số $\tau$ không nhất thiết là thời gian: $q = q(\tau)$, $t = t(\tau)$ với $dt/d\tau > 0$. Đây là một đường cong trong không gian cấu hình mở rộng $Q \times \mathbb{R}$. Viết $(w, u)$ cho vận tốc $(dq/d\tau, dt/d\tau)$ của nó. Vận tốc trong $Q$ là $w/u$, và $dt = u\,d\tau$. Vậy tác dụng $\int L\,dt$ là tích phân theo $\tau$ của
$$ \hat{L}(q, t, w, u) = L\Bigl(q, \frac wu, t\Bigr)u , \qquad u > 0 . $$ {#eq:symn-extended}
Đây là một Lagrangian trên $Q \times \mathbb{R}$, xác định trên phần mở $u > 0$ của phân thớ tiếp xúc. Các phương trình Lagrange và chứng minh của @thm:symn-noether chỉ dùng các giá trị của Lagrangian gần đường cong đã nâng, nên chúng cũng đúng cho $\hat{L}$.

::: proposition prop:symn-energy (Năng lượng là tích phân của các phép tịnh tiến thời gian) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
1. Động lượng của tọa độ $t$ là $\partial\hat{L}/\partial u = -E(q, w/u, t)$, với hàm năng lượng $E$ của $L$.
2. Một đường cong $q(t)$ là một chuyển động của $(Q, L)$ khi và chỉ khi, với mọi tham số $\tau$ có $dt/d\tau > 0$, đường cong $(q(\tau), t(\tau))$ thỏa mãn các phương trình Lagrange của $\hat{L}$.
3. Nếu $L$ không phụ thuộc vào $t$, thì các phép tịnh tiến $h_s(q, t) = (q, t + s)$ giữ nguyên $\hat{L}$, và tích phân Noether của chúng là $-E$.
:::

::: proof
1. Quy tắc dây chuyền và @def:lagm-energy-function cho, tại $v = w/u$,
$$ \frac{\partial\hat{L}}{\partial u} = L - \sum_i \frac{w^i}{u}\frac{\partial L}{\partial v^i} = L - \sum_i v^i\frac{\partial L}{\partial v^i} = -E , \qquad \frac{\partial\hat{L}}{\partial w^i} = \frac{\partial L}{\partial v^i} . $$ {#eq:symn-extended-momenta}
2. Vì $d/d\tau = u\,d/dt$, phương trình của $\hat{L}$ cho $q^i$ là $u\bigl( \frac{d}{dt}\frac{\partial L}{\partial v^i} - \frac{\partial L}{\partial q^i} \bigr) = 0$, tức là phương trình Lagrange của $L$. Phương trình cho $t$ là $u\bigl( -\frac{dE}{dt} - \frac{\partial L}{\partial t} \bigr) = 0$. Nó đúng dọc theo mỗi chuyển động theo @thm:lagm-energy.
3. Nếu $L$ không phụ thuộc vào $t$, thì $t$ không xuất hiện trong $\hat{L}$. Phần tử sinh là $\partial/\partial t$, và @eq:symn-noether-integral cùng với phần 1 cho $-E$.
:::

Vậy năng lượng ứng với thời gian như động lượng ứng với không gian, với một dấu trừ. Phương trình cho $t$ suy ra từ $n$ phương trình còn lại, vì ta có thể chọn tham số $\tau$ tùy ý. @exr:symn-noether1918 làm cho điều này chính xác.

::: example ex:symn-turning-field (Một trường quay)
Cho một trường quay quanh trục $z$ với tốc độ $\Omega$, nên $U(\mathbf{x}, t) = U_0(R_{-\Omega t}\mathbf{x})$, trong đó $R_\alpha$ là phép quay một góc $\alpha$. Nói chung cả $E$ lẫn $M_z$ đều không là hằng số. Nhưng các ánh xạ
$$ h_s(\mathbf{x}, t) = (R_{\Omega s}\mathbf{x}, t + s) $$
của $\mathbb{R}^3 \times \mathbb{R}$ giữ nguyên $\hat{L}$. Phần tử sinh của chúng là $(\Omega\mathbf{e}_3 \times \mathbf{x}, 1)$, nên tích phân Noether là
$$ I = \Omega M_z - E . $$ {#eq:symn-turning}
Trong hệ quy chiếu quay cùng với trường, $\mathbf{x} = R_{\Omega t}\mathbf{y}$ và $\mathbf{x}' = R_{\Omega t}(\mathbf{y}' + \Omega\mathbf{e}_3 \times \mathbf{y})$. Điều này cho
$$ E - \Omega M_z = \tfrac12m\lvert\mathbf{y}'\rvert^2 + U_0(\mathbf{y}) - \tfrac12m\lvert\Omega\mathbf{e}_3 \times \mathbf{y}\rvert^2 . $$
Đây là hàm năng lượng @eq:lagm-frame-energy của hệ quy chiếu quay. Trong thiên văn học nó được gọi là tích phân Jacobi [@jacobi1836], và bạn dùng nó trong @exr:symn-jacobi.
:::

## Các ánh xạ thay đổi L một đạo hàm theo thời gian

Một chuyển động đều $\mathbf{x} \mapsto \mathbf{x} + \mathbf{u}t$ biến các chuyển động của $N$ điểm thành các chuyển động, theo nguyên lý Galileo. Nhưng nó làm thay đổi động năng, nên nó không giữ nguyên $L$. Nó làm $L$ thay đổi một đạo hàm theo thời gian của một hàm, và một số hạng như vậy không làm thay đổi các phương trình (@prop:lagm-gauge). Định lý Noether có một dạng cho trường hợp này.

::: proposition prop:symn-up-to-derivative (Đối xứng sai khác một đạo hàm theo thời gian) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $X(q, t)$ là một trường vectơ trên $Q$ và $f(q, t)$ là một hàm, cả hai đều trơn. Giả sử với mỗi đường cong trơn $q(t)$ trong một bản đồ
$$ \sum_i \Bigl( \frac{\partial L}{\partial q^i}X^i + \frac{\partial L}{\partial v^i}\frac{d}{dt}X^i(q, t) \Bigr) = \frac{d}{dt}f(q, t) . $$ {#eq:symn-quasi}
Khi đó $\sum_i \frac{\partial L}{\partial v^i}X^i - f$ không đổi dọc theo mỗi chuyển động.
:::

Vế trái của @eq:symn-quasi là độ thay đổi bậc nhất của $L$ dọc theo đường cong khi đường cong dời theo hướng $X$. Với $f = 0$ và một $X$ không chứa $t$, đây là phần thứ nhất của @thm:symn-noether. Bạn chứng minh mệnh đề này trong @exr:symn-noether.

::: proposition prop:symn-boost (Các chuyển động đều cho chuyển động của khối tâm)
Cho $L = \frac12\sum_i m_i\lvert\mathbf{v}_i\rvert^2 - U(\mathbf{x})$, trong đó $U$ không thay đổi khi mọi điểm dời theo cùng một vectơ. Đặt $m = \sum_i m_i$. Với $\mathbf{u} \in \mathbb{R}^3$, đặt $h_s(\mathbf{x}_i) = \mathbf{x}_i + st\mathbf{u}$. Dọc theo mỗi đường cong, $h_s$ làm $L$ thay đổi một lượng
$$ \frac{d}{dt}\Bigl( s\,m\mathbf{X} \cdot \mathbf{u} + \tfrac12s^2m\lvert\mathbf{u}\rvert^2t \Bigr) , $$ {#eq:symn-boost}
và dọc theo mỗi chuyển động $\mathbf{K} \cdot \mathbf{u}$ không đổi, trong đó $\mathbf{K} = m\mathbf{X} - t\mathbf{P}$.
:::

::: lean prop:symn-boost
:::

Chứng minh là @exr:symn-boost. Công thức của $\mathbf{K}$ chứa $t$. Vậy $\mathbf{K}$ là một hàm trên $TQ \times \mathbb{R}$, và không là một tích phân đầu của trường $Z$ trên $TQ$.

| Đối xứng | Tích phân | Cần có |
| --- | --- | --- |
| phép tịnh tiến trong không gian | $\mathbf{P}$ | $U$ không thay đổi dưới các phép tịnh tiến |
| phép quay | $\mathbf{M}$ | $U$ không thay đổi dưới các phép quay quanh gốc tọa độ |
| phép tịnh tiến thời gian | $E$ | $L$ không phụ thuộc vào $t$ |
| chuyển động đều, sai khác $df/dt$ | $m\mathbf{X} - t\mathbf{P}$ | $U$ không thay đổi dưới các phép tịnh tiến |

::: check chk:symn-time
1. Tính $\hat{L}$ với $L = \frac12mv^2 - U(q)$, và kiểm tra rằng $\partial\hat{L}/\partial u = -E$.
2. Một hạt cườm chuyển động trên một vòng mà một động cơ quay quanh đường kính thẳng đứng của nó với tốc độ không đổi. Hàm năng lượng có không đổi không? Nó có phải là $T + U$ không?
3. Với một điểm tự do trên một đường thẳng, viết $K = mx - tp$ dọc theo $x = x_0 + v_0t$. Giá trị của nó là gì?
:::
