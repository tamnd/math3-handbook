---
title: "Ba dòng số"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/01-hpol-opening.md
source_hash: "57fa1c4d"
translator: agent
reviewed_by: ""
---

## Đếm các dạng trên một đường cong

Cho $k$ là một trường. Ta dùng các tọa độ $x, y, z, w$ của $\mathbb{P}^3_k$, và với $a \in k$ ta xét ánh xạ
$$ \mathbb{P}^1_k \to \mathbb{P}^3_k , \qquad (s : t) \mapsto (s^3 : s^2t : ast^2 : t^3) . $$ {#eq:hpol-curves}
Với $a \neq 0$, ảnh $C_a$ của nó là một [[twisted-cubic|đường bậc ba xoắn]]. Với $a = 0$, ảnh nằm trong mặt phẳng $z = 0$ và là đường cong $y^3 = x^2w$ trong mặt phẳng đó. Đường bậc ba phẳng này có một điểm lùi tại điểm $(0 : 0 : 0 : 1)$.

Có bao nhiêu dạng bậc $m$ khác nhau trên một đường cong như vậy? Ta thu hẹp mọi dạng bậc $m$ lên đường cong và lấy số chiều của không gian các thu hẹp.

*Trên $C_a$ với $a \neq 0$.* Một đơn thức bậc $m$ theo $s^3, s^2t, ast^2, t^3$ là một bội của $s^{3m-j}t^j$. Mọi $j$ từ $0$ đến $3m$ đều xuất hiện. Vậy với $m \geq 0$, các thu hẹp là tất cả các dạng bậc $3m$ theo $s$ và $t$, một không gian có số chiều $3m + 1$.

*Trên đường bậc ba phẳng.* Không gian các dạng bậc $m$ theo $x, y, w$ có số chiều $\binom{m+2}{2}$. Các dạng triệt tiêu trên đường bậc ba là các bội của $y^3 - x^2w$, và chúng lập thành một không gian có số chiều $\binom{m-1}{2}$ với $m \geq 1$. Hiệu là
$$ \binom{m+2}{2} - \binom{m-1}{2} = \frac{(m^2 + 3m + 2) - (m^2 - 3m + 2)}{2} = 3m \qquad (m \geq 1) . $$
Ta thấy lý do trên đường cong được tham số hóa. Các tích của $s^3$, $s^2t$ và $t^3$ cho ta mọi $s^{3m-j}t^j$, trừ đơn thức ứng với $j = 3m - 1$.

Vậy ta có hai dòng số, với $m = 0, 1, 2, \dots$:

| $m$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | công thức |
|---|---|---|---|---|---|---|---|
| đường bậc ba xoắn $C_a$ | $1$ | $4$ | $7$ | $10$ | $13$ | $16$ | $3m + 1$ |
| đường bậc ba phẳng | $1$ | $3$ | $6$ | $9$ | $12$ | $15$ | $3m$ với $m \geq 1$ |

Các đường cong $C_a$ tiến đến đường bậc ba phẳng khi $a$ dần đến $0$, nhưng các con số của chúng thì không.

## Dòng thứ ba

Ta xét các phương trình chứ không xét các điểm. Trên $C_a$, bốn dạng sau triệt tiêu:
$$ xz - ay^2 , \qquad yz - axw , \qquad z^2 - a^2yw , \qquad y^3 - x^2w . $$ {#eq:hpol-cubic-forms}
Tại $a = 0$, chúng trở thành $xz$, $yz$, $z^2$ và $y^3 - x^2w$. Dạng $z$ cũng triệt tiêu trên đường bậc ba phẳng, nhưng nó không có trong danh sách này. Hãy đếm các dạng bậc $m$ modulo iđêan $(xz, yz, z^2, y^3 - x^2w)$. Mỗi đơn thức có nhân tử $z$ đều bằng $0$, trừ $zw^{m-1}$. Các dạng không chứa $z$ cho ta số $3m$ của đường bậc ba phẳng. Vậy tổng lại là $3m + 1$ với $m \geq 1$, và là $1$ với $m = 0$:

| $m$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | công thức |
|---|---|---|---|---|---|---|---|
| $(xz, yz, z^2, y^3 - x^2w)$ | $1$ | $4$ | $7$ | $10$ | $13$ | $16$ | $3m + 1$ |

Số $1$ còn thiếu là đơn thức $zw^{m-1}$. Trong mảnh $w = 1$, đó là hàm $z$. Hàm này khác $0$ trên lược đồ xác định bởi bốn dạng ứng với $a = 0$, nhưng nó bị triệt tiêu khi nhân với $x$, với $y$ và với $z$. Vậy giá của hàm này là điểm lùi. Giới hạn của các đường cong $C_a$ là đường bậc ba phẳng cùng với một điểm nhúng tại điểm lùi, và điểm nhúng này hướng ra khỏi mặt phẳng. Mục 9.4 chứng minh rằng lược đồ này là giới hạn.

Dạng bậc ba là cần thiết. Với $a \neq 0$, ba dạng bậc hai sinh ra iđêan của $C_a$, vì $x(yz - axw) - y(xz - ay^2) = a(y^3 - x^2w)$. Tại $a = 0$, ba dạng bậc hai $xz, yz, z^2$ để lại cả mặt phẳng $z = 0$. Với $m = 3, 4, 5$, các con số của chúng là $11, 16, 22$, và như thế là quá nhiều. Làm sao ta biết rằng bốn dạng là đủ?

Câu trả lời là một định lý. Ba dòng số là các giá trị của các đa thức với $m \geq 1$, và đa thức của một họ các lược đồ con có cơ sở là một đường cong giữ nguyên khi và chỉ khi họ là phẳng. Vậy một danh sách phương trình là đủ dài khi số đếm của nó là $3m + 1$. Để chứng minh điều này, ta cần các đa thức cho các bó tùy ý. Đây là kế hoạch của bốn mục đầu.

::: check chk:hpol-opening

1. Các dòng của bảng đối với một đường thẳng trong $\mathbb{P}^3$ và đối với một đường conic trơn trong một mặt phẳng là gì?
2. Với $m = 1$, đơn thức $s^{3m-j}t^j$ nào bị thiếu trên đường bậc ba phẳng, và tọa độ nào của $\mathbb{P}^3$ cho ta đơn thức đó trên $C_a$?
3. Vì sao hàm $z$ không phải là hàm $0$ trên lược đồ $xz = yz = z^2 = y^3 - x^2w = 0$, mặc dù $z = 0$ tại mọi điểm của lược đồ này?
:::
