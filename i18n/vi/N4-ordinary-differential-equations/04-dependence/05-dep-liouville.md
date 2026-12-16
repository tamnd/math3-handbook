---
title: Công thức Liouville
source: content/N4-ordinary-differential-equations/04-dependence/05-dep-liouville.md
source_hash: "e4d2e14c"
translator: agent
reviewed_by: ""
---

Đạo hàm $D\varphi_t(\boldsymbol{\xi})$ của một dòng là một ma trận, và định thức của nó cho biết ánh xạ thời gian $t$ thay đổi thể tích gần $\boldsymbol{\xi}$ như thế nào. Ta không cần cả ma trận để tìm số này. Định thức của nó thỏa một phương trình tuyến tính cấp một, và hệ số là độ phân kỳ của trường. Con lắc trong @ex:dep-variational-pendulum có $\det X(1.5) = 1$, và công thức của mục này giải thích điều đó.

## Định thức của một nghiệm của hệ tuyến tính

Ta bắt đầu với một sự kiện về hệ tuyến tính mà Chương 5 dùng lại. Cho $A(t)$ là một hàm ma trận $n \times n$ liên tục trên một khoảng $J$. Nhắc lại rằng vết $\operatorname{tr} B$ của một ma trận vuông là tổng các phần tử trên đường chéo của nó.

::: lemma lem:dep-det (Định thức của một nghiệm)
Cho $X \colon J \to \mathbb{R}^{n \times n}$ là nghiệm của $X' = A(t) X$. Khi đó
$$ \frac{d}{dt} \det X(t) = \operatorname{tr} A(t) \, \det X(t) , \qquad \text{nên} \qquad \det X(t) = \det X(t_0) \exp \int_{t_0}^t \operatorname{tr} A(s) \, ds . $$ {#eq:dep-det}
:::

::: proof
Trước hết ta chứng minh rằng $\det(I + hB) = 1 + h \operatorname{tr} B + O(h^2)$ khi $h \to 0$, với một ma trận cố định $B$. Định thức là một tổng các tích của $n$ phần tử, mỗi hàng và mỗi cột một phần tử. Tích các phần tử trên đường chéo là $\prod_i (1 + h b_{ii}) = 1 + h \sum_i b_{ii} + O(h^2)$. Mỗi tích khác chứa ít nhất hai phần tử ngoài đường chéo, và mỗi phần tử đó có thừa số $h$, nên tích đó là $O(h^2)$.

Bây giờ cố định $t$. Vì $X$ khả vi nên $X(t + h) = X(t) + hA(t)X(t) + E(h)$ với $E(h)/h \to 0$, nên $X(t + h) = \big(I + hA(t)\big) X(t) + E(h)$. Định thức là một đa thức theo các phần tử, nên nó khả vi, và
$$ \det X(t + h) = \det\big( (I + hA(t)) X(t) \big) + o(h) = \big( 1 + h \operatorname{tr} A(t) \big) \det X(t) + o(h) . $$
Trừ đi $\det X(t)$, chia cho $h$ và cho $h \to 0$. Đây là công thức thứ nhất. Công thức thứ hai là nghiệm của phương trình tuyến tính $u' = \operatorname{tr} A(t)\, u$ với $u = \det X$.
:::

Đặc biệt $\det X(t)$ hoặc không bao giờ bằng $0$ hoặc luôn bằng $0$. Một ma trận nghiệm khả nghịch tại một thời điểm thì khả nghịch tại mọi thời điểm. Với một ma trận hằng $A$ và $X(t) = e^{tA}$ bổ đề cho
$$ \det e^{tA} = e^{t \operatorname{tr} A} . $$ {#eq:dep-det-exp}
Với một ma trận đường chéo đây là quy tắc $e^{a_1 t} \cdots e^{a_n t} = e^{(a_1 + \dots + a_n)t}$. Với một ma trận tổng quát nó nói rằng tích các giá trị riêng của $e^{tA}$ là hàm mũ của $t$ nhân với tổng của chúng, điều này cũng suy ra từ dạng Jordan của Chương 2.

## Công thức cho một dòng

Với một trường $\mathbf{f} = (f_1, \dots, f_n)$ thuộc lớp $C^1$, vết của ma trận Jacobi là [[divergence|độ phân kỳ]]:
$$ \operatorname{div} \mathbf{f} = \operatorname{tr} D\mathbf{f} = \frac{\partial f_1}{\partial x_1} + \dots + \frac{\partial f_n}{\partial x_n} . $$
N2 đã định nghĩa nó trong mặt phẳng (@def:divergence-plane), và công thức là như nhau trong $\mathbb{R}^n$.

::: theorem thm:dep-liouville (Công thức Liouville)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên tập mở $W \subseteq \mathbb{R}^n$, với dòng $\varphi$ trên $\Omega$. Khi đó với $(t, \boldsymbol{\xi}) \in \Omega$
$$ \det D\varphi_t(\boldsymbol{\xi}) = \exp \int_0^t \operatorname{div} \mathbf{f}\big( \varphi_s(\boldsymbol{\xi}) \big) \, ds . $$ {#eq:dep-liouville}
:::

::: proof
Theo @thm:dep-differentiable, $D\varphi_t(\boldsymbol{\xi}) = X(t)$, trong đó $X$ là nghiệm của phương trình biến phân với $A(s) = D\mathbf{f}(\varphi_s(\boldsymbol{\xi}))$ và $X(0) = I$. Ở đây $\operatorname{tr} A(s) = \operatorname{div} \mathbf{f}(\varphi_s(\boldsymbol{\xi}))$ và $\det X(0) = 1$. Áp dụng @lem:dep-det.
:::

Ta gọi @eq:dep-liouville và @eq:dep-det là **công thức Liouville**. Với một hệ $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ phụ thuộc vào thời gian, cùng một chứng minh cho $\det D_{\boldsymbol{\xi}} \mathbf{x}(t; \boldsymbol{\xi}) = \exp \int_{t_0}^t \operatorname{div}_{\mathbf{x}} \mathbf{f}(s, \mathbf{x}(s; \boldsymbol{\xi})) \, ds$, với độ phân kỳ theo biến $\mathbf{x}$.

Vế phải của @eq:dep-liouville dương. Vậy đạo hàm của mỗi ánh xạ thời gian $t$ có định thức dương: một dòng không lật ngược không gian. Điều này phù hợp với sự kiện rằng $\varphi_t$ được nối với ánh xạ đồng nhất $\varphi_0$ bởi các ánh xạ $\varphi_s$, $0 \le s \le t$, mà dọc theo đó định thức không thể đi qua $0$.

## Thể tích

Định thức Jacobi của một ánh xạ đo sự thay đổi thể tích của nó (@thm:change-of-variables). Cùng với công thức Liouville, điều này trở thành một mệnh đề về dòng.

::: proposition prop:dep-volume (Thể tích của một miền chuyển động)
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên $W$, cho $t$ là một thời điểm, và cho $D \subseteq W_t$ compact và đo được Jordan. Khi đó
$$ \operatorname{vol} \varphi_t(D) = \int_D \exp \Big( \int_0^t \operatorname{div} \mathbf{f}\big( \varphi_s(\boldsymbol{\xi}) \big) \, ds \Big) \, d\boldsymbol{\xi} . $$
Đặc biệt:

1. Nếu $\operatorname{div} \mathbf{f} = 0$ trên $W$ thì $\operatorname{vol} \varphi_t(D) = \operatorname{vol} D$.
2. Nếu $\operatorname{div} \mathbf{f} = c$ là hằng số thì $\operatorname{vol} \varphi_t(D) = e^{ct} \operatorname{vol} D$.
3. Nếu $\operatorname{div} \mathbf{f} \le -c < 0$ trên $W$ thì $\operatorname{vol} \varphi_t(D) \le e^{-ct} \operatorname{vol} D$ với $t \ge 0$.
:::

::: proof
Ánh xạ thời gian $t$ là một vi phôi từ tập mở $W_t$ lên $W_{-t}$ (@sec:dep-differentiable). @thm:change-of-variables với hàm $1$ cho $\operatorname{vol} \varphi_t(D) = \int_D |\det D\varphi_t|$. Thay @eq:dep-liouville vào, biểu thức này dương. Ba trường hợp suy ra từ các chặn cho hàm dưới dấu tích phân.
:::

Thể tích thay đổi với tốc độ $\frac{d}{dt} \operatorname{vol} \varphi_t(D) = \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$, tích phân của độ phân kỳ trên miền chuyển động. Đây là @exr:dep-volume-rate, và nó phù hợp với ý nghĩa của độ phân kỳ trong N2 như tốc độ mà một trường tạo ra diện tích trên một đơn vị diện tích.

## Các trường bảo toàn thể tích

Con lắc $x' = v$, $v' = -\sin x$ có độ phân kỳ $\partial v/\partial x + \partial(-\sin x)/\partial v = 0$. Vậy dòng của nó bảo toàn diện tích, điều này giải thích $\det X(1.5) = 1$ trong @ex:dep-variational-pendulum. Điều tương tự đúng với mọi hệ
$$ x' = \frac{\partial H}{\partial v}(x, v) , \qquad v' = -\frac{\partial H}{\partial x}(x, v) $$ {#eq:dep-hamilton-form}
với một hàm $H$ thuộc lớp $C^2$, vì độ phân kỳ của nó là $\partial^2 H / \partial x \partial v - \partial^2 H / \partial v \partial x = 0$. Con lắc có dạng này với $H = \tfrac12 v^2 - \cos x$, và mọi phương trình $x'' = g(x)$ cũng vậy, với $H = \tfrac12 v^2 - G(x)$ và $G' = g$. Một hệ có dạng @eq:dep-hamilton-form là một hệ Hamilton, và Chương 10 nghiên cứu chúng. Hàm $H$ là một tích phân đầu (@def:exu-first-integral), nên các quỹ đạo nằm trên các đường mức của nó, và dòng cũng bảo toàn diện tích.

Ma sát làm mất tính chất thứ hai. Con lắc tắt dần $x' = v$, $v' = -\sin x - cv$ có độ phân kỳ $-c$, và theo @prop:dep-volume dòng của nó nhân diện tích với $e^{-ct}$. @fig:dep-liouville cho thấy một đĩa các trạng thái ban đầu được cả hai dòng di chuyển. Khi không có ma sát, đĩa bị kéo dài dọc theo các đường mức của $H$, nhưng diện tích của nó giữ nguyên. Với $c = 0.4$ đĩa co lại, và diện tích của nó giảm theo hệ số $e^{-0.6} \approx 0.55$ sau mỗi bước $1.5$ đơn vị thời gian.

::: figure fig:dep-liouville {fig=n4-dep-liouville width=0.85}
Một đĩa bán kính $0.4$ quanh $(0, 1.5)$ và các ảnh của nó qua dòng tại các thời điểm $1.5$, $3$ và $4.5$. Các đường cong xám là các đường mức của $H = \tfrac12 v^2 - \cos x$. Ở con lắc không ma sát các ảnh bị kéo dài, và mỗi ảnh có diện tích $0.503$ của đĩa. Ở con lắc có ma sát $c = 0.4$ các diện tích là $0.276$, $0.151$ và $0.083$, tức là $0.503 e^{-0.4t}$.
:::

Một dòng bảo toàn thể tích không thể có một điểm cân bằng hút mọi điểm của một quả cầu quanh nó, vì khi đó một quả cầu sẽ được mang vào một quả cầu nhỏ hơn, có thể tích nhỏ hơn. Một dòng có độ phân kỳ âm đưa mọi miền bị chặn tới thể tích $0$ khi $t \to \infty$. Phương trình Lorenz trong @sec:dep-sensitive có độ phân kỳ $-41/3$, nhưng các nghiệm của nó không xích lại gần nhau: một miền trở nên mỏng theo một số hướng trong khi nó bị kéo dài theo một hướng khác.

::: example ex:dep-liouville-linear (Một hệ tuyến tính phẳng)
Với $\mathbf{x}' = A\mathbf{x}$ với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ độ phân kỳ là $a + d = \operatorname{tr} A$. Một điểm yên ngựa như $x' = x$, $y' = -y$ bảo toàn diện tích, và một điểm tiêu với $\operatorname{tr} A < 0$ làm co diện tích theo hệ số $e^{t \operatorname{tr} A}$.
:::

::: check chk:dep-liouville
1. Hãy tính $\det e^{tA}$ với $A = \begin{bmatrix} 1 & 2 \\ 3 & -4 \end{bmatrix}$ mà không tính $e^{tA}$.
2. Dòng của $x' = y$, $y' = x - x^3 - y$ có bảo toàn diện tích không? Hãy tìm diện tích của ảnh của hình vuông đơn vị tại $t = 2$.
3. Tại sao $\det D\varphi_t(\boldsymbol{\xi})$ không bao giờ âm?
:::
