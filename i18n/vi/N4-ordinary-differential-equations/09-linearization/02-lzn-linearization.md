---
title: "Tuyến tính hóa"
source: content/N4-ordinary-differential-equations/09-linearization/02-lzn-linearization.md
source_hash: "e4bfc0e4"
translator: agent
reviewed_by: ""
---

Gần một điểm cân bằng $\mathbf{p}$, trường $\mathbf{f}$ nhỏ, và xấp xỉ tuyến tính tốt nhất của nó được cho bởi ma trận Jacobi. Trong tọa độ $\mathbf{y} = \mathbf{x} - \mathbf{p}$, hệ trở thành một hệ tuyến tính cộng với một sai số nhỏ. Mục này định nghĩa hệ tuyến tính đó và chứng tỏ rằng nó mô tả dòng gần $\mathbf{p}$ với mỗi thời điểm cố định.

## Ma trận Jacobi tại một điểm cân bằng

Cho $\mathbf{p}$ là một điểm cân bằng của @eq:lzn-system và cho $A = D\mathbf{f}(\mathbf{p})$ là ma trận Jacobi của $\mathbf{f}$ tại $\mathbf{p}$ (@def:jacobian-matrix). Theo @thm:jacobian-represents-derivative và $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{f}(\mathbf{p} + \mathbf{y}) = A \mathbf{y} + \mathbf{r}(\mathbf{y}) , \qquad \frac{|\mathbf{r}(\mathbf{y})|}{|\mathbf{y}|} \to 0 \quad \text{khi } \mathbf{y} \to \mathbf{0} . $$ {#eq:lzn-remainder}
Vậy $\mathbf{x} = \mathbf{p} + \mathbf{y}$ là nghiệm của @eq:lzn-system đúng khi $\mathbf{y}' = A\mathbf{y} + \mathbf{r}(\mathbf{y})$, và với $\mathbf{y}$ nhỏ, số hạng $\mathbf{r}(\mathbf{y})$ nhỏ so với $A\mathbf{y}$.

::: definition def:lzn-linearization (Tuyến tính hóa)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, với $\mathbf{f}$ thuộc lớp $C^1$. Hệ tuyến tính
$$ \mathbf{y}' = A \mathbf{y} , \qquad A = D\mathbf{f}(\mathbf{p}) , $$ {#eq:lzn-linear}
là **tuyến tính hóa** của hệ tại $\mathbf{p}$.
:::

::: lean def:lzn-linearization
:::

Trong mặt phẳng, loại của tuyến tính hóa suy ra từ vết và định thức của $A$ theo @thm:lsys-classification. Phần còn lại của chương hỏi khi nào loại này cũng là loại của hệ phi tuyến gần $\mathbf{p}$.

::: example ex:lzn-pendulum-linear (Con lắc, tuyến tính hóa)
Với con lắc @eq:lzn-pendulum,
$$ D\mathbf{f}(x_1, x_2) = \begin{pmatrix} 0 & 1 \\ -\cos x_1 & -c \end{pmatrix} . $$
Tại $(0, 0)$ ma trận có vết $T = -c$ và định thức $D = 1$. Với $0 < c < 2$ ta có $D > T^2/4$ và $T < 0$, nên tuyến tính hóa là một điểm tiêu ổn định. Với $c = \frac12$ các trị riêng là $-\frac14 \pm i\frac{\sqrt{15}}{4}$. Tại $(\pi, 0)$ ma trận là $\begin{pmatrix} 0 & 1 \\ 1 & -c \end{pmatrix}$ với $D = -1 < 0$, một điểm yên ngựa với mọi $c$, với các trị riêng $\frac12 \big( -c \pm \sqrt{c^2 + 4} \big)$. Đây là ô giữa và ô bên phải của @fig:lzn-opening.
:::

::: example ex:lzn-competition-linear (Hai loài cạnh tranh, tuyến tính hóa)
Với @eq:lzn-competition,
$$ D\mathbf{f}(x, y) = \begin{pmatrix} 3 - 2x - 2y & -2x \\ -y & 2 - x - 2y \end{pmatrix} . $$
Tại $(0, 0)$ nó là $\operatorname{diag}(3, 2)$, một điểm nút không ổn định. Tại $(3, 0)$ nó là $\begin{pmatrix} -3 & -6 \\ 0 & -1 \end{pmatrix}$, với các trị riêng $-3$ và $-1$, một điểm nút ổn định. Tại $(0, 2)$ nó là $\begin{pmatrix} -1 & 0 \\ -2 & -2 \end{pmatrix}$, với các trị riêng $-1$ và $-2$, lại là một điểm nút ổn định. Tại $(1, 1)$ nó là $\begin{pmatrix} -1 & -2 \\ -1 & -1 \end{pmatrix}$, với $D = -1$, một điểm yên ngựa với các trị riêng $-1 \pm \sqrt2$. Các loại này khớp với @fig:lzn-competition.
:::

Với mô hình SIR, ma trận Jacobi của $(S, I) \mapsto (-\beta S I, \beta S I - \gamma I)$ tại một điểm cân bằng $(S_0, 0)$ là
$$ \begin{pmatrix} 0 & -\beta S_0 \\ 0 & \beta S_0 - \gamma \end{pmatrix} , $$
với các trị riêng $0$ và $\beta S_0 - \gamma$. Trị riêng $0$ ứng với phương của đường thẳng các điểm cân bằng. Trị riêng kia dương đúng khi ở trên ngưỡng, $S_0 > \rho$. Một tuyến tính hóa có trị riêng $0$ không thuộc bốn loại của @thm:lsys-classification, và nó sẽ không được các định lý của chương này bao quát.

## Đạo hàm của dòng

Dòng $\varphi_t$ của @eq:lzn-system thuộc lớp $C^1$, và đạo hàm $D\varphi_t(\boldsymbol{\xi})$ của nó là nghiệm của phương trình biến phân dọc theo nghiệm đi qua $\boldsymbol{\xi}$ (@thm:dep-differentiable). Tại một điểm cân bằng nghiệm này là hằng, và phương trình biến phân có hệ số hằng.

::: proposition prop:lzn-flow-derivative (Đạo hàm của dòng tại một điểm cân bằng)
Cho $\mathbf{p}$ là một điểm cân bằng của @eq:lzn-system và $A = D\mathbf{f}(\mathbf{p})$. Với mỗi $t \in \mathbb{R}$, ánh xạ thời gian $t$ $\varphi_t$ xác định và thuộc lớp $C^1$ trên một lân cận của $\mathbf{p}$, và
$$ D\varphi_t(\mathbf{p}) = e^{tA} . $$
Vậy $\varphi_t(\mathbf{p} + \mathbf{y}) = \mathbf{p} + e^{tA} \mathbf{y} + o(|\mathbf{y}|)$ khi $\mathbf{y} \to \mathbf{0}$, với mỗi $t$ cố định.
:::

::: proof
Nghiệm đi qua $\mathbf{p}$ là hằng và tồn tại với mọi $t$, nên $(t, \mathbf{p})$ nằm trong miền $\Omega$ của dòng. Miền này mở theo @prop:dep-flow-continuous, và dòng thuộc lớp $C^1$ trên đó theo @thm:dep-differentiable. Vậy $\varphi_t$ xác định và thuộc lớp $C^1$ trên một lân cận của $\mathbf{p}$. Cũng theo định lý đó, $X(t) = D\varphi_t(\mathbf{p})$ là nghiệm của phương trình biến phân @eq:dep-variational dọc theo $t \mapsto \varphi_t(\mathbf{p}) = \mathbf{p}$, tức là $X' = D\mathbf{f}(\mathbf{p}) X = A X$ với $X(0) = I$. Nghiệm của hệ tuyến tính này là $X(t) = e^{tA}$ theo @thm:lsys-exp-solution. Khẳng định cuối chính là định nghĩa của đạo hàm.
:::

Vậy, tới bậc nhất, dòng gần $\mathbf{p}$ là dòng của tuyến tính hóa. @fig:lzn-zoom cho thấy điều này có nghĩa gì tại điểm yên ngựa $(\pi, 0)$ của con lắc tắt dần. Trong một cửa sổ lớn, các đường cong gồm các điểm dần tới điểm yên ngựa, hoặc đi ra từ nó, uốn cong ra xa các đường thẳng vectơ riêng. Trong các cửa sổ ngày càng nhỏ hơn, chân dung pha phi tuyến trông ngày càng giống điểm yên ngựa tuyến tính của @fig:lzn-opening.

::: figure fig:lzn-zoom {fig=n4-lzn-zoom width=1.0}
Con lắc tắt dần @eq:lzn-pendulum với $c = \frac12$ gần điểm yên ngựa $(\pi, 0)$, trong các tọa độ $(x_1 - \pi, x_2)$, trong các cửa sổ có nửa chiều rộng $3$, $0.6$ và $0.1$. Các đường cong màu nhấn là các quỹ đạo dần tới điểm yên ngựa (nét liền) và rời khỏi nó (nét đứt). Các đường nét đứt màu nhạt là các đường thẳng vectơ riêng của tuyến tính hóa. Trong cửa sổ nhỏ nhất không thể phân biệt hai bức tranh.
:::

Mệnh đề là một khẳng định cho từng $t$ một. Sai số $o(|\mathbf{y}|)$ phụ thuộc vào $t$, và với một điểm yên ngựa nó tăng theo $t$, vì chính $e^{tA}$ tăng. Vậy riêng mệnh đề này không nói một nghiệm đi về đâu khi $t \to \infty$. Để biết điều đó, ta cần các đánh giá đúng đồng thời với mọi $t \ge 0$. Mục tiếp theo đưa ra các đánh giá đó khi mọi trị riêng của $A$ có phần thực âm.

::: check chk:lzn-linearization
1. Tìm tuyến tính hóa của $x' = \sin x + y$, $y' = x y - y$ tại gốc tọa độ.
2. Với con lắc với $c = 3$, tuyến tính hóa tại $(0, 0)$ thuộc loại nào?
3. Với $x' = -x$, $y' = y + x^2$, hãy tính $D\varphi_t(\mathbf{0})$ bằng @prop:lzn-flow-derivative.
:::
