---
title: Một góc và một khoảng cách
source: content/C24-control-theory/03-observability/01-obsv-opening.md
source_hash: "2225afd2"
translator: agent
reviewed_by: ""
---

Một vệ tinh chuyển động trên một quỹ đạo tròn bán kính $1$ với tốc độ góc $\omega$. Một trạm trên mặt đất theo dõi nó, và tại mỗi thời điểm trạm có thể đo một số. Trạm nên đo số nào, nếu nó muốn biết toàn bộ độ lệch của vệ tinh so với đường đi theo kế hoạch?

## Các phương trình

Ta dùng các tọa độ quay theo quỹ đạo, như trong @fig:obsv-satellite. Gọi $r$ là sai số của bán kính và $s$ là sai số của góc. Với các sai số nhỏ và không có lực đẩy, các phương trình chuyển động là
$$ r'' = 3 \omega^2 r + 2 \omega s' , \qquad s'' = -2 \omega r' , $$ {#eq:obsv-hill}
trong đó dấu phẩy trên chỉ đạo hàm theo thời gian $t$. Đặt $\tau = \omega t$. Khi đó $d/dt = \omega \, d/d\tau$. Chia các phương trình cho $\omega^2$. Với các đạo hàm theo $\tau$, chúng trở thành
$$ r'' = 3r + 2s' , \qquad s'' = -2r' . $$
Đây là các phương trình của @ex:ctrb-satellite với $u = 0$. Với đơn vị thời gian $1/\omega$, một vòng quỹ đạo mất thời gian $2\pi$. Từ đây trở đi ta dùng đơn vị này. Với trạng thái $x = (r, r', s, s')$, hệ là $x' = Ax$ với
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \end{bmatrix} . $$

Phương trình thứ hai lấy tích phân được một lần. Số $k = s' + 2r$ có đạo hàm $s'' + 2r' = 0$, nên nó là hằng số. Khi đó $r'' = 3r + 2(k - 2r) = -r + 2k$, và
$$ r(t) = 2k + (r_0 - 2k) \cos t + r_0' \sin t , \qquad k = s_0' + 2 r_0 , $$ {#eq:obsv-hill-radius}
trong đó $r_0$, $r_0'$, $s_0$ và $s_0'$ là các giá trị tại $t = 0$. Từ $s' = k - 2r$ ta được
$$ s(t) = s_0 - 3kt - 2(r_0 - 2k) \sin t + 2 r_0' (\cos t - 1) . $$

## Trạm đo góc

Cho đầu ra là $y = s$. Khi đó $y' = s'$, $y'' = -2r'$, và $y''' = -2r'' = -6r - 4s'$. Vậy các giá trị của $y$, $y'$, $y''$ và $y'''$ tại $t = 0$ cho
$$ \begin{aligned} s_0 &= y(0) , & s_0' &= y'(0) , \\ r_0' &= -\tfrac{1}{2} y''(0) , & r_0 &= -\tfrac{1}{6} \bigl( y'''(0) + 4 y'(0) \bigr) . \end{aligned} $$
Góc trên một khoảng thời gian ngắn bất kỳ cho biết toàn bộ trạng thái. Dưới dạng ma trận, bốn đạo hàm này là $C x^0$, $CA x^0$, $CA^2 x^0$ và $CA^3 x^0$ với $C = e_3^{\mathsf T}$. Bốn hàng là
$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ CA^3 \end{bmatrix} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \\ -6 & 0 & 0 & -4 \end{bmatrix} , $$
và ma trận này có định thức $-12$ và hạng $4$.

## Trạm đo khoảng cách

Cho đầu ra là $y = r$, nên $C = e_1^{\mathsf T}$. Theo @eq:obsv-hill-radius, đầu ra phụ thuộc vào $r_0$, $r_0'$ và $s_0'$, nhưng không phụ thuộc vào $s_0$. Hai điểm xuất phát chỉ khác nhau ở $s_0$ cho cùng một đầu ra tại mọi thời điểm. Trạng thái $(0, 0, 1, 0)$ là vệ tinh trên cùng đường tròn, đi trước vị trí theo kế hoạch một góc $1$. Nó ở yên đó, với $r = 0$ với mọi $t$, và bán kính hoàn toàn không cho thấy sai số nào. @fig:obsv-same-output cho thấy hai chuyển động như vậy.

Bốn hàng đó bây giờ là
$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ CA^3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & -1 & 0 & 0 \end{bmatrix} . $$
Cột thứ ba bằng $0$, hạng bằng $3$, và hạt nhân là bao tuyến tính của $e_3$. Hạt nhân chính là tập các trạng thái mà trạm không phân biệt được với $0$.

::: figure fig:obsv-same-output {fig=c24-obsv-same-output width=0.9}
Hai chuyển động có cùng bán kính. (a) Các đường đi trong mặt phẳng của $s$ và $r$ với các điểm xuất phát $(0.1, 0, 0, -0.2)$ và $(0.1, 0, 0.3, -0.2)$, hai elip khác nhau một phép dời $0.3$ theo $s$. Các chấm cho thấy cả hai chuyển động tại thời điểm $t = 1$, ở cùng một độ cao. (b) Đầu ra chung $r(t) = 0.1 \cos t$ với $0 \le t \le 4\pi$.
:::

::: example ex:obsv-satellite (Hai trạm)
Lấy điểm xuất phát $x^0 = (0.1, 0, 0, -0.2)$. Khi đó $k = -0.2 + 0.2 = 0$, nên $r(t) = 0.1 \cos t$ và $s(t) = -0.2 \sin t$. Vệ tinh chuyển động trên một elip nhỏ quanh vị trí theo kế hoạch của nó, và nó trở lại sau mỗi vòng quỹ đạo. Điểm xuất phát $x^0 + 0.3 e_3$ cho cùng $r$ và góc $0.3 - 0.2 \sin t$. Trạm đo góc thấy ngay phép dời $0.3$. Trạm đo khoảng cách thấy cùng một hàm $0.1 \cos t$ với cả hai điểm xuất phát. Đây là hai chuyển động của @fig:obsv-same-output.
:::

Quy luật này như nhau với mọi hệ tuyến tính: trạm nhìn thấy toàn bộ trạng thái khi các hàng $C, CA, \dots, CA^{n-1}$ có hạng $n$. Mục tiếp theo chứng minh điều này, và chỉ ra rằng độ dài của bản ghi không quan trọng.

::: check chk:obsv-opening
1. Trạm đo khoảng cách không tính được $s_0$. Nó có tính được $r_0$, $r_0'$ và $s_0'$ từ đầu ra không?
2. Một trạm thứ ba đo $s'$, tức là tốc độ thay đổi của góc. Tính bốn hàng $C$, $CA$, $CA^2$, $CA^3$ và hạng của chúng.
3. Lấy điểm xuất phát $(0.1, 0, 0, 0)$. Tính $k$ và $r(t)$. Vệ tinh có trở lại vị trí theo kế hoạch của nó không?
:::
