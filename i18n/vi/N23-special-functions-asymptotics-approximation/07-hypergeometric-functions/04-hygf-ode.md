---
title: "Phương trình vi phân và các hàm kề"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/04-hygf-ode.md
source_hash: "c3ddb890"
translator: agent
reviewed_by: ""
---

## Phương trình

Tỉ số của hai hệ số liên tiếp là một hàm hữu tỉ của $n$. Đối với hàm $F$, điều này có nghĩa là một phương trình vi phân tuyến tính với hệ số đa thức. Toán tử $\theta = z \frac{d}{dz}$ cho thấy rõ điều này, vì $\theta z^n = n z^n$.

::: proposition prop:hygf-ode (Phương trình siêu bội) {lean="none: Mathlib không có phương trình vi phân của hàm siêu bội"}
Xét phương trình
$$ z (1 - z) \, w'' + \big( c - (a + b + 1) z \big) \, w' - ab \, w = 0 . $$ {#eq:hygf-ode}

1. Nếu $c \notin \{0, -1, -2, \dots\}$ thì $F(a, b; c; z)$ là một nghiệm trên $\mathbb{C} \setminus [1, \infty)$. Mỗi nghiệm chỉnh hình ở gần $0$ là một bội hằng số của nghiệm này.
2. Nếu $c \notin \{2, 3, 4, \dots\}$ thì $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z)$ là một nghiệm trên $D = \mathbb{C} \setminus \big( (-\infty, 0] \cup [1, \infty) \big)$.
3. Trên một tập mở liên thông $G \subseteq \mathbb{C} \setminus \{0, 1\}$, các nghiệm chỉnh hình tạo thành một không gian vectơ có số chiều không vượt quá 2. Trên $D$, các nghiệm trong phần 1 và phần 2 tạo thành một cơ sở nếu $c \notin \mathbb{Z}$.
:::

::: proof
*Một dạng thứ hai của phương trình.* Vì $\theta^2 w = z^2 w'' + z w'$, một phép tính cho thấy $z$ nhân với vế trái của @eq:hygf-ode là $\theta (\theta + c - 1) w - z (\theta + a)(\theta + b) w$. Vậy với $z \ne 0$, phương trình là
$$ \theta (\theta + c - 1) \, w = z \, (\theta + a)(\theta + b) \, w . $$ {#eq:hygf-ode-theta}

*Phần 1.* Cho $w = \sum_n u_n z^n$ ở gần 0. Ta so sánh các hệ số của $z^{n+1}$ trong @eq:hygf-ode-theta. Hệ số của $z^0$ bằng 0 ở cả hai vế, và với $n \ge 0$
$$ (n + 1)(n + c) \, u_{n+1} = (n + a)(n + b) \, u_n . $$ {#eq:hygf-coefficient-recurrence}
Các hệ số của $F$ thỏa mãn hệ thức này. Nếu $c \notin \{0, -1, -2, \dots\}$ thì $u_0$ xác định mọi $u_n$, nên $w = u_0 F$. Hàm $F$ thỏa mãn phương trình ở gần 0, và theo định lý đồng nhất, $F$ thỏa mãn phương trình trên $\mathbb{C} \setminus [1, \infty)$.

*Phần 2.* Với một số $s$ và một hàm $v$ chỉnh hình trên $D$, ta có $\theta (z^s v) = z^s (\theta + s) v$. Ta thay $w = z^{1-c} v$ vào @eq:hygf-ode-theta và giản ước $z^{1-c}$:
$$ (\theta + 1 - c) \, \theta \, v = z \, (\theta + a - c + 1)(\theta + b - c + 1) \, v . $$
Đây lại là @eq:hygf-ode-theta, với $a - c + 1$, $b - c + 1$ và $2 - c$ thay cho $a$, $b$ và $c$. Vậy phần 1 cho nghiệm $v = F(a - c + 1, b - c + 1; 2 - c; z)$ nếu $2 - c \notin \{0, -1, -2, \dots\}$.

*Phần 3.* Cho $z_0 \in G$. Ở gần $z_0$, phương trình có dạng $w'' = p w' + q w$ với $p$ và $q$ chỉnh hình. Lấy đạo hàm nhiều lần, ta biểu diễn được mọi đạo hàm của $w$ tại $z_0$ qua $w(z_0)$ và $w'(z_0)$. Nếu cả hai số này bằng 0 thì chuỗi Taylor của $w$ bằng 0, và $w = 0$ trên $G$. Vậy ánh xạ tuyến tính $w \mapsto (w(z_0), w'(z_0))$ là đơn ánh, và số chiều không vượt quá 2.

Cho $c \notin \mathbb{Z}$, và giả sử $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z) = \lambda F(a, b; c; z)$ trên $D$. Cả hai hàm siêu bội đều bằng 1 tại 0. Vậy ở gần 0, hàm $z^{1-c}$ bằng một hàm chỉnh hình tại 0. Nhưng các giới hạn từ phía trên và từ phía dưới của $z^{1-c}$ tại một điểm của $(-\infty, 0)$ khác nhau một thừa số $e^{2 \pi i (1 - c)} \ne 1$. Đây là một mâu thuẫn. Vậy hai nghiệm độc lập tuyến tính, và tạo thành một cơ sở.
:::

Nếu $c = 1$ thì hai nghiệm bằng nhau. Khi đó nghiệm thứ hai chứa $\ln z$, theo phương pháp của @sec:frob-method. Nếu $c$ là một số nguyên khác thì một trong hai hàm không xác định, và nói chung lại xuất hiện một lôgarit.

Các điểm 0, 1 và $\infty$ là các điểm kỳ dị của phương trình. Các phép thế $z \to 1 - z$ và $z \to \frac1z$ hoán vị các điểm này. Bảng sau cho thấy dáng điệu của các nghiệm tại các điểm đó. Các hàng ứng với 1 và $\infty$ được rút ra từ mục tiếp theo.

| Điểm | Số mũ | Nghiệm |
| --- | --- | --- |
| $0$ | $0$ và $1 - c$ | như $1$ và $z^{1-c}$ |
| $1$ | $0$ và $c - a - b$ | như $1$ và $(1 - z)^{c-a-b}$ |
| $\infty$ | $a$ và $b$ | như $z^{-a}$ và $z^{-b}$ |

::: example ex:hygf-second-solution (Phương trình của arcsin)
Cho $a = b = \frac12$ và $c = \frac32$. Một nghiệm là $F(\frac12, \frac12; \frac32; z) = \frac{\arcsin \sqrt z}{\sqrt z}$. Nghiệm thứ hai là $z^{-1/2} F(0, 0; \frac12; z) = \frac{1}{\sqrt z}$. Vậy nghiệm tổng quát với $0 < z < 1$ là $\frac{1}{\sqrt z} (C_1 + C_2 \arcsin \sqrt z)$.
:::

## Các hệ thức kề

Gauss gọi hai hàm $F$ là kề nhau nếu một tham số sai khác 1 và các tham số còn lại bằng nhau. Ta chỉ viết tham số thay đổi: $F$ là $F(a, b; c; z)$, và $F(a + 1)$ là $F(a + 1, b; c; z)$. Một **hệ thức kề** (contiguous relation) là một hệ thức tuyến tính giữa $F$ và hai trong sáu hàm kề với $F$, với các hệ số là các hàm hữu tỉ của $a$, $b$, $c$ và $z$. Mỗi cách chọn hai hàm kề cho một hệ thức, nên có 15 hệ thức như vậy. Ta chứng minh ba hệ thức.

::: proposition prop:hygf-contiguous (Ba hệ thức kề) {lean="none: Mathlib không có hệ thức kề nào"}
Cho $c \notin \{0, -1, -2, \dots\}$ và $z \in \mathbb{C} \setminus [1, \infty)$. Khi đó
$$ (c - a) \, F(a - 1) + \big( 2a - c + (b - a) z \big) \, F + a (z - 1) \, F(a + 1) = 0 , $$ {#eq:hygf-contiguous-a}
$$ (b - a) \, F + a \, F(a + 1) - b \, F(b + 1) = 0 . $$ {#eq:hygf-contiguous-ab}
Nếu thêm vào đó $c \ne 1$ thì
$$ c (c - 1)(z - 1) \, F(c - 1) + c \big( c - 1 - (2c - a - b - 1) z \big) \, F + (c - a)(c - b) \, z \, F(c + 1) = 0 . $$ {#eq:hygf-contiguous-c}
:::

::: proof
Kế hoạch là viết mỗi hàm kề qua $F$ và $\theta F$. Khi đó hai hàm kề cho một hệ thức không chứa $\theta F$. Theo định lý đồng nhất, chỉ cần xét $|z| < 1$. Ta khẳng định rằng
$$ \begin{aligned} a \, F(a + 1) &= \theta F + a F , \qquad (c - 1) \, F(c - 1) = \theta F + (c - 1) F , \\ (c - a) \, F(a - 1) &= (1 - z) \, \theta F + (c - a - bz) \, F , \\ \tfrac{(c - a)(c - b)}{c} \, z \, F(c + 1) &= (1 - z) \, \theta F + (c - a - b) \, z F . \end{aligned} $$ {#eq:hygf-neighbors}
Gọi $u_n$ là các hệ số của $F$. Công thức thứ nhất là $a \, (a + 1)_n = (a + n) (a)_n$, và ta có cùng công thức đó cho $b$. Công thức thứ hai là $(c - 1)(c)_n = (c - 1)_n (c - 1 + n)$.

Đối với công thức thứ ba, cho $n \ge 1$ và đặt $p_n = \frac{(a)_{n-1} (b)_n}{(c)_n \, n!}$. Khi đó $u_n = (n + a - 1) p_n$ và $(n - 1 + b) u_{n-1} = n (n + c - 1) p_n$, còn hệ số của $z^n$ trong $F(a - 1)$ là $(a - 1) p_n$. Vậy hệ số của $z^n$ ở vế phải là
$$ (n + c - a) \, u_n - (n - 1 + b) \, u_{n-1} = p_n \big( (n + c - a)(n + a - 1) - n (n + c - 1) \big) = (c - a)(a - 1) \, p_n . $$
Đối với $z^0$, cả hai vế có hệ số $c - a$.

Đối với công thức thứ tư, ta dùng phép tính $n u_n - (n + 1) u_{n+1}$ trong chứng minh của @thm:hygf-gauss. Hệ số của $z^{n+1}$ ở vế phải là
$$ (n + 1) u_{n+1} - n u_n + (c - a - b) u_n = u_n \, \frac{(c - a)(c - b)}{c + n} , $$
và $\frac{c \, u_n}{c + n}$ là hệ số của $z^n$ trong $F(c + 1)$.

*Các hệ thức.* Ta lấy công thức thứ ba trừ đi $(1 - z)$ lần công thức thứ nhất, và được @eq:hygf-contiguous-a. Hiệu của công thức thứ nhất và cùng công thức đó cho $b$ là @eq:hygf-contiguous-ab. Ta lấy công thức thứ tư trừ đi $(1 - z)$ lần công thức thứ hai, rồi nhân với $c$. Đây là @eq:hygf-contiguous-c.
:::

Hệ thức @eq:hygf-contiguous-c tại $z = 1$ là bước @eq:hygf-gauss-step trong chứng minh định lý Gauss. Từ @eq:hygf-neighbors ta cũng thấy vì sao ba hàm bất kỳ có các tham số sai khác nhau những số nguyên luôn có một hệ thức tuyến tính. Mỗi hàm là một tổ hợp của $F$ và $\theta F$, và ba vectơ trong một không gian 2 chiều thì phụ thuộc tuyến tính.

::: example ex:hygf-recurrence (Các đa thức từ một hệ thức truy hồi)
Đặt $F_n = F(-n, b; c; z)$. Hệ thức @eq:hygf-contiguous-a với $a = -n$ là
$$ (c + n) \, F_{n+1} = \big( c + 2n - (n + b) z \big) \, F_n - n (1 - z) \, F_{n-1} . $$
Với $b = \frac12$, $c = 1$ và $z = \frac12$, ta bắt đầu từ $F_0 = 1$ và $F_1 = \frac34$. Hệ thức truy hồi cho $F_2 = 0.59375$ và $F_3 = 0.4921875$, và các tổng @eq:hygf-gauss cho cùng các số đó. Tại $z = 1$, số hạng cuối bằng 0, và phần còn lại là $F_{n+1} = \frac{c - b + n}{c + n} F_n$. Đây lại là tổng Vandermonde.
:::

Một hệ thức truy hồi loại này có hai nghiệm độc lập. Nếu nghiệm kia tăng nhanh hơn $F$ thì các sai số làm tròn tăng theo nghiệm đó, và ta phải dùng hệ thức truy hồi theo chiều ngược lại.

::: check chk:hygf-ode
1. Viết @eq:hygf-ode cho $K$, tức là với $a = b = \frac12$, $c = 1$. Các số mũ tại 0 nói lên điều gì?
2. So sánh các hệ số của $z^1$ trong @eq:hygf-contiguous-ab.
3. Tìm dưới dạng đóng một cơ sở của các nghiệm với $a = 1$, $b = \frac12$, $c = \frac12$ trên $0 < z < 1$.
:::
