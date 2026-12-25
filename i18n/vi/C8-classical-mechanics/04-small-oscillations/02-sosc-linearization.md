---
title: "Tuyến tính hóa"
source: content/C8-classical-mechanics/04-small-oscillations/02-sosc-linearization.md
source_hash: "ce2c55a4"
translator: agent
reviewed_by: ""
---

Gần một cực tiểu, một thế năng trông giống một parabol. Nếu ta chỉ giữ parabol này, các phương trình trở thành tuyến tính. Mục này làm cho bước đó chính xác, và nói điều gì bị mất đi.

## Các phần bậc hai

Cho $p$ là một vị trí cân bằng của hệ tự nhiên $L = T - U$. Lấy một bản đồ với $q(p) = 0$. Các đạo hàm bậc nhất của $U$ bằng không tại $0$, nên đa thức Taylor của nó bắt đầu bằng một hằng số và một dạng toàn phương.

::: definition def:sosc-quadratic-parts (Các phần bậc hai)
Cho $T_0$ và $U_0$ là các ma trận đối xứng với các phần tử
$$ (T_0)_{ij} = g_{ij}(0) , \qquad (U_0)_{ij} = \frac{\partial^2 U}{\partial q^i\partial q^j}(0) . $$
Các phần bậc hai của động năng và của thế năng tại $p$ là
$$ T_2(v) = \tfrac12\, v \cdot T_0v , \qquad U_2(q) = \tfrac12\, q \cdot U_0q . $$ {#eq:sosc-quadratic}
Hàm $L_2(q, v) = T_2(v) - U_2(q)$ là Lagrangian tuyến tính hóa tại $p$.
:::

::: lean def:sosc-quadratic-parts
:::

Ở đây $q$ và $v$ là các cột gồm $n$ số. Ma trận $T_0$ luôn xác định dương. Ma trận $U_0$ chỉ đối xứng.

Cho $\tilde{q} = \chi(q)$ là một bản đồ khác với $\chi(0) = 0$, và cho $J = D\chi(0)$. Khi đó
$$ T_0 = J^{\mathsf T}\tilde{T}_0J , \qquad U_0 = J^{\mathsf T}\tilde{U}_0J . $$ {#eq:sosc-congruence}
Quy tắc thứ nhất đúng vì $\tilde{v} = Jv$ tại $p$. Với quy tắc thứ hai, lấy đạo hàm $U(q) = \tilde{U}(\chi(q))$ hai lần. Các số hạng có đạo hàm bậc hai của $\chi$ mang một thừa số $\partial\tilde{U}/\partial\tilde{q}^i$, bằng $0$ tại $p$.

## Các phương trình tuyến tính

::: proposition prop:sosc-linearized (Hệ tuyến tính hóa)
Tuyến tính hóa của trường $Z$ tại $(p, 0)$ là hệ tuyến tính
$$ q' = v , \qquad T_0v' = -U_0q . $$ {#eq:sosc-first-order}
Các nghiệm của nó là các chuyển động của Lagrangian $L_2$, tức là các nghiệm của
$$ T_0q'' + U_0q = 0 . $$ {#eq:sosc-linear}
:::

::: proof
Theo @eq:lagm-natural-equations trường là $Z(q, v) = (v, a(q, v))$ với $G(q)a = -\nabla U(q) - b(q, v)$. Ở đây $G = (g_{ij})$, $\nabla U$ là cột các đạo hàm riêng, và mỗi phần tử của $b$ là một tổng các số hạng $b_{jk}(q)v^jv^k$. Đạo hàm của $b$ tại $(0, 0)$ bằng $0$, vì $b$ là bậc hai theo $v$. Lấy đạo hàm $G(q)a = -\nabla U(q) - b$ tại $(0, 0)$, nơi $a = 0$. Khi đó đạo hàm của $a$ theo hướng $(\delta q, \delta v)$ là nghiệm $\delta a$ của $G(0)\,\delta a = -U_0\,\delta q$. Vì $G(0) = T_0$, đây là @eq:sosc-first-order. Các phương trình Lagrange của $L_2$ là $\frac{d}{dt}(T_0q') = -U_0q$, tức là @eq:sosc-linear.
:::

::: lean prop:sosc-linearized
:::

Vậy ta có thể tuyến tính hóa các phương trình chuyển động, hoặc giữ phần bậc hai của $L$. Cách thứ hai ngắn hơn, vì nó không cần các phương trình chuyển động.

::: example ex:sosc-hoop-frequency (Hạt cườm trên vòng quay)
Theo @prop:lagm-hoop hạt cườm trên một vòng có bán kính $R$ có vị trí cân bằng $q_*$ với $\cos q_* = g/(R\Omega^2)$ khi $\Omega^2 > g/R$. Phương trình của nó là phương trình của $L = \frac12mR^2v^2 - V(q)$ với $V(q) = -mgR\cos q - \frac12mR^2\Omega^2\sin^2 q$. Vậy $T_0 = mR^2$, và $U_0 = V''(q_*) = mgR\cos q_* - mR^2\Omega^2\cos 2q_*$. Đặt $g/R = \Omega^2\cos q_*$ và $\cos 2q_* = 2\cos^2 q_* - 1$ vào đây. Kết quả là $U_0 = mR^2\Omega^2\sin^2 q_*$. Phương trình tuyến tính là $x'' = -\Omega^2\sin^2 q_*\,x$ với $x = q - q_*$, có tần số $\Omega\sin q_*$ của @prop:lagm-hoop.
:::

## Các phương trình tuyến tính quyết định điều gì

Cho $U_0$ xác định dương. Ta sẽ thấy trong Mục 4.3 rằng khi đó mọi nghiệm của @eq:sosc-linear là tổng các dao động. Với $n = 1$ hệ tuyến tính hóa là một [[center-equilibrium|tâm]], và với $n$ lớn hơn mọi trị riêng của @eq:sosc-first-order có dạng $\pm i\nu$ với $\nu > 0$. Các số hạng phi tuyến nhỏ vẫn có thể đẩy chuyển động ra xa sau một thời gian dài.

Với các hệ tổng quát điều này xảy ra. @prop:lzn-center-fails cho các hệ có cùng một tâm làm tuyến tính hóa và có các nghiệm xoắn ốc ra xa. Vậy tuyến tính hóa không chứng minh tính ổn định. Trong cơ học, chứng minh đến từ năng lượng: nếu $U_0$ xác định dương, thì $U$ có một cực tiểu ngặt, và @thm:sosc-lagrange-dirichlet áp dụng cho chính hệ phi tuyến.

Xấp xỉ này tốt đến đâu? Đặt $q = \varepsilon x$. Các phương trình cho $(x, x')$ trơn theo $x$, $x'$ và $\varepsilon$, và tại $\varepsilon = 0$ chúng là các phương trình tuyến tính. Vậy trên một khoảng thời gian bị chặn cố định, $x$ gần với nghiệm của @eq:sosc-linear có cùng điểm xuất phát khi $\varepsilon$ nhỏ (@thm:dep-continuous). Trên các khoảng dài điều này có thể sai: chu kỳ của con lắc tăng theo biên độ, nên sau nhiều lần dao động hai chuyển động lệch nhịp nhau.

::: pitfall pit:sosc-flat (Một ma trận $U_0$ suy biến)
Nếu $U_0$ không xác định dương, thì nói chung phần bậc hai không quyết định tính ổn định. Trên $\mathbb{R}$ với $T = \frac12v^2$, các thế năng $q^4$ và $-q^4$ đều có $U_0 = 0$ tại $0$, và cùng một phương trình tuyến tính $q'' = 0$. Thế năng thứ nhất có một cực tiểu ngặt, nên $0$ ổn định. Với thế năng thứ hai, $q'' = 4q^3$, và một điểm xuất phát từ trạng thái nghỉ tại $q > 0$ bất kỳ sẽ đi ra xa.
:::

::: check chk:sosc-linearization
1. Tìm $T_0$ và $U_0$ cho một chất điểm có khối lượng $m$ trên sợi dây $y = kx^2$ của @exr:lagm-parabola, tại $x = 0$, với tọa độ $x$. Rồi tìm tần số.
2. Dùng độ dài cung của cùng sợi dây đó làm tọa độ. Vì sao bạn nhận được cùng tần số mà không cần tính toán?
3. Lagrangian tuyến tính hóa của một hệ là $L_2 = \frac12v^2$. Bạn biết gì về tính ổn định của vị trí cân bằng?
:::
