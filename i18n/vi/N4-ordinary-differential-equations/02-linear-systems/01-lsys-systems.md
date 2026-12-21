---
title: Hệ phương trình và phương trình cấp cao
source: content/N4-ordinary-differential-equations/02-linear-systems/01-lsys-systems.md
source_hash: "01fa88ff"
translator: agent
reviewed_by: ""
---

Một hệ phương trình vi phân cấp một có nhiều hàm ẩn $x_1, \dots, x_n$ của một biến $t$, và cho đạo hàm của mỗi hàm như một hàm của $t$ và mọi hàm ẩn. Ta gom các hàm ẩn thành một vectơ $\mathbf{x}(t) \in \mathbb{R}^n$ và viết hệ thành $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$. Đạo hàm của một hàm vectơ được lấy theo từng thành phần. Chương này xét các hệ trong đó $\mathbf{f}$ là hàm affine theo $\mathbf{x}$ với một ma trận hằng.

::: definition def:lsys-linear-system (Hệ tuyến tính hệ số hằng)
Cho $A$ là một ma trận thực cỡ $n \times n$ và $\mathbf{b}$ là một hàm liên tục từ một khoảng $J$ vào $\mathbb{R}^n$. Hệ
$$ \mathbf{x}'(t) = A\mathbf{x}(t) + \mathbf{b}(t) \qquad (t \in J) $$ {#eq:lsys-system}
là một **hệ tuyến tính hệ số hằng**. Một nghiệm là một hàm khả vi $\mathbf{x} \colon J \to \mathbb{R}^n$ thỏa mãn @eq:lsys-system tại mỗi $t \in J$. Hệ là thuần nhất nếu $\mathbf{b} = \mathbf{0}$, và $\mathbf{b}$ là số hạng cưỡng bức.
:::

::: lean def:lsys-linear-system
:::

Từ tính tuyến tính suy ra hai sự kiện. Các nghiệm của hệ thuần nhất $\mathbf{x}' = A\mathbf{x}$ tạo thành một không gian vectơ, vì một tổ hợp $c\mathbf{x} + d\mathbf{y}$ của các nghiệm lại là một nghiệm. Nếu $\mathbf{x}_p$ là một nghiệm của @eq:lsys-system thì các nghiệm của @eq:lsys-system đúng là các hàm $\mathbf{x}_p + \mathbf{y}$ với $\mathbf{y}$ là một nghiệm của hệ thuần nhất: hiệu của hai nghiệm của @eq:lsys-system giải $\mathbf{y}' = A\mathbf{y}$. Vậy công việc tách thành hai phần, hệ thuần nhất và một nghiệm riêng. Đây cũng là cách tách như với một phương trình tuyến tính trong N1.

## Phương trình cấp cao

Một phương trình cấp $n$ cho đạo hàm cấp $n$ của một hàm ẩn:
$$ y^{(n)} = F(t, y, y', \dots, y^{(n-1)}) . $$ {#eq:lsys-order-n}
Nó trở thành một hệ cấp một khi ta lấy các đạo hàm của $y$ làm các hàm ẩn mới. Đặt $x_1 = y$, $x_2 = y'$, ..., $x_n = y^{(n-1)}$. Khi đó
$$ x_1' = x_2, \quad x_2' = x_3, \quad \dots, \quad x_{n-1}' = x_n, \quad x_n' = F(t, x_1, \dots, x_n) . $$ {#eq:lsys-reduction}
Nếu $y$ giải @eq:lsys-order-n thì $\mathbf{x} = (y, y', \dots, y^{(n-1)})$ giải @eq:lsys-reduction. Nếu $\mathbf{x}$ giải @eq:lsys-reduction thì $n - 1$ phương trình đầu nói rằng $x_k = x_1^{(k-1)}$, và phương trình cuối nói rằng $y = x_1$ giải @eq:lsys-order-n. Vậy hai bài toán có cùng các nghiệm. Các giá trị ban đầu $y(t_0), y'(t_0), \dots, y^{(n-1)}(t_0)$ của phương trình là vectơ ban đầu $\mathbf{x}(t_0)$ của hệ.

Với một phương trình tuyến tính hệ số hằng,
$$ y^{(n)} + a_{n-1} y^{(n-1)} + \dots + a_1 y' + a_0 y = g(t) , $$ {#eq:lsys-linear-order-n}
hệ là tuyến tính, $\mathbf{x}' = C\mathbf{x} + g(t)\mathbf{e}_n$, với [ma trận đồng hành]{.idx}
$$ C = \begin{bmatrix} 0 & 1 & 0 & \cdots & 0 \\ 0 & 0 & 1 & \cdots & 0 \\ \vdots & & & \ddots & \vdots \\ 0 & 0 & 0 & \cdots & 1 \\ -a_0 & -a_1 & -a_2 & \cdots & -a_{n-1} \end{bmatrix} . $$ {#eq:lsys-companion}
Vậy mỗi kết quả về hệ tuyến tính cho một kết quả về phương trình tuyến tính cấp $n$. @sec:lsys-order-n dùng điều này một cách chi tiết.

## Lò xo, mạch điện và các vật nặng ghép nối

::: example ex:lsys-spring (Vật nặng gắn trên lò xo)
Một vật khối lượng $m$ treo trên một lò xo có hằng số $k > 0$. Lực ma sát bằng $c \ge 0$ nhân với vận tốc, và một ngoại lực $f(t)$ tác dụng lên vật. Gọi $y$ là khoảng cách từ vị trí nghỉ. Định luật Newton cho
$$ m y'' + c y' + k y = f(t) . $$ {#eq:lsys-spring}
Với $\mathbf{x} = (y, y')$, đây là hệ
$$ \mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -k/m & -c/m \end{bmatrix} \mathbf{x} + \begin{bmatrix} 0 \\ f(t)/m \end{bmatrix} . $$
Ma trận có vết $-c/m$ và định thức $k/m$. A1 đã dùng hệ này trong @ex:dyn-spring để chỉ ra rằng chỉ cần có ma sát là lò xo tự do sẽ dừng lại.
:::

::: example ex:lsys-rlc (Mạch RLC)
Một điện trở $R$, một cuộn cảm $L$ và một tụ điện $C$ nằm trong một mạch kín với một nguồn có hiệu điện thế $E(t)$. Gọi $q$ là điện tích trên tụ, nên $i = q'$ là cường độ dòng điện. Hiệu điện thế trên ba phần tử là $Ri$, $Li'$ và $q/C$, và theo định luật Kirchhoff, tổng của chúng bằng $E(t)$:
$$ L q'' + R q' + \frac{1}{C} q = E(t) . $$ {#eq:lsys-rlc}
Đây là @eq:lsys-spring với các tên gọi khác. Cuộn cảm đóng vai khối lượng, điện trở đóng vai ma sát, $1/C$ đóng vai hằng số lò xo và hiệu điện thế đóng vai lực. Mỗi khẳng định về lò xo trong chương này cũng là một khẳng định về mạch điện.
:::

::: example ex:lsys-coupled (Hai vật nặng ghép nối)
Hai vật khối lượng $m$ treo trên các lò xo có hằng số $k$, và một lò xo thứ ba có hằng số $\kappa$ nối chúng với nhau. Gọi $x_1$ và $x_2$ là khoảng cách của chúng từ vị trí nghỉ. Lò xo nối bị giãn một đoạn $x_2 - x_1$, và nó kéo vật thứ nhất bằng lực $\kappa(x_2 - x_1)$ và vật thứ hai bằng lực ngược lại. Vậy
$$ m x_1'' = -k x_1 + \kappa (x_2 - x_1), \qquad m x_2'' = -k x_2 - \kappa (x_2 - x_1) . $$ {#eq:lsys-coupled}
Viết thành một hệ cấp một, nó có bốn hàm ẩn $(x_1, x_2, x_1', x_2')$. Tổng $u = x_1 + x_2$ và hiệu $v = x_1 - x_2$ tách rời hệ:
$$ m u'' = -k u, \qquad m v'' = -(k + 2\kappa) v . $$
Đây là hai lò xo không ghép nối, với các tần số góc $\omega_1 = \sqrt{k/m}$ và $\omega_2 = \sqrt{(k + 2\kappa)/m}$. Các nghiệm với $v = 0$, trong đó hai vật chuyển động cùng nhau, và với $u = 0$, trong đó chúng chuyển động ngược nhau, là hai [dạng dao động chuẩn]{.idx} của hệ. Mỗi nghiệm là tổng của hai dạng dao động chuẩn.
:::

Trong @fig:lsys-opening, ta có $m = k = 1$ và $\kappa = 0.1$, nên $\omega_1 = 1$ và $\omega_2 = \sqrt{1.2}$. Các giá trị ban đầu $x_1(0) = 1$, $x_2(0) = 0$ và vận tốc bằng không cho $u = \cos t$ và $v = \cos \omega_2 t$. Với $\delta = (\omega_2 - 1)/2$ và $\sigma = (\omega_2 + 1)/2$, các công thức biến tổng thành tích của côsin cho
$$ x_1 = \frac{\cos t + \cos \omega_2 t}{2} = \cos(\delta t) \cos(\sigma t), \qquad x_2 = \frac{\cos t - \cos \omega_2 t}{2} = \sin(\delta t) \sin(\sigma t) . $$
Mỗi vật dao động với tần số góc $\sigma \approx 1.05$, bên trong một đường bao chậm. Vật thứ nhất dừng lại khi $\delta t = \pi/2$, tức là tại $t \approx 33$. Lò xo nối càng yếu thì sự trao đổi càng chậm.

Việc tách bằng $u$ và $v$ là một phép đổi cơ sở làm cho ma trận của hệ trở thành ma trận chéo. Các mục sau làm điều này cho mọi ma trận, và chúng cũng xét các ma trận không chéo hóa được.

::: pitfall pit:lsys-order-n-initial
Một phương trình cấp $n$ cần $n$ giá trị ban đầu. Giá trị $y(t_0)$ không xác định một nghiệm của $y'' = -y$: cả $\cos t$ và $\cos t + \sin t$ đều bắt đầu tại $1$. Trong ngôn ngữ của hệ, giá trị ban đầu là vectơ $(y(t_0), y'(t_0))$, một điểm của mặt phẳng, không phải một số.
:::

::: check chk:lsys-systems
1. Viết $y'' + t y' - y = \sin t$ thành một hệ cấp một. Nó có tuyến tính không? Nó có hệ số hằng không?
2. Ma trận đồng hành của $y''' - 2y'' + y = 0$ là gì?
3. Trong @ex:lsys-coupled, những giá trị ban đầu nào cho một dạng dao động chuẩn thuần túy trong đó hai vật chuyển động ngược nhau?
:::
