---
title: Bình phương tối thiểu
source: content/N2-multivariable-calculus/07-extrema/06-ext-least-squares.md
source_hash: "1866b0ba"
translator: agent
reviewed_by: ""
---

A1 đã giải hệ $A\mathbf{x} = \mathbf{b}$ có nhiều phương trình hơn ẩn theo nghĩa bình phương tối thiểu (@def:least-squares-solution). Một nghiệm bình phương tối thiểu làm cho sai số $\lVert A\mathbf{x} - \mathbf{b} \rVert$ nhỏ nhất có thể. A1 tìm nghiệm này bằng các phép chiếu trực giao, và điều đó dẫn đến các phương trình chuẩn $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ (@thm:normal-equations). Ở đây ta tìm lại cùng các phương trình đó bằng giải tích, như các điểm tới hạn của một hàm $n$ biến.

## Sai số như một hàm số

Cho $A$ là một ma trận $m \times n$ và $\mathbf{b} \in \mathbb{R}^m$. Bình phương sai số là
$$ E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2 = \sum_{i=1}^{m} \big( (A\mathbf{x})_i - b_i \big)^2 , \qquad \mathbf{x} \in \mathbb{R}^n . $$
Đây là một đa thức bậc hai theo các tọa độ của $\mathbf{x}$. Với mỗi $\mathbf{x}$ và $\mathbf{h}$, vectơ $A(\mathbf{x} + \mathbf{h}) - \mathbf{b}$ là tổng của $A\mathbf{x} - \mathbf{b}$ và $A\mathbf{h}$, nên
$$ E(\mathbf{x} + \mathbf{h}) = E(\mathbf{x}) + 2 \, \mathbf{h}^{\mathsf T} A^{\mathsf T} (A\mathbf{x} - \mathbf{b}) + \lVert A\mathbf{h} \rVert^2 . $$ {#eq:ext-lsq-expansion}
Số hạng ở giữa tuyến tính theo $\mathbf{h}$, và số hạng cuối không vượt quá $\lVert A \rVert_F^2 \lVert \mathbf{h} \rVert^2$ theo @eq:rn-frobenius-bound. Vậy số hạng ở giữa là đạo hàm, và số hạng cuối là số hạng cấp hai:
$$ \nabla E(\mathbf{x}) = 2 A^{\mathsf T} (A\mathbf{x} - \mathbf{b}), \qquad H_E(\mathbf{x}) = 2 A^{\mathsf T} A . $$ {#eq:ext-lsq-gradient}
Các điểm tới hạn của $E$ là các nghiệm của $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{b}$, tức là các phương trình chuẩn.

::: proposition prop:least-squares-minimum (Bình phương tối thiểu như một cực tiểu)
Cho $A$ là một ma trận $m \times n$, cho $\mathbf{b} \in \mathbb{R}^m$, và cho $E(\mathbf{x}) = \lVert A\mathbf{x} - \mathbf{b} \rVert^2$.

1. Một điểm $\hat{\mathbf{x}}$ là một điểm cực tiểu toàn cục của $E$ khi và chỉ khi $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$.
2. Nếu các cột của $A$ độc lập tuyến tính thì $A^{\mathsf T}A$ xác định dương, và $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1} A^{\mathsf T}\mathbf{b}$ là điểm cực tiểu duy nhất của $E$.
:::

::: proof
1. Giả sử $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$. Khi đó số hạng ở giữa của @eq:ext-lsq-expansion tại $\hat{\mathbf{x}}$ bằng không, và
$$ E(\hat{\mathbf{x}} + \mathbf{h}) = E(\hat{\mathbf{x}}) + \lVert A\mathbf{h} \rVert^2 \ge E(\hat{\mathbf{x}}) \qquad \text{với mọi } \mathbf{h} . $$
Vậy $\hat{\mathbf{x}}$ là một điểm cực tiểu toàn cục. Ngược lại, một điểm cực tiểu toàn cục của $E$ trên $\mathbb{R}^n$ là một điểm tới hạn theo @thm:fermat-rn, nên $\nabla E(\hat{\mathbf{x}}) = \mathbf{0}$, và đây chính là các phương trình chuẩn theo @eq:ext-lsq-gradient.
2. Nếu các cột của $A$ độc lập tuyến tính thì $A\mathbf{h} \ne \mathbf{0}$ với $\mathbf{h} \ne \mathbf{0}$. Vậy $\mathbf{h}^{\mathsf T}A^{\mathsf T}A\mathbf{h} = \lVert A\mathbf{h} \rVert^2 > 0$, và $A^{\mathsf T}A$ xác định dương. Khi đó nó khả nghịch (@thm:ata-invertible), và các phương trình chuẩn có đúng một nghiệm. Theo đẳng thức hiển thị trong phần 1, $E(\hat{\mathbf{x}} + \mathbf{h}) > E(\hat{\mathbf{x}})$ với $\mathbf{h} \ne \mathbf{0}$, nên không có điểm nào khác cho giá trị nhỏ nhất.
:::

::: lean prop:least-squares-minimum
:::

Chứng minh không dùng tiêu chuẩn đạo hàm cấp hai. Với một đa thức bậc hai, công thức Taylor là chính xác, và @eq:ext-lsq-expansion cho thấy toàn bộ hàm số cùng một lúc. Ma trận Hesse $2A^{\mathsf T}A$ nửa xác định dương với mọi $A$. Trong @sec:ext-convex điều này có nghĩa là $E$ lồi, và nó giải thích vì sao mỗi điểm tới hạn là một cực tiểu toàn cục.

## Khớp một mặt phẳng

::: example ex:ext-lsq-plane (Mặt phẳng tốt nhất qua chín điểm)
Chín số đo $z_i$ được lấy tại các điểm $(x_i, y_i)$ của lưới $\{0, 1, 2\}^2$:

| $(x, y)$ | $(0,0)$ | $(1,0)$ | $(2,0)$ | $(0,1)$ | $(1,1)$ | $(2,1)$ | $(0,2)$ | $(1,2)$ | $(2,2)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z$ | 1 | 2 | 4 | 2 | 3 | 5 | 4 | 5 | 7 |

Ta tìm mặt phẳng $z = c_0 + c_1 x + c_2 y$ làm cho tổng bình phương các sai số theo phương thẳng đứng
$$ E(c_0, c_1, c_2) = \sum_{i=1}^{9} (c_0 + c_1 x_i + c_2 y_i - z_i)^2 $$
nhỏ nhất. Ma trận $A$ có các hàng $(1, x_i, y_i)$. Trên lưới, mỗi biến $x$ và $y$ nhận các giá trị $0, 1, 2$, mỗi giá trị ba lần, nên $\sum x_i = \sum y_i = 9$, $\sum x_i^2 = \sum y_i^2 = 15$ và $\sum x_i y_i = 3 \cdot 3 = 9$. Dữ liệu cho $\sum z_i = 33$ và $\sum x_i z_i = \sum y_i z_i = 42$. Các phương trình chuẩn là
$$ \begin{bmatrix} 9 & 9 & 9 \\ 9 & 15 & 9 \\ 9 & 9 & 15 \end{bmatrix} \begin{bmatrix} c_0 \\ c_1 \\ c_2 \end{bmatrix} = \begin{bmatrix} 33 \\ 42 \\ 42 \end{bmatrix} . $$
Trừ hàng thứ nhất khỏi hàng thứ hai và hàng thứ ba: $6c_1 = 9$ và $6c_2 = 9$, nên $c_1 = c_2 = \tfrac32$. Khi đó $9c_0 = 33 - 27$ cho $c_0 = \tfrac23$. Mặt phẳng tốt nhất là
$$ z = \tfrac23 + \tfrac32 x + \tfrac32 y . $$
Các sai số $z_i - (\tfrac23 + \tfrac32 x_i + \tfrac32 y_i)$ bằng $\tfrac13$ tại bốn góc, $-\tfrac16$ tại bốn trung điểm của các cạnh, và $-\tfrac23$ tại tâm. Tổng của chúng bằng 0, và giá trị nhỏ nhất là $E = 4 \cdot \tfrac19 + 4 \cdot \tfrac{1}{36} + \tfrac49 = 1$. Các định thức con chính góc của $A^{\mathsf T}A$ là $9$, $54$ và $324$, nên ma trận này xác định dương, và mặt phẳng trên là mặt phẳng tốt nhất duy nhất. @fig:ext-least-squares-plane cho thấy các điểm và mặt phẳng.
:::

::: figure fig:ext-least-squares-plane {fig=n2-least-squares-plane width=0.7}
Chín điểm dữ liệu và mặt phẳng tốt nhất $z = \tfrac23 + \tfrac32 x + \tfrac32 y$. Các đoạn thẳng đứng là các sai số. Bốn góc nằm cao hơn mặt phẳng $\tfrac13$, và năm điểm còn lại nằm dưới mặt phẳng, được vẽ bằng các chấm rỗng. Tổng bình phương các sai số bằng 1, nhỏ nhất có thể đối với một mặt phẳng.
:::

A1 khớp một đường thẳng với các điểm $(t_i, y_i)$ theo cùng cách đó (@prop:regression-line), và @exr:ext-least-squares-line yêu cầu bạn tìm đường thẳng này bằng giải tích.

::: check chk:ext-least-squares
Cho $y_1, \dots, y_m$ là các số. Số $c$ nào làm cho $E(c) = \sum_{i=1}^{m} (c - y_i)^2$ nhỏ nhất? Ma trận $A$ và vectơ $\mathbf{b}$ của bài toán này là gì?
:::
