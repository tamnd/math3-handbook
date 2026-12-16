---
title: Biến thiên hằng số
source: content/N4-ordinary-differential-equations/05-variable-coefficients/04-lvar-variation.md
source_hash: "7bdf8284"
translator: agent
reviewed_by: ""
---

Chương 2 đã giải $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ với một ma trận hằng bằng công thức biến thiên hằng số (@thm:lsys-variation-constants). Chứng minh ở đó dùng $e^{tA}$, nhưng chỉ qua sự kiện rằng nó là một ma trận cơ bản. Với ma trận nghiệm chính thay cho hàm mũ, cùng ý tưởng đó dùng được cho một ma trận biến thiên.

## Công thức tổng quát

::: theorem thm:lvar-variation (Biến thiên hằng số)
Cho $\Phi$ là ma trận nghiệm chính của @eq:lvar-homogeneous. Nghiệm của @eq:lvar-system với $\mathbf{x}(t_0) = \boldsymbol{\xi}$ là
$$ \mathbf{x}(t) = \Phi(t, t_0) \boldsymbol{\xi} + \int_{t_0}^t \Phi(t, s) \mathbf{b}(s) \, ds , \qquad t \in J . $$ {#eq:lvar-variation}
:::

::: proof
Cho $X$ là một ma trận cơ bản, và tìm một nghiệm dạng $\mathbf{x}(t) = X(t) \mathbf{c}(t)$ với một hàm khả vi $\mathbf{c}$. Quy tắc đạo hàm của tích cho
$$ \mathbf{x}' = X' \mathbf{c} + X \mathbf{c}' = A(t) \mathbf{x} + X(t) \mathbf{c}'(t) , $$
nên $\mathbf{x}$ là nghiệm của @eq:lvar-system đúng khi $X(t) \mathbf{c}'(t) = \mathbf{b}(t)$, tức là $\mathbf{c}' = X^{-1} \mathbf{b}$. Giá trị $\mathbf{x}(t_0) = \boldsymbol{\xi}$ nghĩa là $\mathbf{c}(t_0) = X(t_0)^{-1} \boldsymbol{\xi}$. Hàm $X^{-1}\mathbf{b}$ liên tục, vì các phần tử của $X^{-1}$ là thương của các đa thức theo các phần tử của $X$ cho $\det X \ne 0$. Vậy
$$ \mathbf{c}(t) = X(t_0)^{-1} \boldsymbol{\xi} + \int_{t_0}^t X(s)^{-1} \mathbf{b}(s) \, ds , $$
và $\mathbf{x}(t) = X(t) X(t_0)^{-1} \boldsymbol{\xi} + \int_{t_0}^t X(t) X(s)^{-1} \mathbf{b}(s) \, ds$ là một nghiệm với $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Theo @prop:lvar-principal, $X(t) X(s)^{-1} = \Phi(t, s)$, và ta được @eq:lvar-variation. Theo @thm:lvar-global, đó là nghiệm duy nhất.
:::

Công thức có hai phần. Phần thứ nhất, $\Phi(t, t_0) \boldsymbol{\xi}$, là nghiệm của hệ thuần nhất với cùng giá trị ban đầu. Phần thứ hai là nghiệm với giá trị ban đầu $\mathbf{0}$, và nó tuyến tính theo $\mathbf{b}$. Vậy các nghiệm của @eq:lvar-system là các nghiệm của hệ thuần nhất cộng với một nghiệm riêng, như với các phương trình tuyến tính thuộc mọi loại.

Tích phân có một cách đọc vật lý. Trong một khoảng thời gian ngắn $[s, s + \Delta s]$, lực cưỡng bức $\mathbf{b}$ thêm khoảng $\mathbf{b}(s) \Delta s$ vào trạng thái, như một xung. Sau đó hệ thuần nhất đưa phần thêm này thành $\Phi(t, s) \mathbf{b}(s) \Delta s$ tại thời điểm $t$. Nghiệm là tổng các đáp ứng với tất cả các xung này. @fig:lvar-variation vẽ tổng này cho $y'' + y = 1$.

::: figure fig:lvar-variation {fig=n4-lvar-variation width=0.75}
Lực cưỡng bức $g = 1$ của $y'' + y = g$ trên $[0, 3]$, được cắt thành sáu xung độ lớn $0.5$ tại các thời điểm $s = 0.25, 0.75, \dots, 2.75$. Mỗi đường cong mảnh là đáp ứng $0.5 \sin(t - s)$ với $t \ge s$, tức là $G(t, s)$ nhân với xung. Tổng của chúng (nét đứt) gần với nghiệm $1 - \cos t$ với $y(0) = y'(0) = 0$ (nét liền). Tại $t = 3$, tổng bằng $2.011$ và nghiệm bằng $1.990$.
:::

## Phương trình cấp hai

Với phương trình
$$ y'' + p(t) y' + q(t) y = g(t) $$ {#eq:lvar-second-forced}
với $p$, $q$, $g$ liên tục trên $J$, cho $y_1$, $y_2$ là một hệ nghiệm cơ bản của phương trình thuần nhất, với định thức Wronski $W = y_1 y_2' - y_1' y_2$. Ma trận cơ bản của hệ đồng hành và nghịch đảo của nó là
$$ X = \begin{bmatrix} y_1 & y_2 \\ y_1' & y_2' \end{bmatrix} , \qquad X^{-1} = \frac{1}{W} \begin{bmatrix} y_2' & -y_2 \\ -y_1' & y_1 \end{bmatrix} , $$
và với $\mathbf{b} = (0, g)$, phương trình $\mathbf{c}' = X^{-1}\mathbf{b}$ có dạng
$$ c_1' = -\frac{y_2 \, g}{W} , \qquad c_2' = \frac{y_1 \, g}{W} . $$ {#eq:lvar-c-prime}
Tọa độ thứ nhất của $\mathbf{x} = X\mathbf{c}$ là $y = c_1 y_1 + c_2 y_2$: ta thay các hằng số của nghiệm tổng quát $c_1 y_1 + c_2 y_2$ bằng các hàm, điều này giải thích tên gọi. Với $\mathbf{c}(t_0) = \mathbf{0}$, ta được nghiệm với $y(t_0) = y'(t_0) = 0$:
$$ y_p(t) = \int_{t_0}^t G(t, s) \, g(s) \, ds , \qquad G(t, s) = \frac{y_1(s) y_2(t) - y_1(t) y_2(s)}{W(s)} . $$ {#eq:lvar-green}
Với $s$ cố định, hàm $t \mapsto G(t, s)$ là nghiệm của phương trình thuần nhất, với $G(s, s) = 0$ và $\partial_t G(s, s) = 1$. Nó là đáp ứng với một xung đơn vị tại thời điểm $s$. Nó không phụ thuộc vào việc chọn $y_1$, $y_2$, vì nó là phần tử đầu tiên của $\Phi(t, s)\mathbf{e}_2$. Với $y'' + y = g$, $y_1 = \cos$, $y_2 = \sin$ và $W = 1$, nó là $G(t, s) = \sin(t - s)$, nhân của @fig:lvar-variation.

::: example ex:lvar-variation-euler (Một phương trình cưỡng bức hệ số biến thiên)
Trên $J = (0, \infty)$, xét
$$ y'' - \frac{2}{t} y' + \frac{2}{t^2} y = t . $$
Các hàm $y_1 = t$ và $y_2 = t^2$ là nghiệm của phương trình thuần nhất: với $t^2$ ta được $2 - 4 + 2 = 0$. Định thức Wronski của chúng là $t \cdot 2t - 1 \cdot t^2 = t^2$, khớp với công thức Abel, vì $\exp(-\int -2/t) = t^2$. Vậy
$$ G(t, s) = \frac{s t^2 - t s^2}{s^2} = \frac{t^2}{s} - t , $$
và nghiệm với $y(1) = y'(1) = 0$ là
$$ y(t) = \int_1^t \Big( \frac{t^2}{s} - t \Big) s \, ds = t^2 (t - 1) - \frac{t (t^2 - 1)}{2} = \frac{t^3}{2} - t^2 + \frac{t}{2} . $$
Kiểm tra: $y'' - \frac2t y' + \frac{2}{t^2} y = (3t - 2) - (3t - 4 + \frac1t) + (t - 2 + \frac1t) = t$.
:::

Với một phương trình cấp $n$, cùng phép tính đó dùng được với cột cuối của nghịch đảo của ma trận trong @eq:lvar-wronskian-scalar. Theo quy tắc Cramer, các phần tử của cột này là thương của các định thức Wronski của $n - 1$ trong số các hàm cho $W$.

::: check chk:lvar-variation
1. Dùng @eq:lvar-green để giải $y'' = g(t)$ với $y(0) = y'(0) = 0$, và so sánh với việc lấy tích phân hai lần.
2. Chứng minh rằng $G(t, s)$ trong @eq:lvar-green không thay đổi nếu thay $y_1$, $y_2$ bằng $y_1 + y_2$, $y_2$.
3. Tìm nghiệm của $y'' - y = g$ với $y(0) = y'(0) = 0$ dưới dạng một tích phân.
:::
