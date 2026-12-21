---
title: Định lý luân phiên
source: content/N4-ordinary-differential-equations/07-boundary-value/02-bvp-alternative.md
source_hash: "0846fd7a"
translator: agent
reviewed_by: ""
---

Mục trước đã đưa một bài toán biên tuyến tính về một hệ tuyến tính $2 \times 2$. Một hệ tuyến tính vuông có đúng một nghiệm với mỗi vế phải khi hệ thuần nhất của nó chỉ có nghiệm không. Nếu không, nó không có nghiệm với một số vế phải và có nhiều nghiệm với các vế phải còn lại. Mục này chuyển phát biểu đó sang bài toán biên.

## Định lý

Cho $L y = y'' + p y' + q y$ với $p$, $q$ liên tục trên $[a, b]$, và cho $B_1$, $B_2$ là hai dạng tuyến tính của @def:bvp-problem. Ta xét bài toán
$$ L y = g , \qquad B_1 y = \gamma_1 , \qquad B_2 y = \gamma_2 , $$ {#eq:bvp-full}
và bài toán thuần nhất $L y = 0$, $B_1 y = B_2 y = 0$.

::: theorem thm:bvp-alternative (Định lý luân phiên cho bài toán biên)
Đúng một trong hai trường hợp sau xảy ra.

1. Bài toán thuần nhất chỉ có nghiệm $y = 0$. Khi đó với mỗi $g$ liên tục và mọi số $\gamma_1$, $\gamma_2$, bài toán @eq:bvp-full có đúng một nghiệm.
2. Bài toán thuần nhất có một nghiệm $z \ne 0$. Khi đó có các dữ kiện $g$, $\gamma_1$, $\gamma_2$ mà với chúng @eq:bvp-full không có nghiệm, và khi @eq:bvp-full có một nghiệm $y$, nó có vô số nghiệm: $y + c z$ với mỗi số $c$.
:::

::: proof
Cho $y_1$, $y_2$ là các nghiệm của $L y = 0$ với $y_1(a) = 1$, $y_1'(a) = 0$ và $y_2(a) = 0$, $y_2'(a) = 1$, và cho $y_p$ là nghiệm của $L y = g$ với $y_p(a) = y_p'(a) = 0$. Chúng tồn tại trên toàn bộ $[a, b]$ theo @thm:lvar-global, và mọi nghiệm của $L y = g$ có dạng $y = y_p + c_1 y_1 + c_2 y_2$ với đúng một cặp $(c_1, c_2)$, cụ thể là $c_1 = y(a)$ và $c_2 = y'(a)$. Các dạng $B_j$ là tuyến tính, nên $y$ là nghiệm của @eq:bvp-full khi và chỉ khi
$$ M \begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = \begin{pmatrix} \gamma_1 - B_1 y_p \\ \gamma_2 - B_2 y_p \end{pmatrix} , \qquad M = \begin{pmatrix} B_1 y_1 & B_1 y_2 \\ B_2 y_1 & B_2 y_2 \end{pmatrix} . $$ {#eq:bvp-matrix}
Với $g = 0$ ta có $y_p = 0$, nên các nghiệm của bài toán thuần nhất là các hàm $c_1 y_1 + c_2 y_2$ với $M c = 0$, và ánh xạ $c \mapsto c_1 y_1 + c_2 y_2$ là đơn ánh.

Nếu bài toán thuần nhất chỉ có nghiệm không, thì $M c = 0$ chỉ khi $c = 0$, nên $\det M \ne 0$, và @eq:bvp-matrix có đúng một nghiệm $c$ với mỗi vế phải. Đây là trường hợp thứ nhất.

Nếu bài toán thuần nhất có một nghiệm $z \ne 0$, thì $\det M = 0$, và ảnh của $M$ là một không gian con của $\mathbb{R}^2$ có số chiều không quá $1$. Lấy $g = 0$ và một vectơ $(\gamma_1, \gamma_2)$ nằm ngoài ảnh này. Khi đó $y_p = 0$, và @eq:bvp-matrix không có nghiệm. Nếu $y$ là nghiệm của @eq:bvp-full, thì $L(y + c z) = g$ và $B_j(y + c z) = B_j y = \gamma_j$ với mỗi $c$, và các hàm này khác nhau với các $c$ khác nhau. Hai trường hợp loại trừ nhau, vì trong trường hợp thứ nhất nghiệm của bài toán thuần nhất là duy nhất.
:::

::: lean thm:bvp-alternative
:::

Hai trường hợp này là **định lý luân phiên Fredholm cho bài toán biên**. Cái tên đến từ phương trình tích phân, nơi Fredholm đã chứng minh cùng phát biểu đó cho $f - \lambda K f = g$ với một toán tử tích phân $K$, như trong N3, Chương 10. Mục tiếp theo chỉ ra rằng một bài toán biên ở trường hợp thứ nhất tương đương với một phương trình tích phân như vậy.

Định lý đưa câu hỏi về sự tồn tại về một câu hỏi về bài toán thuần nhất. Với @ex:bvp-three-cases khi $b = \pi$, bài toán thuần nhất có nghiệm $\sin t$, điều này giải thích trường hợp thứ hai và thứ ba ở đó. Số chiều của không gian các nghiệm thuần nhất phụ thuộc vào các điều kiện.

::: proposition prop:bvp-kernel-dimension (Điều kiện tách cho một hạt nhân có số chiều không quá một)
Nếu các điều kiện là tách, các nghiệm của bài toán thuần nhất tạo thành một không gian vectơ có số chiều $0$ hoặc $1$.
:::

::: proof
Cho $y$ và $z$ là nghiệm của bài toán thuần nhất. Các vectơ $(y(a), y'(a))$ và $(z(a), z'(a))$ đều nằm trên đường thẳng $\alpha_0 x_0 + \alpha_1 x_1 = 0$ của $\mathbb{R}^2$, nên chúng phụ thuộc tuyến tính: có các số $c, d$, không đồng thời bằng $0$, với $c (y(a), y'(a)) + d (z(a), z'(a)) = 0$. Khi đó $c y + d z$ là nghiệm của $L w = 0$ với $w(a) = w'(a) = 0$, và theo tính duy nhất (@thm:exu-picard-lindelof), $c y + d z = 0$.
:::

Với các điều kiện không tách, không gian này có thể có số chiều $2$. Trên $[0, 2\pi]$, phương trình $y'' + y = 0$ với các điều kiện tuần hoàn $y(0) = y(2\pi)$, $y'(0) = y'(2\pi)$ có mọi nghiệm $c_1 \cos t + c_2 \sin t$ của nó là nghiệm của bài toán thuần nhất, và $M = 0$.

## Điều kiện trên dữ kiện

Trong trường hợp thứ hai, định lý nói rằng một số dữ kiện không có nghiệm, nhưng không nói đó là những dữ kiện nào. Với bài toán Dirichlet của một phương trình không có số hạng $y'$, câu trả lời là một tích phân.

::: proposition prop:bvp-solvability (Điều kiện giải được)
Cho $q$ và $g$ liên tục trên $[a, b]$, và cho $z \ne 0$ là nghiệm của $z'' + q z = 0$ với $z(a) = z(b) = 0$. Khi đó bài toán $y'' + q y = g$, $y(a) = y(b) = 0$ có nghiệm khi và chỉ khi
$$ \int_a^b g(t) \, z(t) \, dt = 0 . $$ {#eq:bvp-solvability}
:::

::: proof
Với mọi hàm $y$, $z$ thuộc lớp $C^2$, đạo hàm của $y' z - y z'$ là $y'' z - y z''$. Nếu $y$ là một nghiệm, thì
$$ \int_a^b g z \, dt = \int_a^b \big( (y'' + q y) z - y (z'' + q z) \big) \, dt = \big[ y' z - y z' \big]_a^b = 0 , $$
vì $y$ và $z$ triệt tiêu tại cả hai đầu. Điều này chứng minh điều kiện là cần.

Ngược lại, cho $y_p$ là nghiệm của $y'' + q y = g$ với $y_p(a) = y_p'(a) = 0$. Vì $z(a) = 0$ và $z \ne 0$, tính duy nhất cho $z'(a) \ne 0$ và $z'(b) \ne 0$. Cho $w$ là nghiệm của phương trình $w'' + q w = 0$ với $w(a) = 1$, $w'(a) = 0$. Định thức Wronski của nó với $z$ tại $a$ là $z(a) w'(a) - z'(a) w(a) = -z'(a) \ne 0$, nên $z$, $w$ là một hệ nghiệm cơ bản, và các nghiệm của $y'' + q y = g$ là $y_p + c z + d w$. Điều kiện $y(a) = 0$ cho $d = 0$, và khi đó $y(b) = y_p(b) + c z(b) = y_p(b)$. Vậy một nghiệm tồn tại khi và chỉ khi $y_p(b) = 0$. Phép tính ở phần đầu, áp dụng cho $y_p$, cho
$$ \int_a^b g z \, dt = \big[ y_p' z - y_p z' \big]_a^b = -y_p(b) \, z'(b) , $$
và vì $z'(b) \ne 0$, $y_p(b) = 0$ đúng khi và chỉ khi @eq:bvp-solvability đúng.
:::

::: lean prop:bvp-solvability
:::

::: example ex:bvp-alternative (Cộng hưởng trên một sợi dây)
Xét $y'' + y = g$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$. Bài toán thuần nhất có nghiệm $z = \sin t$.

Với $g = \cos t$, tích phân $\int_0^\pi \cos t \sin t \, dt$ bằng $0$, nên có nghiệm. Một nghiệm là $y = \frac{t}{2} \sin t$: các đạo hàm của nó là $y' = \frac12 \sin t + \frac{t}{2} \cos t$ và $y'' = \cos t - \frac{t}{2} \sin t$, nên $y'' + y = \cos t$, và $y$ triệt tiêu tại $0$ và $\pi$. Mọi nghiệm có dạng $\frac{t}{2} \sin t + c \sin t$.

Với $g = 1$, tích phân $\int_0^\pi \sin t \, dt = 2$ khác $0$, nên không có nghiệm. Các nghiệm của phương trình với $y(0) = 0$ là $1 - \cos t + c \sin t$, và tất cả chúng kết thúc tại $y(\pi) = 2$.
:::

@fig:bvp-alternative cho thấy hai trường hợp. Lực không đổi đẩy sợi dây về một phía tại mọi điểm, và điều kiện tại đầu mút $\pi$ không thể được thỏa. Theo ngôn ngữ của Chương 2, lực $\cos t$ có tần số riêng của sợi dây, như trong hiện tượng cộng hưởng của @prop:lsys-resonance. Nhưng trên $[0, \pi]$ nó trực giao với $\sin t$, và thừa số tăng $t$ trong $\frac{t}{2} \sin t$ không lộ ra tại hai đầu.

::: figure fig:bvp-alternative {fig=n4-bvp-alternative width=1.0}
Bài toán $y'' + y = g$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$. (a) Với $g = \cos t$ có vô số nghiệm $\frac{t}{2} \sin t + c \sin t$, được vẽ với một vài giá trị $c$. (b) Với $g = 1$, mọi nghiệm của phương trình với $y(0) = 0$ có dạng $1 - \cos t + c \sin t$, và tất cả chúng kết thúc tại $y(\pi) = 2$, nên không nghiệm nào tới được điểm rỗng $(\pi, 0)$.
:::

::: check chk:bvp-alternative
1. Với những $\omega > 0$ nào thì bài toán $y'' + \omega^2 y = g$, $y(0) = y(\pi) = 0$ rơi vào trường hợp thứ hai của @thm:bvp-alternative?
2. Phương trình $y'' + y = t$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$ có nghiệm không?
3. Tìm mọi nghiệm của bài toán thuần nhất $y'' = 0$, $y'(0) = y'(1) = 0$. Chứng minh rằng $y'' = g$ với các điều kiện này có nghiệm chỉ khi $\int_0^1 g \, dt = 0$.
:::
