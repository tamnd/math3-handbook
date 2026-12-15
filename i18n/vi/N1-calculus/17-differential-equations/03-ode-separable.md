---
title: Phương trình tách biến
source: content/N1-calculus/17-differential-equations/03-ode-separable.md
source_hash: "f0c0dd3e"
translator: agent
reviewed_by: ""
---

Một phương trình $y' = g(x)\,h(y)$, trong đó vế phải là một hàm của $x$ nhân với một hàm của $y$, là một **phương trình tách biến**. Các ví dụ là $y' = ky$, $y' = xy$ và $y' = y^2$. Ý tưởng của phương pháp là chia cho $h(y)$ rồi lấy tích phân hai vế. Giả sử $h(y_0) \ne 0$. Cho $H$ là một nguyên hàm của $1/h$ gần $y_0$ và $G$ là một nguyên hàm của $g$. Với một nghiệm $y$, quy tắc dây chuyền cho
$$ \frac{d}{dx} H\big(y(x)\big) = \frac{y'(x)}{h(y(x))} = g(x) , $$
nên $H(y(x)) = G(x) + C$. Nếu ta giải được phương trình này theo $y(x)$, ta có nghiệm.

::: proposition prop:ode-separable (Phương pháp tách biến)
Cho $g$ liên tục trên một khoảng mở $I$ và $h$ liên tục trên một khoảng mở $J$. Cho $x_0 \in I$ và $y_0 \in J$ với $h(y_0) \ne 0$, và cho $J_0 \subseteq J$ là một khoảng mở quanh $y_0$ trên đó $h$ không có không điểm. Đặt
$$ G(x) = \int_{x_0}^x g(t)\,dt, \qquad H(y) = \int_{y_0}^y \frac{dt}{h(t)} \quad (y \in J_0) . $$
Một hàm $y$ trên một khoảng $I_0 \subseteq I$ chứa $x_0$, với giá trị trong $J_0$, là nghiệm của $y' = g(x)h(y)$, $y(x_0) = y_0$, khi và chỉ khi $H(y(x)) = G(x)$ với mọi $x \in I_0$. Có một nghiệm như vậy trên một khoảng mở quanh $x_0$, và trên mỗi khoảng nó là duy nhất.
:::

::: proof
Hàm $1/h$ liên tục và không có không điểm trên $J_0$, nên theo định lý giá trị trung gian (@thm:intermediate-value) nó có một dấu cố định ở đó. Theo @thm:ftc-first, $H' = 1/h$, nên $H$ đơn điệu ngặt trên $J_0$, và $H(J_0)$ là một khoảng mở chứa $H(y_0) = 0$.

Nếu $y$ là một nghiệm thì $(H \circ y)' = y'/h(y) = g = G'$ theo quy tắc dây chuyền. Hai hàm $H \circ y$ và $G$ có cùng đạo hàm và cùng giá trị 0 tại $x_0$, nên chúng trùng nhau trên $I_0$ theo @prop:zero-derivative-constant. Ngược lại, cho $H(y(x)) = G(x)$ trên $I_0$. Khi đó $y = H^{-1} \circ G$. Theo @thm:inverse-derivative hàm ngược $H^{-1}$ khả vi với đạo hàm $1/H'(H^{-1}(s)) = h(H^{-1}(s))$, nên $y' = h(y)\, g$ theo quy tắc dây chuyền, và $y(x_0) = H^{-1}(0) = y_0$.

Hàm $G$ liên tục với $G(x_0) = 0$, và $H(J_0)$ là một khoảng mở quanh 0. Vậy $G(x) \in H(J_0)$ với mọi $x$ trong một khoảng mở quanh $x_0$, và ở đó $y = H^{-1} \circ G$ là một nghiệm. Trên mỗi khoảng $I_0$ nghiệm phải là $H^{-1} \circ G$, vì $H$ là đơn ánh.
:::

::: lean prop:ode-separable
:::

::: example ex:ode-separable-blowup (Phương trình y' = y^2)
Giải $y' = y^2$, $y(0) = 1$. Với $g = 1$ và $h(y) = y^2$, ta được $\int_1^y dt/t^2 = 1 - 1/y$ và $G(x) = x$. Vậy $1 - 1/y = x$, và
$$ y(x) = \frac{1}{1 - x} \qquad (x < 1) . $$
Nghiệm tồn tại trên $(-\infty, 1)$ và dần tới $\infty$ khi $x \to 1$. Với $y(0) = y_0 > 0$ cũng các bước đó cho $y = y_0/(1 - y_0 x)$, kết thúc tại $x = 1/y_0$: giá trị ban đầu càng lớn thì nghiệm kết thúc càng sớm.
:::

::: pitfall pit:ode-lost-solutions (Chia cho không làm mất nghiệm)
Phương pháp chia cho $h(y)$. Nếu $h(c) = 0$ thì hàm hằng $y = c$ là một nghiệm, và công thức của phương pháp không chứa nó. Với $y' = y^2$ nghiệm $y = 0$ bị mất, vì không có giá trị nào của $C$ trong $y = 1/(C - x)$ cho ra nó. Với $y' = 3y^{2/3}$ sự mất mát còn tệ hơn. Phương pháp cho $y = (x - c)^3$, và nghiệm không có thể được nối với các đường cong này, sao cho bài toán với $y(0) = 0$ có vô số nghiệm (@sec:ode-picard).
:::

## Phương trình logistic

Một quần thể không thể tăng như $e^{rt}$ mãi mãi: thức ăn sẽ cạn. Năm 1838 Verhulst đề xuất một tốc độ tăng trưởng giảm dần khi quần thể $y$ tiến gần tới một giới hạn $K$, sức chứa của môi trường. Điều này cho **phương trình logistic**
$$ y' = r y \left( 1 - \frac{y}{K} \right), \qquad r, K > 0 . $$ {#eq:ode-logistic}
Với $y$ nhỏ, thừa số trong ngoặc gần 1, và $y$ tăng như $e^{rt}$. Gần $K$ thừa số này gần 0, và sự tăng trưởng dừng lại. Các hàm hằng $y = 0$ và $y = K$ là nghiệm.

Cho $0 < y_0 < K$. Tách biến, và dùng phân thức đơn giản $\dfrac{K}{y(K - y)} = \dfrac1y + \dfrac{1}{K - y}$:
$$ \int \frac{K\,dy}{y(K - y)} = \ln \frac{y}{K - y} = rt + C . $$
Tại $t = 0$ điều này cho $C = \ln(y_0/(K - y_0))$. Ta giải theo $y$ và được
$$ y(t) = \frac{K}{1 + \left( \dfrac{K}{y_0} - 1 \right) e^{-rt}} . $$ {#eq:ode-logistic-solution}
Kiểm tra trực tiếp cho thấy @eq:ode-logistic-solution là nghiệm của bài toán với mọi $y_0 > 0$, kể cả $y_0 > K$, và với mọi $t \ge 0$. Với $y_0 < K$ nghiệm tăng tới $K$. Theo @eq:ode-logistic tốc độ $y'$ lớn nhất khi $y = K/2$, nên đường cong dốc nhất khi nó cắt $K/2$, tại $t^* = \ln(K/y_0 - 1)/r$. Với $y_0 > K$ nghiệm giảm về $K$. @fig:ode-logistic cho thấy năm nghiệm.

::: figure fig:ode-logistic {fig=n1-logistic width=0.8}
Các nghiệm của phương trình logistic $y' = y(1 - y)$ với $r = K = 1$, cho $y_0 = 0.02, 0.1, 0.5, 1.5, 2$. Các đường nét đứt là $y = K = 1$ và $y = K/2$. Mỗi nghiệm nằm dưới $K$ có hình chữ S. Nó dốc nhất tại chỗ nó cắt $K/2$, tại $t^* = \ln(1/y_0 - 1)$, chẳng hạn $t^* = 3.89$ với $y_0 = 0.02$.
:::

Với $r = K = 1$ và $y_0 = 0.1$, @eq:ode-logistic-solution cho $y(4) = 1/(1 + 9e^{-4}) = 0.858486$. @sec:ode-euler tính cùng giá trị này bằng phương pháp Euler.

::: check chk:ode-separable
1. Giải $y' = e^{-y}$, $y(0) = 0$. Nghiệm tồn tại trên khoảng nào?
2. Giải $y' = x/y$, $y(0) = 1$.
3. Một quần thể logistic có $r = 0.5$ mỗi năm, $K = 100$ và $y_0 = 10$. Khi nào nó đạt tới 50?
:::
