---
title: Tập mức và không gian tiếp xúc
source: content/N2-multivariable-calculus/08-inverse-implicit/06-inv-level-sets.md
source_hash: "fb8bab07"
translator: agent
reviewed_by: ""
---

Một tập mức $\{\mathbf{x} : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$ có thể là một mặt trơn, như mặt cầu, hoặc có thể có các góc và các chỗ cắt nhau, như một mặt nón tại đỉnh của nó hoặc một hình số tám tại tâm của nó. Định lý hàm ẩn phân biệt các điểm tốt với các điểm xấu: tại một điểm mà ma trận Jacobi có hạng đầy đủ, tập mức là một đồ thị, và các hướng tiếp xúc của nó tạo thành một không gian con. Chương 9 dùng những sự kiện này để tìm cực trị trên các tập mức.

## Giá trị chính quy

::: definition def:regular-value (Điểm chính quy và giá trị chính quy)
Cho $U \subseteq \mathbb{R}^n$ mở, và cho $\mathbf{F} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $m \le n$. Một điểm $\mathbf{x}$ của $U$ là một **điểm chính quy** của $\mathbf{F}$ khi ma trận $D\mathbf{F}(\mathbf{x})$ có hạng $m$. Một vectơ $\mathbf{c}$ của $\mathbb{R}^m$ là một **giá trị chính quy** của $\mathbf{F}$ khi mọi điểm $\mathbf{x}$ của $U$ với $\mathbf{F}(\mathbf{x}) = \mathbf{c}$ đều là điểm chính quy. Khi $\mathbf{F}(\mathbf{a}) = \mathbf{c}$ và $\mathbf{a}$ là một điểm chính quy, ta nói rằng $\mathbf{c}$ là một giá trị chính quy gần $\mathbf{a}$.
:::

::: lean def:regular-value
:::

Hạng $m$ là hạng lớn nhất có thể của một ma trận cỡ $m \times n$. Nó có nghĩa là $m$ hàng của $D\mathbf{F}(\mathbf{x})$, tức các gradient của các thành phần $F_1, \dots, F_m$, độc lập tuyến tính. Với một hàm, $m = 1$, một điểm là chính quy khi $\nabla F(\mathbf{x}) \ne \mathbf{0}$, nên các điểm không chính quy là các điểm tới hạn của Chương 7 (@def:critical-point). Một giá trị mà $\mathbf{F}$ không nhận là một giá trị chính quy, vì không có gì để kiểm tra.

Cách nói "giá trị chính quy gần $\mathbf{a}$" được biện minh bởi tính liên tục. Nếu $D\mathbf{F}(\mathbf{a})$ có hạng $m$, thì có $m$ cột của nó tạo thành một ma trận có định thức khác không. Định thức này là một đa thức theo các phần tử của $D\mathbf{F}(\mathbf{x})$ (@thm:det-formula), nên nó là một hàm liên tục của $\mathbf{x}$, và nó vẫn khác không trên một quả cầu quanh $\mathbf{a}$. Vậy mọi điểm gần $\mathbf{a}$ cũng là điểm chính quy.

::: corollary cor:inv-level-set-graph (Tập mức gần các điểm chính quy) {lean="none: phát biểu chọn m trong số n tọa độ và đặt chúng ở cuối, còn thư viện này chỉ phát biểu định lý hàm ẩn với một cách tách tọa độ cho trước"}
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{F} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $m < n$, và cho $\mathbf{a}$ là một điểm chính quy của $\mathbf{F}$ với $\mathbf{F}(\mathbf{a}) = \mathbf{c}$. Đặt $S = \{\mathbf{x} \in U : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$. Khi đó có $m$ tọa độ và một tập mở $W$ với $\mathbf{a} \in W$ sao cho các điểm của $S$ trong $W$ tạo thành đồ thị của một ánh xạ thuộc lớp $C^1$. Ánh xạ này cho $m$ tọa độ đó như các hàm của $n - m$ tọa độ còn lại.
:::

::: proof
Ma trận $D\mathbf{F}(\mathbf{a})$ có $m$ cột độc lập tuyến tính. Ma trận vuông gồm các cột này khả nghịch. Đánh số lại các tọa độ sao cho các cột này đứng cuối, và áp dụng @thm:implicit-function.
:::

Vậy gần một điểm chính quy, tập mức trông như một mảnh của $\mathbb{R}^{n-m}$ bị uốn cong trong không gian: một đường cong khi $n - m = 1$, một mặt khi $n - m = 2$.

## Không gian tiếp xúc

Có những hướng nào để rời một điểm $\mathbf{a}$ của một tập mức $S$ mà vẫn ở trong $S$? Một đường cong trong $S$ đi qua $\mathbf{a}$ có một vận tốc tại $\mathbf{a}$, và ta gom các vận tốc này lại.

::: definition def:tangent-space-level-set (Không gian tiếp xúc của một tập mức)
Cho $S$ là một tập của $\mathbb{R}^n$, và cho $\mathbf{a} \in S$. Một vectơ $\mathbf{v}$ của $\mathbb{R}^n$ là một vectơ tiếp xúc của $S$ tại $\mathbf{a}$ khi có một số $\delta > 0$ và một đường cong $\boldsymbol{\gamma} \colon (-\delta, \delta) \to \mathbb{R}^n$ thuộc lớp $C^1$ với các giá trị trong $S$, $\boldsymbol{\gamma}(0) = \mathbf{a}$ và $\boldsymbol{\gamma}'(0) = \mathbf{v}$. Tập các vectơ tiếp xúc của $S$ tại $\mathbf{a}$ là **không gian tiếp xúc** của $S$ tại $\mathbf{a}$, ký hiệu $T_{\mathbf{a}}S$.
:::

::: lean def:tangent-space-level-set
:::

Vectơ không luôn là một vectơ tiếp xúc: lấy đường cong hằng. Với một tập mức tại một điểm chính quy, không gian tiếp xúc là một không gian con, và ma trận Jacobi mô tả nó.

::: proposition prop:tangent-space-kernel (Không gian tiếp xúc là một hạt nhân)
Cho $U \subseteq \mathbb{R}^n$ mở, cho $\mathbf{F} \colon U \to \mathbb{R}^m$ thuộc lớp $C^1$ với $m < n$, đặt $S = \{\mathbf{x} \in U : \mathbf{F}(\mathbf{x}) = \mathbf{c}\}$, và cho $\mathbf{a}$ là một điểm của $S$ đồng thời là điểm chính quy của $\mathbf{F}$. Khi đó
$$ T_{\mathbf{a}}S = \ker D\mathbf{F}(\mathbf{a}) = \{ \mathbf{v} \in \mathbb{R}^n : D\mathbf{F}(\mathbf{a})\mathbf{v} = \mathbf{0} \} . $$ {#eq:inv-tangent-kernel}
Nói riêng, $T_{\mathbf{a}}S$ là một không gian con của $\mathbb{R}^n$ có số chiều $n - m$.
:::

::: proof
Cho $\mathbf{v}$ là một vectơ tiếp xúc, với đường cong $\boldsymbol{\gamma}$. Khi đó $\mathbf{F}(\boldsymbol{\gamma}(t)) = \mathbf{c}$ với $|t| < \delta$. Lấy đạo hàm tại $t = 0$ theo quy tắc dây chuyền (@thm:chain-rule-rn): $D\mathbf{F}(\mathbf{a})\boldsymbol{\gamma}'(0) = \mathbf{0}$. Vậy $\mathbf{v}$ nằm trong hạt nhân.

Ngược lại, cho $D\mathbf{F}(\mathbf{a})\mathbf{v} = \mathbf{0}$. Đánh số lại các tọa độ như trong @cor:inv-level-set-graph, sao cho $D\mathbf{F}(\mathbf{a}) = \begin{bmatrix} A & B \end{bmatrix}$ với $B$ khả nghịch, $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$, và viết $\mathbf{v} = (\mathbf{p}, \mathbf{q})$ theo cùng cách. Khi đó $A\mathbf{p} + B\mathbf{q} = \mathbf{0}$, nên $\mathbf{q} = -B^{-1}A\mathbf{p}$. Lấy $V$, $W$ và $\boldsymbol{\varphi}$ từ @thm:implicit-function. Vì $V$ mở, có một số $\delta > 0$ với $\mathbf{b} + t\mathbf{p} \in V$ khi $|t| < \delta$. Đặt
$$ \boldsymbol{\gamma}(t) = \big(\mathbf{b} + t\mathbf{p}, \ \boldsymbol{\varphi}(\mathbf{b} + t\mathbf{p})\big) . $$
Đường cong này nằm trong $S$ theo @eq:inv-implicit-graph, nó thuộc lớp $C^1$, $\boldsymbol{\gamma}(0) = \mathbf{a}$, và theo quy tắc dây chuyền và @eq:inv-implicit-jacobian
$$ \boldsymbol{\gamma}'(0) = \big(\mathbf{p}, \ D\boldsymbol{\varphi}(\mathbf{b})\mathbf{p}\big) = (\mathbf{p}, \ -B^{-1}A\mathbf{p}) = (\mathbf{p}, \mathbf{q}) = \mathbf{v} . $$
Vậy $\mathbf{v}$ là một vectơ tiếp xúc. Việc đánh số lại các tọa độ không làm thay đổi lập luận, vì nó hoán vị các tọa độ của $\mathbf{v}$ và các cột của $D\mathbf{F}(\mathbf{a})$ theo cùng một cách.

Hạt nhân của một ma trận cỡ $m \times n$ có hạng $m$ có số chiều $n - m$, theo định lý hạng và số khuyết (@thm:rank-nullity-maps).
:::

::: lean prop:tangent-space-kernel
:::

Hạt nhân gồm các vectơ trực giao với mọi hàng của $D\mathbf{F}(\mathbf{a})$, tức là với các gradient $\nabla F_1(\mathbf{a}), \dots, \nabla F_m(\mathbf{a})$. Với một phương trình, $T_{\mathbf{a}}S$ là mặt phẳng trực giao với $\nabla F(\mathbf{a})$, như trong Chương 5 (@prop:chain-gradient-level-set). Tập $\mathbf{a} + T_{\mathbf{a}}S$ là mặt phẳng tiếp xúc, hoặc đường tiếp tuyến khi $n - m = 1$. Khi $S$ là đồ thị của một hàm hai biến, đây là mặt phẳng tiếp xúc của Chương 4 (@def:tangent-plane).

## Ví dụ

::: example ex:inv-ellipsoid (Một ellipsoid)
Cho $F(x, y, z) = x^2 + 2y^2 + 3z^2$. Gradient $(2x, 4y, 6z)$ của nó chỉ bằng không tại gốc tọa độ, nơi $F = 0$. Vậy mọi giá trị $c \ne 0$ đều là giá trị chính quy, và với $c > 0$ tập mức là một ellipsoid. Lấy $c = 6$ và $\mathbf{a} = (1, 1, 1)$. Khi đó $\nabla F(\mathbf{a}) = (2, 4, 6)$, và
$$ T_{\mathbf{a}}S = \{ \mathbf{v} : 2v_1 + 4v_2 + 6v_3 = 0 \} = \{ \mathbf{v} : v_1 + 2v_2 + 3v_3 = 0 \} . $$
Mặt phẳng tiếp xúc $\mathbf{a} + T_{\mathbf{a}}S$ là $x + 2y + 3z = 6$, như trong @fig:inv-level-surface. Vì $F_z(\mathbf{a}) = 6 \ne 0$, gần $\mathbf{a}$ ellipsoid là đồ thị $z = \varphi(x, y)$, ở đây $\varphi(x, y) = \sqrt{(6 - x^2 - 2y^2)/3}$, và
$$ \frac{\partial \varphi}{\partial x}(1, 1) = -\frac{F_x}{F_z} = -\frac13, \qquad \frac{\partial \varphi}{\partial y}(1, 1) = -\frac{F_y}{F_z} = -\frac23 . $$
Mặt phẳng tiếp xúc của đồ thị, $z = 1 - \tfrac13(x - 1) - \tfrac23(y - 1)$, là cùng mặt phẳng đó.
:::

::: figure fig:inv-level-surface {fig=n2-level-surface width=0.6}
Ellipsoid $x^2 + 2y^2 + 3z^2 = 6$, một tập mức của một giá trị chính quy. Tại $\mathbf{a} = (1, 1, 1)$, gradient $(2, 4, 6)$ pháp tuyến với mặt, và mặt phẳng tiếp xúc $x + 2y + 3z = 6$ tiếp xúc với nó.
:::

::: example ex:inv-lemniscate (Một hình số tám)
Cho $F(x, y) = (x^2 + y^2)^2 - 2(x^2 - y^2)$. Gradient của nó là
$$ \nabla F(x, y) = \big( 4x(x^2 + y^2 - 1), \ 4y(x^2 + y^2 + 1) \big) . $$
Thành phần thứ hai chỉ bằng không khi $y = 0$, và khi đó thành phần thứ nhất bằng không khi $x = 0$ và $x = \pm 1$. Vậy các điểm tới hạn là $(0, 0)$, với $F = 0$, và $(\pm 1, 0)$, với $F = -1$. Mọi giá trị $c$ khác $0$ và $-1$ đều chính quy. @fig:inv-figure-eight cho thấy các tập mức. Với $c = -0.6$ tập mức gồm hai đường oval, và với $c = 0.6$ nó là một đường cong đóng. Cả hai đều là đường cong trơn, có tiếp tuyến tại mỗi điểm.

Tập mức $F = 0$ là đường lemniscate Bernoulli, một hình số tám. Gần gốc tọa độ $F(x, y) = -2(x^2 - y^2) + (x^2 + y^2)^2$, và đường cong trông giống hai đường thẳng $y = \pm x$. Gần $(0, 0)$ nó không là đồ thị trên trục nào cả. Vận tốc của các đường cong trong nó đi qua gốc tọa độ gồm $(1, 1)$ và $(1, -1)$, nhưng không gồm tổng của chúng $(2, 0)$. Thật vậy, với một đường cong $\boldsymbol{\gamma}$ thuộc lớp $C^1$ trong lemniscate với $\boldsymbol{\gamma}(0) = \mathbf{0}$ và $\boldsymbol{\gamma}'(0) = \mathbf{v}$, chia $F(\boldsymbol{\gamma}(t)) = 0$ cho $t^2$ và cho $t \to 0$. Điều này cho $v_1^2 = v_2^2$. Vậy các vectơ tiếp xúc tại gốc tọa độ không tạo thành một không gian con. Tập mức $F = -1$ gồm hai điểm $(\pm 1, 0)$, hoàn toàn không phải là một đường cong.
:::

::: figure fig:inv-figure-eight {fig=n2-figure-eight width=0.75}
Các đường mức của $F(x, y) = (x^2 + y^2)^2 - 2(x^2 - y^2)$. Mức $0$ là lemniscate, tự cắt tại điểm tới hạn $(0, 0)$. Các mức chính quy $-0.6$ (hai đường oval quanh các điểm cực tiểu $(\pm 1, 0)$) và $0.6$ (một đường cong) là các đường cong trơn.
:::

::: example ex:inv-cone (Một mặt nón)
Tập mức $x^2 + y^2 - z^2 = 0$ là một mặt nón kép. Gradient $(2x, 2y, -2z)$ bằng không tại đỉnh $\mathbf{0}$, nên $0$ không phải là giá trị chính quy. Mỗi đường thẳng $t\mathbf{v}$ với $v_1^2 + v_2^2 = v_3^2$ nằm trong mặt nón, nên mỗi $\mathbf{v}$ như vậy là một vectơ tiếp xúc tại đỉnh. Các vectơ khác thì không: một đường cong thuộc lớp $C^1$ trong mặt nón với $\boldsymbol{\gamma}(0) = \mathbf{0}$ thỏa mãn $\gamma_1(t)^2 + \gamma_2(t)^2 = \gamma_3(t)^2$, và chia cho $t^2$ rồi cho $t \to 0$ ta được $v_1^2 + v_2^2 = v_3^2$. Vậy các vectơ tiếp xúc tại đỉnh tạo thành chính mặt nón, không phải là một không gian con. Tại mọi điểm khác của mặt nón, gradient khác không, và ở đó mặt nón là một mặt trơn.
:::

::: check chk:inv-level-sets
1. Tìm các giá trị tới hạn của $F(x, y) = x^3 - 3x - y^2$. Với những $c$ nào thì tập mức $F = c$ là một đường cong trơn tại mỗi điểm của nó?
2. Cho $\mathbf{F}(x, y, z) = (x^2 + y^2 - z^2, \ z)$. Chứng tỏ rằng $(0, \sqrt2)$ là một giá trị chính quy của $\mathbf{F}$, và tìm không gian tiếp xúc của tập mức $\mathbf{F} = (0, \sqrt2)$ tại $(1, 1, \sqrt2)$.
:::
