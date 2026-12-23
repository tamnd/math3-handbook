---
title: Định lý hàm ẩn tổng quát
source: content/N2-multivariable-calculus/08-inverse-implicit/05-inv-implicit.md
source_hash: "5b6a0297"
translator: agent
reviewed_by: ""
---

Một hệ $m$ phương trình với $n$ ẩn, với $m < n$, thường để $n - m$ ẩn tự do và xác định $m$ ẩn còn lại. Với một hệ tuyến tính $A\mathbf{u} + B\mathbf{w} = \mathbf{c}$ với $\mathbf{u}$ thuộc $\mathbb{R}^{n-m}$, $\mathbf{w}$ thuộc $\mathbb{R}^m$ và một ma trận $m \times m$ khả nghịch $B$, điều này đúng chính xác: với mỗi $\mathbf{u}$ có một $\mathbf{w}$, cụ thể là $\mathbf{w} = B^{-1}(\mathbf{c} - A\mathbf{u})$. Định lý hàm ẩn nói rằng một hệ phi tuyến cũng hành xử như vậy gần một điểm, khi khối $B$ của ma trận Jacobi của nó khả nghịch.

## Ký hiệu

Cho $U \subseteq \mathbb{R}^n$ mở, và cho $\mathbf{F} \colon U \to \mathbb{R}^m$ với $1 \le m < n$. Ta tách mỗi điểm của $\mathbb{R}^n$ thành $\mathbf{x} = (\mathbf{u}, \mathbf{w})$, với $n - m$ tọa độ đầu trong $\mathbf{u}$ và $m$ tọa độ cuối trong $\mathbf{w}$. Ma trận Jacobi của $\mathbf{F}$ tại một điểm cũng tách tương tự thành hai khối,
$$ D\mathbf{F}(\mathbf{x}) = \begin{bmatrix} A(\mathbf{x}) & B(\mathbf{x}) \end{bmatrix} , $$
trong đó $A(\mathbf{x})$ là ma trận $m \times (n - m)$ gồm các đạo hàm riêng theo các tọa độ của $\mathbf{u}$, và $B(\mathbf{x})$ là ma trận $m \times m$ gồm các đạo hàm riêng theo các tọa độ của $\mathbf{w}$. Với $m = 1$ và $n = 2$, $A = F_x$ và $B = F_y$, và điều kiện $B \ne 0$ chính là điều kiện $F_y \ne 0$ của @thm:implicit-function-two-variables.

## Định lý

::: theorem thm:implicit-function (Định lý hàm ẩn)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{F} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $1 \le m < n$, cho $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$ là một điểm của $U$, và đặt $\mathbf{c} = \mathbf{F}(\mathbf{a})$. Viết $D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} A & B \end{bmatrix}$ như trên, và giả sử ma trận $m \times m$ $B$ khả nghịch. Khi đó có một tập mở $V$ của $\mathbb{R}^{n-m}$ với $\mathbf{b} \in V$, một tập mở $W \subseteq U$ với $\mathbf{a} \in W$, và một ánh xạ $\boldsymbol{\varphi} \colon V \to \mathbb{R}^m$ thuộc lớp $C^1$ với $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$, sao cho
$$ \{ \mathbf{x} \in W : \mathbf{F}(\mathbf{x}) = \mathbf{c} \} = \{ (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) : \mathbf{u} \in V \} . $$ {#eq:inv-implicit-graph}
Với mỗi $\mathbf{u}$ thuộc $V$, khối $B(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ khả nghịch, và
$$ D\boldsymbol{\varphi}(\mathbf{u}) = -B\big(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})\big)^{-1} A\big(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})\big) , \qquad \text{đặc biệt} \qquad D\boldsymbol{\varphi}(\mathbf{b}) = -B^{-1} A . $$ {#eq:inv-implicit-jacobian}
Nếu $\mathbf{F}$ thuộc lớp $C^k$ thì $\boldsymbol{\varphi}$ thuộc lớp $C^k$.
:::

::: lean thm:implicit-function
:::

Ý tưởng của chứng minh là thêm $n - m$ phương trình vào hệ, để số phương trình bằng số ẩn, rồi dùng định lý hàm ngược. Các phương trình thêm vào nói rằng $\mathbf{u}$ giữ nguyên.

::: proof
Định nghĩa $\mathbf{G} \colon U \to \mathbb{R}^n$ bởi $\mathbf{G}(\mathbf{u}, \mathbf{w}) = \big(\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w})\big)$. Ánh xạ này thuộc lớp $C^1$, và ma trận Jacobi của nó có dạng khối
$$ D\mathbf{G}(\mathbf{x}) = \begin{bmatrix} I & 0 \\ A(\mathbf{x}) & B(\mathbf{x}) \end{bmatrix} , $$
với ma trận đơn vị $(n - m) \times (n - m)$ $I$ ở góc trên bên trái.

*Ma trận $D\mathbf{G}(\mathbf{x})$ khả nghịch khi và chỉ khi $B(\mathbf{x})$ khả nghịch.* Ta có $D\mathbf{G}(\mathbf{x})(\mathbf{p}, \mathbf{q}) = \big(\mathbf{p}, A(\mathbf{x})\mathbf{p} + B(\mathbf{x})\mathbf{q}\big)$. Nếu $B(\mathbf{x})$ khả nghịch và vectơ này bằng không thì $\mathbf{p} = \mathbf{0}$, nên $B(\mathbf{x})\mathbf{q} = \mathbf{0}$ và $\mathbf{q} = \mathbf{0}$. Nếu $B(\mathbf{x})\mathbf{q} = \mathbf{0}$ với $\mathbf{q} \ne \mathbf{0}$ thì $D\mathbf{G}(\mathbf{x})(\mathbf{0}, \mathbf{q}) = \mathbf{0}$. Trong cả hai trường hợp, @thm:invertible-matrix cho khẳng định.

*Nghịch đảo địa phương.* Tại $\mathbf{a}$ khối $B$ khả nghịch, nên $D\mathbf{G}(\mathbf{a})$ khả nghịch. Theo định lý hàm ngược (@thm:inverse-function), có một tập mở $W \subseteq U$ với $\mathbf{a} \in W$ và một tập mở $W'$ của $\mathbb{R}^n$ với $\mathbf{G}(\mathbf{a}) = (\mathbf{b}, \mathbf{c}) \in W'$, sao cho $\mathbf{G}$ ánh xạ $W$ một đối một lên $W'$. Ánh xạ ngược $\mathbf{H} \colon W' \to W$ thuộc lớp $C^1$. Ánh xạ $\mathbf{G}$ không thay đổi $n - m$ tọa độ đầu, nên $\mathbf{H}$ cũng vậy: nếu $\mathbf{H}(\mathbf{v}, \mathbf{z}) = (\mathbf{u}, \mathbf{w})$ thì $(\mathbf{v}, \mathbf{z}) = \mathbf{G}(\mathbf{u}, \mathbf{w}) = (\mathbf{u}, \mathbf{F}(\mathbf{u}, \mathbf{w}))$, nên $\mathbf{u} = \mathbf{v}$. Vậy $\mathbf{H}(\mathbf{v}, \mathbf{z}) = (\mathbf{v}, \mathbf{h}(\mathbf{v}, \mathbf{z}))$ với một ánh xạ $\mathbf{h} \colon W' \to \mathbb{R}^m$ thuộc lớp $C^1$, gồm $m$ thành phần cuối của $\mathbf{H}$.

*Hàm ẩn.* Đặt $V = \{\mathbf{u} \in \mathbb{R}^{n-m} : (\mathbf{u}, \mathbf{c}) \in W'\}$. Đây là nghịch ảnh của tập mở $W'$ qua ánh xạ liên tục $\mathbf{u} \mapsto (\mathbf{u}, \mathbf{c})$, nên nó mở (@prop:top-preimages), và nó chứa $\mathbf{b}$. Với $\mathbf{u}$ thuộc $V$, đặt $\boldsymbol{\varphi}(\mathbf{u}) = \mathbf{h}(\mathbf{u}, \mathbf{c})$. Theo quy tắc dây chuyền, ánh xạ này thuộc lớp $C^1$, và $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$, vì $\mathbf{H}(\mathbf{b}, \mathbf{c}) = \mathbf{a}$.

*Hai tập hợp trong @eq:inv-implicit-graph trùng nhau.* Cho $\mathbf{u} \in V$. Khi đó $(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{H}(\mathbf{u}, \mathbf{c})$ nằm trong $W$, và $\mathbf{G}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = (\mathbf{u}, \mathbf{c})$, nên $\mathbf{F}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$. Ngược lại, cho $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ thuộc $W$ thỏa mãn $\mathbf{F}(\mathbf{x}) = \mathbf{c}$. Khi đó $\mathbf{G}(\mathbf{x}) = (\mathbf{u}, \mathbf{c})$ nằm trong $\mathbf{G}(W) = W'$, nên $\mathbf{u} \in V$, và $\mathbf{x} = \mathbf{H}(\mathbf{u}, \mathbf{c}) = (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$.

*Đạo hàm.* Với $\mathbf{u}$ thuộc $V$, điểm $\mathbf{x} = (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ nằm trong $W$, nơi $\mathbf{G}$ có ánh xạ ngược khả vi $\mathbf{H}$. Theo @prop:inverse-derivative-rn, $D\mathbf{G}(\mathbf{x})$ khả nghịch, nên $B(\mathbf{x})$ khả nghịch. Lấy đạo hàm đồng nhất thức $\mathbf{F}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$ theo quy tắc dây chuyền (@thm:chain-rule-rn). Ánh xạ $\mathbf{u} \mapsto (\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u}))$ có ma trận Jacobi $\begin{bmatrix} I \\ D\boldsymbol{\varphi}(\mathbf{u}) \end{bmatrix}$, nên
$$ A(\mathbf{x}) + B(\mathbf{x}) \, D\boldsymbol{\varphi}(\mathbf{u}) = 0 , $$
và suy ra @eq:inv-implicit-jacobian. Nếu $\mathbf{F}$ thuộc lớp $C^k$ thì $\mathbf{G}$ cũng vậy, và theo @rem:inv-ck, $\mathbf{H}$ và $\boldsymbol{\varphi}$ cũng thế.
:::

Trong thực hành, bạn không tính $\boldsymbol{\varphi}$. Bạn tính ma trận Jacobi của nó tại $\mathbf{b}$ theo @eq:inv-implicit-jacobian, hoặc, cũng vậy thôi, bằng cách lấy đạo hàm các phương trình và giải một hệ tuyến tính để tìm các đạo hàm.

Định lý giải ra $m$ biến cuối. Bất kỳ $m$ biến nào cũng được, nếu $m$ cột của $D\mathbf{F}(\mathbf{a})$ ứng với chúng tạo thành một ma trận khả nghịch: đánh số lại các biến để chúng đứng cuối. Khi $D\mathbf{F}(\mathbf{a})$ có hạng $m$, nó có $m$ cột độc lập tuyến tính, và định lý áp dụng được cho các biến tương ứng. Bạn có thể chọn những $m$ biến nào thì tùy vào điểm.

## Các ví dụ

::: example ex:inv-sphere-plane (Một đường tròn trong không gian)
Mặt cầu $x^2 + y^2 + z^2 = 6$ và mặt phẳng $x + y + z = 4$ cắt nhau theo một đường tròn, chứa điểm $\mathbf{a} = (1, 2, 1)$. Ở đây $n = 3$ và $m = 2$, với
$$ \mathbf{F}(x, y, z) = \begin{bmatrix} x^2 + y^2 + z^2 - 6 \\ x + y + z - 4 \end{bmatrix}, \qquad D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} 2 & 4 & 2 \\ 1 & 1 & 1 \end{bmatrix} . $$
Để giải $(y, z)$ theo $x$, lấy $\mathbf{u} = x$ và $\mathbf{w} = (y, z)$:
$$ A = \begin{bmatrix} 2 \\ 1 \end{bmatrix}, \qquad B = \begin{bmatrix} 4 & 2 \\ 1 & 1 \end{bmatrix}, \qquad \det B = 2 . $$
Theo định lý, gần $\mathbf{a}$ đường tròn là đồ thị của một ánh xạ thuộc lớp $C^1$ $x \mapsto (\varphi_1(x), \varphi_2(x))$, và
$$ \begin{bmatrix} \varphi_1'(1) \\ \varphi_2'(1) \end{bmatrix} = -B^{-1}A = -\frac12 \begin{bmatrix} 1 & -2 \\ -1 & 4 \end{bmatrix} \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -1 \end{bmatrix} . $$
Vậy tại $\mathbf{a}$ có $y' = 0$ và $z' = -1$, và đường tròn có hướng tiếp tuyến $(1, 0, -1)$ tại đó. Với $x = 1.1$, xấp xỉ tuyến tính cho $(y, z) \approx (2, 0.9)$, và giá trị chính xác là $(1.9908, 0.9092)$.

Ta có thể giải $(x, z)$ theo $y$ không? Các cột của $x$ và $z$ tạo thành ma trận $\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$, suy biến, nên định lý không áp dụng được. Thật ra $y$ không thể làm tham số gần $\mathbf{a}$: giá trị $y = 2$ là giá trị lớn nhất của $y$ trên đường tròn. Nên với $y$ nhỏ hơn $2$ một chút có hai điểm của đường tròn gần $\mathbf{a}$, và với $y > 2$ thì không có điểm nào. Các cột của $x$ và $y$ tạo thành ma trận $\begin{bmatrix} 2 & 4 \\ 1 & 1 \end{bmatrix}$ có định thức $-2$, nên gần $\mathbf{a}$ bạn cũng có thể giải $(x, y)$ theo $z$.
:::

::: example ex:inv-which-variables (Giải ra đúng các biến)
Hệ
$$ x^2 - y^2 + uv = 1, \qquad 2xy + u - v = 0 $$
đúng tại $(x, y, u, v) = (1, 0, 0, 0)$. Ma trận Jacobi của các vế trái, theo thứ tự $(x, y, u, v)$, là
$$ \begin{bmatrix} 2x & -2y & v & u \\ 2y & 2x & 1 & -1 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 1 & -1 \end{bmatrix} \quad \text{tại } (1, 0, 0, 0) . $$
Các cột của $(x, y)$ tạo thành ma trận khả nghịch $2I$, nên gần điểm này hệ xác định $x$ và $y$ như các hàm thuộc lớp $C^1$ của $(u, v)$. Với $A = \begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}$ và $B = 2I$,
$$ D\boldsymbol{\varphi}(0, 0) = -\tfrac12 \begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}, \qquad \text{nên} \qquad \frac{\partial x}{\partial u} = \frac{\partial x}{\partial v} = 0, \quad \frac{\partial y}{\partial u} = -\frac12, \quad \frac{\partial y}{\partial v} = \frac12 . $$
Các cột của $(u, v)$ tạo thành ma trận $\begin{bmatrix} 0 & 0 \\ 1 & -1 \end{bmatrix}$, suy biến. Vậy định lý không cho phép giải $u$ và $v$ theo $x$ và $y$ tại điểm này. Các cột của $(x, u)$ tạo thành $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, nên bạn có thể giải $x$ và $u$ theo $y$ và $v$.
:::

::: check chk:inv-implicit
1. Phương trình $xyz + \sin(x + y + z) = 0$ đúng tại gốc tọa độ. Chứng tỏ rằng gần gốc tọa độ nó xác định $z$ như một hàm thuộc lớp $C^1$ của $(x, y)$, và tìm $\partial z/\partial x$ và $\partial z/\partial y$ tại gốc tọa độ.
2. Một hệ $3$ phương trình với $5$ ẩn có ma trận Jacobi hạng $3$ tại một nghiệm $\mathbf{a}$. Gần $\mathbf{a}$, bạn có thể chọn tự do bao nhiêu ẩn, và khi đó bao nhiêu ẩn là hàm của chúng?
:::
