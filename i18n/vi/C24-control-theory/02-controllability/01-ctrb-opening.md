---
title: Hai cây chổi trên một chiếc xe
source: content/C24-control-theory/02-controllability/01-ctrb-opening.md
source_hash: "a6f17ac5"
translator: agent
reviewed_by: ""
---

Một chiếc xe mang hai con lắc ngược đặt cạnh nhau, như trong @fig:ctrb-two-pendulums. Các thanh có độ dài $\ell_1$ và $\ell_2$, và chúng quay quanh các trục gắn trên xe. Điều khiển $u$ là gia tốc của xe. Với các góc nhỏ, mỗi thanh tuân theo phương trình của cây chổi trong Chương 1,
$$ \theta_1'' = \frac{g}{\ell_1} \theta_1 - \frac{u}{\ell_1} , \qquad \theta_2'' = \frac{g}{\ell_2} \theta_2 - \frac{u}{\ell_2} , $$ {#eq:ctrb-pendulums}
trong đó $g$ là gia tốc trọng trường. Cả hai thanh chịu cùng một $u$. Với mô hình tuyến tính này, từ mọi điểm xuất phát, một chiếc xe có đưa được cả hai thanh về trạng thái đứng yên ở vị trí thẳng đứng phía trên không?

## Hai thanh bằng nhau

Cho $\ell_1 = \ell_2 = \ell$, và đặt $\delta = \theta_1 - \theta_2$. Trừ hai phương trình của @eq:ctrb-pendulums cho nhau. Điều khiển bị triệt tiêu, và
$$ \delta'' = \frac{g}{\ell} \delta . $$
Vậy $\delta(t) = \delta(0) \cosh(\omega t) + \delta'(0) \sinh(\omega t) / \omega$ với $\omega = \sqrt{g / \ell}$, với mọi điều khiển. Nếu $\delta(0) = 1$ và $\delta'(0) = 0$, thì $\delta(t) \ge 1$ với mọi $t \ge 0$, và hai thanh không bao giờ cùng thẳng đứng. Không điều khiển nào thay đổi được điều này. Hai thanh bằng nhau tạo thành một thanh mà xe di chuyển được và một hiệu mà xe không tác động tới được.

## Hai thanh khác nhau

Bây giờ cho $\ell_1 \ne \ell_2$. Với trạng thái $x = (\theta_1, \theta_1', \theta_2, \theta_2')$, hệ là $x' = Ax + bu$, trong đó ta đặt $a_i = g / \ell_i$ và $c_i = 1 / \ell_i$ và
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ a_1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & a_2 & 0 \end{bmatrix} , \qquad b = -\begin{bmatrix} 0 \\ c_1 \\ 0 \\ c_2 \end{bmatrix} . $$
Bây giờ hiệu $\delta$ không còn độc lập với $u$, nhưng điều này chưa chỉ ra rằng $u$ có thể đưa nó tới nơi ta muốn. @sec:ctrb-kalman chứng minh rằng một con số quyết định tất cả: hệ có thể được đưa từ mọi trạng thái tới mọi trạng thái khi và chỉ khi ma trận $[b, Ab, A^2 b, A^3 b]$ cỡ $4 \times 4$ khả nghịch. Mục này tính con số đó.

::: example ex:ctrb-pendulum-determinant (Định thức của hai con lắc)
Nhân với $A$ ba lần:
$$ Ab = -\begin{bmatrix} c_1 \\ 0 \\ c_2 \\ 0 \end{bmatrix} , \qquad A^2 b = -\begin{bmatrix} 0 \\ a_1 c_1 \\ 0 \\ a_2 c_2 \end{bmatrix} , \qquad A^3 b = -\begin{bmatrix} a_1 c_1 \\ 0 \\ a_2 c_2 \\ 0 \end{bmatrix} . $$
Cả bốn cột đều mang thừa số $-1$, và $(-1)^4 = 1$. Sắp các hàng theo thứ tự $2, 4, 1, 3$, một chu trình độ dài bốn với dấu $-1$. Sắp các cột theo thứ tự $1, 3, 2, 4$, một phép đổi chỗ với dấu $-1$. Hai dấu triệt tiêu nhau, và ma trận trở thành ma trận chéo khối với hai khối bằng nhau
$$ N = \begin{bmatrix} c_1 & a_1 c_1 \\ c_2 & a_2 c_2 \end{bmatrix} , \qquad \det N = c_1 c_2 (a_2 - a_1) = \frac{g (\ell_1 - \ell_2)}{\ell_1^2 \ell_2^2} . $$
Vậy
$$ \det [b, Ab, A^2 b, A^3 b] = (\det N)^2 = \frac{g^2 (\ell_1 - \ell_2)^2}{\ell_1^4 \ell_2^4} . $$ {#eq:ctrb-pendulum-det}
Định thức này bằng $0$ khi và chỉ khi $\ell_1 = \ell_2$. Với $\ell_1 = 1 \, \mathrm{m}$, $\ell_2 = 0.5 \, \mathrm{m}$ và $g = 9.81 \, \mathrm{m/s^2}$, giá trị của nó là $384.9444$, và chương trình của chương này (`examples/C24/linsys`) tính ra cùng giá trị đó từ ma trận.
:::

Số trong @eq:ctrb-pendulum-det nhỏ khi hai độ dài gần nhau. Khi đó các thanh vẫn giữ thăng bằng được, nhưng các điều khiển phải lớn. @sec:ctrb-cost làm điều này chính xác bằng năng lượng nhỏ nhất của một điều khiển. Ví dụ này cũng cho thấy khuôn mẫu của cả chương. Một điều khiển tác động lên trạng thái qua $b$ trong khoảnh khắc đầu tiên, qua $Ab$ ở cấp thời gian tiếp theo, và cứ thế. Hệ có thể được đưa tới mọi nơi khi các hướng này sinh ra $\mathbb{R}^n$.

::: check chk:ctrb-opening
1. Với $\ell_1 = \ell_2$, điều khiển không tới được tổ hợp nào của các trạng thái? Hãy viết nó dưới dạng một hàm của $x$.
2. Tính giá trị của @eq:ctrb-pendulum-det với $\ell_1 = 2 \, \mathrm{m}$, $\ell_2 = 3 \, \mathrm{m}$ và $g = 9.81 \, \mathrm{m/s^2}$.
3. Thêm một con lắc thứ ba có độ dài $\ell_3$. Không cần tính toán, bạn đoán điều kiện nào cho ba độ dài?
:::
