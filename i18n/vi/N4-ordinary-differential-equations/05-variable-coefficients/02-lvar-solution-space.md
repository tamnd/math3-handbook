---
title: Không gian nghiệm
source: content/N4-ordinary-differential-equations/05-variable-coefficients/02-lvar-solution-space.md
source_hash: "6bd0bb76"
translator: agent
reviewed_by: ""
---

Với một ma trận hằng, Chương 2 đã thấy rằng các nghiệm của $\mathbf{x}' = A\mathbf{x}$ là các hàm $e^{tA}\mathbf{c}$ và tạo thành một không gian có số chiều $n$ (@cor:lsys-solution-space). Chứng minh đó dùng hàm mũ. Với một ma trận biến thiên, cùng kết luận đó suy ra từ sự tồn tại và duy nhất, không cần hàm mũ.

## Số chiều

Cho $S$ là tập mọi nghiệm của @eq:lvar-homogeneous trên $J$. Nếu $\mathbf{x}$ và $\mathbf{y}$ thuộc $S$ và $c$ là một số thì $(\mathbf{x} + c\mathbf{y})' = A(\mathbf{x} + c\mathbf{y})$, nên $S$ là một không gian con của không gian vectơ mọi hàm $J \to \mathbb{R}^n$.

::: theorem thm:lvar-dimension (Các nghiệm tạo thành một không gian có số chiều n)
Với mỗi $t_0 \in J$, ánh xạ $E_{t_0} \colon S \to \mathbb{R}^n$, $\mathbf{x} \mapsto \mathbf{x}(t_0)$, là một đẳng cấu tuyến tính. Nói riêng, $\dim S = n$.
:::

::: proof
Ánh xạ $E_{t_0}$ tuyến tính, vì giá trị của một tổng tại $t_0$ là tổng các giá trị. Theo @thm:lvar-global, với mỗi $\boldsymbol{\xi} \in \mathbb{R}^n$ có một nghiệm trên $J$ với $\mathbf{x}(t_0) = \boldsymbol{\xi}$, nên $E_{t_0}$ là toàn ánh. Nếu $E_{t_0}\mathbf{x} = \mathbf{0}$ thì $\mathbf{x}$ và hàm không là hai nghiệm có cùng giá trị tại $t_0$, và tính duy nhất trong @thm:lvar-global cho $\mathbf{x} = \mathbf{0}$. Vậy $E_{t_0}$ là đơn ánh.
:::

Một đẳng cấu biến các vectơ độc lập thành các vectơ độc lập và ngược lại. Vậy với các nghiệm $\mathbf{x}_1, \dots, \mathbf{x}_n$, các điều sau là tương đương: chúng độc lập tuyến tính như các hàm trên $J$; các giá trị của chúng tại một điểm $t_0$ độc lập; các giá trị của chúng tại mọi điểm của $J$ độc lập. Với các hàm không phải là nghiệm của cùng một hệ, điều này sai. Các hàm $(1, t)$ và $(t, t^2)$ độc lập như các hàm, nhưng tại mỗi $t$, giá trị thứ hai bằng $t$ nhân với giá trị thứ nhất.

Điều tương tự đúng với một phương trình cấp $n$. Ánh xạ $y \mapsto (y, y', \dots, y^{(n-1)})$ là một đẳng cấu tuyến tính từ các nghiệm của @eq:lvar-order-n với $g = 0$ lên các nghiệm của hệ đồng hành. Vậy các nghiệm của một phương trình tuyến tính thuần nhất cấp $n$ trên $J$ tạo thành một không gian có số chiều $n$, như với hệ số hằng trong @thm:lsys-order-n-basis.

## Ma trận cơ bản

Một cơ sở của $S$ là cách đúng để viết ra mọi nghiệm cùng một lúc.

::: definition def:lvar-fundamental-matrix (Hệ nghiệm cơ bản và ma trận cơ bản)
Một cơ sở $\mathbf{x}_1, \dots, \mathbf{x}_n$ của không gian $S$ các nghiệm của @eq:lvar-homogeneous là một **hệ nghiệm cơ bản**. Hàm ma trận $X(t)$ với các cột $\mathbf{x}_1(t), \dots, \mathbf{x}_n(t)$ là một **ma trận cơ bản**. Với $s \in J$, ma trận cơ bản với $X(s) = I$ là **ma trận nghiệm chính** $\Phi(t, s)$.
:::

::: lean def:lvar-fundamental-matrix
:::

Một hàm ma trận $X$ là nghiệm của phương trình ma trận $X' = A(t) X$ đúng khi mỗi cột của nó là nghiệm của @eq:lvar-homogeneous. Theo @thm:lvar-dimension, một nghiệm $X$ của phương trình ma trận là một ma trận cơ bản đúng khi $X(t_0)$ khả nghịch tại một $t_0$, và khi đó $X(t)$ khả nghịch với mọi $t \in J$. Cột thứ $k$ của $\Phi(t, s)$ là nghiệm có giá trị $\mathbf{e}_k$ tại $t = s$, nên $\Phi(t, s)$ tồn tại theo @thm:lvar-global, và nghiệm với $\mathbf{x}(s) = \boldsymbol{\xi}$ là
$$ \mathbf{x}(t) = \Phi(t, s) \boldsymbol{\xi} . $$ {#eq:lvar-principal-solution}
Vậy $\Phi(t, s)$ là ánh xạ tuyến tính đưa trạng thái tại thời điểm $s$ tới trạng thái tại thời điểm $t$. Với một ma trận hằng, $\Phi(t, s) = e^{(t - s)A}$.

::: proposition prop:lvar-principal (Các quy tắc cho ma trận nghiệm chính)
Cho $X$ là một ma trận cơ bản của @eq:lvar-homogeneous, và cho $r, s, t \in J$. Khi đó:

1. $\Phi(t, s) = X(t) X(s)^{-1}$.
2. $\Phi(t, t) = I$, $\Phi(t, s) \Phi(s, r) = \Phi(t, r)$ và $\Phi(s, t) = \Phi(t, s)^{-1}$.
3. Các ma trận cơ bản là các hàm $X(t) = \Phi(t, s) C$ với một ma trận hằng khả nghịch $C$.
:::

::: proof
Với phần 1, $Y(t) = X(t) X(s)^{-1}$ thỏa $Y' = X' X(s)^{-1} = A(t) Y$ và $Y(s) = I$. Mỗi cột của $Y$ và của $\Phi(\cdot, s)$ là một nghiệm, với cùng giá trị tại $s$, nên $Y = \Phi(\cdot, s)$ theo tính duy nhất. Phần 2 suy ra từ phần 1: $X(t) X(s)^{-1} X(s) X(r)^{-1} = X(t) X(r)^{-1}$, và nghịch đảo của $X(t) X(s)^{-1}$ là $X(s) X(t)^{-1}$. Với phần 3, phần 1 cho $X(t) = \Phi(t, s) X(s)$, với $C = X(s)$ khả nghịch. Ngược lại, $\Phi(t, s) C$ là nghiệm của phương trình ma trận và khả nghịch tại $t = s$.
:::

Quy tắc $\Phi(t, s)\Phi(s, r) = \Phi(t, r)$ nói rằng đi từ $r$ tới $s$ rồi từ $s$ tới $t$ cũng như đi từ $r$ tới $t$. Với một hệ ôtônôm, đây là luật nhóm của dòng, $\varphi_t \circ \varphi_s = \varphi_{t + s}$ (@def:exu-flow). Với một hệ phụ thuộc thời gian, ánh xạ phụ thuộc vào thời điểm bắt đầu và thời điểm kết thúc, chứ không chỉ vào hiệu của chúng.

## Phương trình Airy

Với phương trình Airy $y'' = ty$, hai hàm Airy $\mathrm{Ai}$ và $\mathrm{Bi}$ là các nghiệm với
$$ \mathrm{Ai}(0) = 0.35503, \quad \mathrm{Ai}'(0) = -0.25882, \quad \mathrm{Bi}(0) = 0.61493, \quad \mathrm{Bi}'(0) = 0.44829 , $$
chính xác tới năm chữ số. Chương 6 cho các giá trị chính xác và chuỗi của chúng. Các vectơ $(\mathrm{Ai}(0), \mathrm{Ai}'(0))$ và $(\mathrm{Bi}(0), \mathrm{Bi}'(0))$ độc lập, nên $\mathrm{Ai}, \mathrm{Bi}$ là một hệ nghiệm cơ bản, và mỗi nghiệm có dạng $c_1 \mathrm{Ai} + c_2 \mathrm{Bi}$. @fig:lvar-basis vẽ chúng. Để tìm các hằng số với các giá trị ban đầu cho trước, ta giải một hệ $2 \times 2$. Với $y(0) = 1$, $y'(0) = 0$, quy tắc Cramer cho $c_1 = \pi \, \mathrm{Bi}'(0) = 1.40834$ và $c_2 = -\pi \, \mathrm{Ai}'(0) = 0.81311$. Thừa số $\pi$ đến từ định thức của hệ, mà @sec:lvar-wronskian sẽ tính.

::: figure fig:lvar-basis {fig=n4-lvar-basis width=0.8}
Các hàm Airy $\mathrm{Ai}$ (nét liền) và $\mathrm{Bi}$ (nét đứt) trên $[-8, 2]$, một hệ nghiệm cơ bản của $y'' = ty$. Với $t < 0$, phương trình là $y'' + |t| y = 0$, một lò xo cứng dần khi $t$ giảm, và cả hai hàm đều dao động với các không điểm sít lại gần nhau. Với $t > 0$, $\mathrm{Ai}$ giảm và $\mathrm{Bi}$ tăng. Đường chấm chấm là nghiệm với $y(0) = 1$ và $y'(0) = 0$, tức là $1.408 \, \mathrm{Ai} + 0.813 \, \mathrm{Bi}$.
:::

## Các ma trận biến thiên không giao hoán

Với $n = 1$, phương trình $x' = a(t) x$ có $\Phi(t, s) = \exp \int_s^t a$. Tương tự cho ma trận, $\exp \int_s^t A$, nói chung là sai.

::: example ex:lvar-noncommuting (Hàm mũ của tích phân không dùng được)
Cho $A(t) = \begin{bmatrix} 1 & t \\ 0 & 0 \end{bmatrix}$ và $s = 0$. Tọa độ thứ hai của một nghiệm là hằng, $x_2 = c_2$, và tọa độ thứ nhất là nghiệm của $x_1' = x_1 + t c_2$. Từ $\mathbf{x}(0) = \mathbf{e}_1$ ta được $x_1 = e^t$, và từ $\mathbf{x}(0) = \mathbf{e}_2$ ta được $x_1 = e^t - t - 1$. Vậy
$$ \Phi(t, 0) = \begin{bmatrix} e^t & e^t - t - 1 \\ 0 & 1 \end{bmatrix} . $$
Tích phân $B = \int_0^t A = \begin{bmatrix} t & t^2/2 \\ 0 & 0 \end{bmatrix}$ thỏa $B^2 = tB$, nên $e^B = I + \frac{e^t - 1}{t} B$, và phần tử ở góc trên bên phải của nó là $\frac{t}{2}(e^t - 1)$. Tại $t = 1$, hai phần tử này là $e - 2 = 0.718$ và $\frac12(e - 1) = 0.859$. Công thức sai vì $A(t)A(s) \ne A(s)A(t)$ với $t \ne s$. Nếu mọi giá trị $A(t)$ giao hoán với nhau thì $\Phi(t, s) = \exp \int_s^t A$ (@exr:lvar-scalar-multiple).
:::

::: check chk:lvar-solution-space
1. Chứng minh rằng $\mathbf{x}_1 = (e^t, 0)$ và $\mathbf{x}_2 = (t e^t, e^t)$ tạo thành một hệ nghiệm cơ bản của $\mathbf{x}' = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} \mathbf{x}$, và tìm $\Phi(t, 0)$.
2. Các hàm $(\cos t, \sin t)$ và $(-\sin t, \cos t)$ có thể là nghiệm của cùng một hệ $\mathbf{x}' = A(t)\mathbf{x}$ không? Còn $(1, t)$ và $(t, t^2)$ thì sao?
3. Biểu diễn $\Phi(t, s)$ qua $\Phi(\cdot, 0)$.
:::
