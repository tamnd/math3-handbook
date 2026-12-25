---
title: "Rút gọn theo một tọa độ cyclic"
source: content/C8-classical-mechanics/05-symmetry-noether/06-symn-routh.md
source_hash: "4f4210c3"
translator: agent
reviewed_by: ""
---

Trong Chương 1 trường xuyên tâm đã trở thành một bài toán trên nửa đường thẳng $r > 0$ với một thế năng hiệu dụng. Dạng tổng quát của bước này mang tên Routh. Nếu bạn biết động lượng của một tọa độ cyclic, bạn có thể bỏ tọa độ đó khỏi Lagrangian [@marsdenratiu1999, Chapter 8; @landau1976, §41].

## Hàm Routh

Cho $q^1$ là một tọa độ cyclic của $L$ trong một bản đồ, và viết $\bar{q} = (q^2, \dots, q^n)$ và $\bar{v} = (v^2, \dots, v^n)$ cho phần còn lại. Cố định một giá trị $c$ và xét các chuyển động có $p_1 = c$. Phương trình
$$ \frac{\partial L}{\partial v^1}(\bar{q}, v^1, \bar{v}, t) = c $$ {#eq:symn-level}
phải cho ta $v^1$. Để có điều đó ta giả thiết $\partial^2L/\partial(v^1)^2 \ne 0$. Theo [[implicit-function|định lý hàm ẩn]] (@thm:implicit-function), khi đó gần mỗi nghiệm của nó, @eq:symn-level có đúng một nghiệm trơn $v^1 = \psi(\bar{q}, \bar{v}, t)$. Với một hệ tự nhiên, $\partial^2L/\partial(v^1)^2 = g_{11} > 0$, phương trình tuyến tính theo $v^1$, và $\psi$ xác định khắp nơi.

::: definition def:symn-routhian (Hàm Routh)
Cho $q^1$ là cyclic và cho $v^1 = \psi(\bar{q}, \bar{v}, t)$ là nghiệm của @eq:symn-level. Hàm
$$ R(\bar{q}, \bar{v}, t) = L(\bar{q}, \psi, \bar{v}, t) - c\,\psi $$ {#eq:symn-routhian}
là **hàm Routh** của $L$ trên mức $p_1 = c$. Nó còn được gọi là Routhian.
:::

::: lean def:symn-routhian
:::

::: proposition prop:symn-routh (Phép rút gọn Routh)
Cho $q^1$ là cyclic, cho $\partial^2L/\partial(v^1)^2 \ne 0$, và cho $R$ là hàm Routh trên mức $p_1 = c$.

1. Dọc theo mỗi chuyển động có $p_1 = c$ và $v^1 = \psi$, các tọa độ $\bar{q}(t)$ thỏa mãn các phương trình Lagrange của $R$.
2. Ngược lại, cho $\bar{q}(t)$ thỏa mãn các phương trình Lagrange của $R$, và đặt $q^1(t) = q^1_0 + \int_{t_0}^t \psi(\bar{q}, \bar{q}', \tau)\,d\tau$. Khi đó $(q^1(t), \bar{q}(t))$ là một chuyển động của $L$ có $p_1 = c$.
:::

::: proof
Cho $y$ là một trong các biến $q^a$, $v^a$ với $a \ge 2$. Theo quy tắc dây chuyền,
$$ \frac{\partial R}{\partial y} = \frac{\partial L}{\partial y} + \Bigl( \frac{\partial L}{\partial v^1} - c \Bigr)\frac{\partial\psi}{\partial y} = \frac{\partial L}{\partial y} $$ {#eq:symn-routh-derivative}
tại $v^1 = \psi$, vì ngoặc bằng $0$ ở đó. Vậy dọc theo một đường cong có $(q^1)' = \psi$, các phương trình của $R$ cho $q^a$ là các phương trình của $L$ cho $q^a$. Đây là phần 1. Trong phần 2 đường cong có $(q^1)' = \psi$, nên nó thỏa mãn các phương trình của $L$ với $a \ge 2$. Phương trình cho $q^1$ là $\frac{d}{dt}p_1 = 0$, và nó đúng vì $p_1 = c$.
:::

::: lean prop:symn-routh
:::

Một hệ có $n$ bậc tự do đã trở thành một hệ có $n - 1$ bậc tự do. Cuối cùng, một tích phân cho lại tọa độ đã bỏ.

::: pitfall pit:symn-routh-sign (Trước hết hãy trừ $cv^1$)
Đặt $v^1 = \psi$ vào $L$ rồi dùng kết quả làm một Lagrangian là sai. Với trường xuyên tâm, điều này cho $\frac12mr'^2 + \frac{c^2}{2mr^2} - U$. Phương trình của nó có lực ly tâm với dấu sai.
:::

## Các hệ tự nhiên

Cho $L = \frac12\sum g_{ij}v^iv^j - U$ với $g_{ij}$ và $U$ không phụ thuộc vào $q^1$. Nếu $g_{1a} = 0$ với $a \ge 2$, thì $p_1 = g_{11}v^1$, $\psi = c/g_{11}$, và
$$ R = \frac12\sum_{a, b \ge 2} g_{ab}v^av^b - U_{\mathrm{eff}}(\bar{q}) , \qquad U_{\mathrm{eff}} = U + \frac{c^2}{2g_{11}} . $$ {#eq:symn-amended}
Vậy hệ đã rút gọn lại là một hệ tự nhiên, với một phần mới trong thế năng của nó. Nếu có $g_{1a} \ne 0$, thì với $\beta = \sum_a g_{1a}v^a$ cùng phép tính đó cho
$$ R = \frac12\sum_{a, b \ge 2} \Bigl( g_{ab} - \frac{g_{1a}g_{1b}}{g_{11}} \Bigr)v^av^b + \frac{c\beta}{g_{11}} - U - \frac{c^2}{2g_{11}} . $$ {#eq:symn-routh-general}
Số hạng $c\beta/g_{11}$ tuyến tính theo các vận tốc, giống như số hạng từ của @eq:lagm-charge-l.

::: example ex:symn-central (Trường xuyên tâm)
Với @eq:symn-polar tọa độ cyclic là $\theta$, với $g_{11} = mr^2$ và $c = M$. Vậy
$$ R = \tfrac12mr'^2 - \Bigl( U(r) + \frac{M^2}{2mr^2} \Bigr) . $$
Đây là [[effective-potential|thế năng hiệu dụng]] của @def:nwtn-effective-potential. Phương trình Lagrange của $R$ là @eq:nwtn-radial, và $\theta' = \psi = M/(mr^2)$.
:::

## Con lắc cầu

Lagrangian @eq:lagm-spherical-l có tọa độ cyclic $\varphi$, với $g_{11} = m\ell^2\sin^2\theta$ và không có số hạng hỗn hợp. Động lượng của nó là $p_\varphi = m\ell^2\sin^2\theta\,\varphi' = M_z$. Trên mức $M_z = c$, @eq:symn-amended cho
$$ R = \tfrac12m\ell^2\theta'^2 - U_{\mathrm{eff}}(\theta) , \qquad U_{\mathrm{eff}}(\theta) = \frac{c^2}{2m\ell^2\sin^2\theta} - mg\ell\cos\theta . $$ {#eq:symn-spherical-r}
Vậy con lắc trong không gian là một điểm trên khoảng $0 < \theta < \pi$. Với $c \ne 0$ thế năng tăng đến $+\infty$ ở cả hai đầu. Một chuyển động có năng lượng $E$ ở lại nơi $U_{\mathrm{eff}} \le E$, nên nó không bao giờ đến hai cực, là nơi bản đồ không dùng được.

::: pitfall pit:symn-poles (Mômen động lượng thẳng đứng bằng không)
Với $c = 0$ cả hai bức tường đều không có. Quả nặng ở trong một mặt phẳng thẳng đứng. Khi nó đi qua điểm thấp nhất hoặc điểm cao nhất, $\varphi$ nhảy một lượng $\pi$. Phép rút gọn chỉ đúng giữa hai lần đi qua. Với cả chuyển động, hãy dùng góc của con lắc phẳng, có thể âm.
:::

::: example ex:symn-spherical (Một con lắc được ném sang ngang)
Cho $m = \ell = g = 1$. Giữ quả nặng ở độ cao của tâm, $\theta = \pi/2$, và ném nó theo phương ngang với tốc độ $1$. Khi đó $c = 1$ và $E = \frac12$. Các điểm quay lại của $\theta$ thỏa mãn $U_{\mathrm{eff}}(\theta) = \frac12$. Với $z = \cos\theta$ điều này là
$$ (1 + 2z)(1 - z^2) = 1 , \qquad z\,(2 - z - 2z^2) = 0 . $$
Các nghiệm trong $(-1, 1)$ là $z = 0$ và $z = \frac14(\sqrt{17} - 1) = 0.780776$. Vậy $\theta$ chuyển động giữa $38.67$ độ và $90$ độ, như @fig:symn-reduced cho thấy. Theo phép tích phân số, một lần đu của $\theta$, xuống rồi lại lên, mất thời gian $3.4731$. Trong thời gian này $\varphi$ tăng $279.5$ độ. Vậy đường đi của @fig:symn-spherical-pendulum không khép lại sau một lần đu.
:::

::: figure fig:symn-reduced {fig=c8-symn-reduced width=0.85}
Thế năng hiệu dụng của con lắc cầu với $m = \ell = g = 1$ và $c = 1$. Chuyển động của @ex:symn-spherical có năng lượng $\frac12$ và ở trong dải tô bóng giữa hai điểm quay lại của nó.
:::

::: figure fig:symn-spherical-pendulum {fig=c8-symn-spherical-pendulum width=0.6}
Chuyển động của @ex:symn-spherical nhìn từ trên xuống, trong năm lần đu của $\theta$. Chấm là điểm xuất phát. Đường đi ở giữa đường tròn đơn vị, mà nó gặp ở độ cao của tâm, và đường tròn trong có bán kính $\sin 38.67^\circ$.
:::

::: check chk:symn-routh
1. Với $c$ nào thì $U_{\mathrm{eff}}$ của @eq:symn-spherical-r đạt cực tiểu tại $\theta = 60$ độ, nếu $m = \ell = g = 1$?
2. Cho $L = \frac12(v^1)^2 + v^1v^2 + (v^2)^2 - U(q^2)$. Hãy tính $R$ trên mức $p_1 = c$, và phương trình Lagrange cho $q^2$.
3. Vì sao phương pháp không dùng được với $L = q^2v^1 + \frac12(v^2)^2$?
:::
