---
title: Dạng toàn phương
source: content/N2-multivariable-calculus/07-extrema/02-ext-quadratic.md
source_hash: "49a8f351"
translator: agent
reviewed_by: ""
---

Gần một điểm tới hạn $\mathbf{a}$, công thức Taylor cấp hai (@thm:taylor-second-order-rn) cho
$$ f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \tfrac12 \, \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \, \mathbf{h} + o(\lVert \mathbf{h} \rVert^2) , $$ {#eq:ext-taylor-critical}
vì số hạng tuyến tính $\nabla f(\mathbf{a}) \cdot \mathbf{h}$ bằng không. Vậy với $\mathbf{h}$ nhỏ, dấu của $f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a})$ trước hết phụ thuộc vào dấu của dạng toàn phương $\mathbf{h}^{\mathsf T} H \mathbf{h}$. Mục này nhắc lại từ A1 cách tìm dấu của một dạng toàn phương, và bổ sung một sự kiện từ giải tích.

## Bốn loại

Một ma trận đối xứng $A$ cỡ $n \times n$ cho dạng toàn phương $Q(\mathbf{h}) = \mathbf{h}^{\mathsf T} A \mathbf{h}$ (@def:quadratic-form). A1 gọi $A$ là xác định dương khi $Q(\mathbf{h}) > 0$ với mọi $\mathbf{h} \ne \mathbf{0}$ (@def:positive-definite), và nửa xác định dương khi $Q(\mathbf{h}) \ge 0$ với mọi $\mathbf{h}$ (@def:positive-semidefinite). Ma trận là xác định âm hay nửa xác định âm khi $-A$ là xác định dương hay nửa xác định dương. Ma trận là không xác định dấu khi $Q$ nhận cả giá trị dương lẫn giá trị âm.

A1 cho một số tiêu chuẩn (@thm:positive-definite-tests). Một ma trận đối xứng là xác định dương khi và chỉ khi mọi trị riêng của nó đều dương, và khi và chỉ khi mọi định thức con chính góc $\det A_1, \dots, \det A_n$ đều dương. Ở đây $A_k$ là khối $k \times k$ ở góc trên bên trái của $A$. Theo định lý phổ (@thm:spectral-real), $A$ có một cơ sở trực chuẩn gồm các vectơ riêng $\mathbf{q}_1, \dots, \mathbf{q}_n$ với các trị riêng thực $\lambda_1, \dots, \lambda_n$. Nếu $\mathbf{h} = c_1 \mathbf{q}_1 + \dots + c_n \mathbf{q}_n$, thì
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} = \lambda_1 c_1^2 + \dots + \lambda_n c_n^2 . $$ {#eq:ext-form-eigen}
Vậy dấu của các trị riêng cho biết loại của $A$. Ma trận là xác định dương khi mọi $\lambda_i > 0$, xác định âm khi mọi $\lambda_i < 0$, và không xác định dấu khi có một $\lambda_i > 0$ và một $\lambda_j < 0$. Ma trận là nửa xác định nhưng không xác định dương, cũng không xác định âm, khi các $\lambda_i$ cùng một dấu và có một $\lambda_i = 0$. Với một ma trận xác định âm, các định thức con chính góc đổi dấu luân phiên, bắt đầu với $\det A_1 < 0$ (@pit:sym-minors-negative).

## Một chặn đều

Với một biến, $f''(a) > 0$ là một số dương. Trong $\mathbb{R}^n$, dạng toàn phương dương theo mỗi hướng, và ta cần một chặn đúng cho mọi hướng cùng một lúc. Tính compact cho ta chặn đó.

::: lemma lem:ext-definite-bound (Một dạng xác định dương bị chặn dưới)
Cho $A$ là một ma trận đối xứng xác định dương cỡ $n \times n$. Khi đó có một $m > 0$ sao cho
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} \ge m \lVert \mathbf{h} \rVert^2 \qquad \text{với mọi } \mathbf{h} \in \mathbb{R}^n . $$
Số $m$ lớn nhất như vậy là trị riêng nhỏ nhất của $A$.
:::

::: proof
Mặt cầu đơn vị $S = \{\mathbf{u} : \lVert \mathbf{u} \rVert = 1\}$ đóng và bị chặn, nên nó compact theo @thm:heine-borel. Hàm $Q(\mathbf{u}) = \mathbf{u}^{\mathsf T} A \mathbf{u}$ là một đa thức theo các tọa độ, nên nó liên tục. Theo @thm:extreme-value-rn, nó đạt một giá trị nhỏ nhất $m = Q(\mathbf{u}_0)$ trên $S$. Vì $\mathbf{u}_0 \ne \mathbf{0}$, ta có $m > 0$. Với $\mathbf{h} \ne \mathbf{0}$, viết $\mathbf{h} = \lVert \mathbf{h} \rVert \mathbf{u}$ với $\mathbf{u} \in S$. Khi đó $Q(\mathbf{h}) = \lVert \mathbf{h} \rVert^2 Q(\mathbf{u}) \ge m \lVert \mathbf{h} \rVert^2$, và với $\mathbf{h} = \mathbf{0}$ cả hai vế đều bằng 0.

Với khẳng định cuối, dùng @eq:ext-form-eigen. Vì $\lVert \mathbf{h} \rVert^2 = c_1^2 + \dots + c_n^2$, dạng toàn phương không nhỏ hơn $\lambda_{\min} \lVert \mathbf{h} \rVert^2$, với dấu bằng tại một vectơ riêng ứng với $\lambda_{\min}$. Vậy không có $m$ nào lớn hơn thỏa mãn.
:::

## Ma trận cỡ hai nhân hai

Với hai biến, loại của một ma trận đối xứng suy ra từ định thức của nó và một phần tử. Viết
$$ A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}, \qquad Q(h, k) = ah^2 + 2bhk + ck^2, \qquad D = \det A = ac - b^2 . $$

::: proposition prop:ext-two-by-two-forms (Loại của một ma trận đối xứng cỡ 2 nhân 2)
1. Nếu $D > 0$ và $a > 0$, thì $A$ xác định dương.
2. Nếu $D > 0$ và $a < 0$, thì $A$ xác định âm.
3. Nếu $D < 0$, thì $A$ không xác định dấu.
4. Nếu $D = 0$, thì $A$ nửa xác định nhưng không xác định dương, cũng không xác định âm.
:::

::: proof
Với $a \ne 0$ ta bổ sung thành bình phương:
$$ a \, Q(h, k) = a^2 h^2 + 2abhk + ack^2 = (ah + bk)^2 + D k^2 . $$ {#eq:ext-complete-square}
Giả sử $D > 0$. Khi đó $ac > b^2 \ge 0$, nên $a \ne 0$. Với $(h, k) \ne (0, 0)$, vế phải của @eq:ext-complete-square dương: nếu $k \ne 0$, thì $Dk^2 > 0$, và nếu $k = 0$, thì $h \ne 0$ và $(ah)^2 > 0$. Vậy $Q(h, k)$ cùng dấu với $a$. Điều này cho phần 1 và phần 2.

Giả sử $D < 0$. Nếu $a \ne 0$, thì $a Q(1, 0) = a^2 > 0$ và $a Q(-b, a) = 0 + D a^2 < 0$, nên $Q$ nhận cả hai dấu. Nếu $a = 0$, thì $D = -b^2 < 0$ cho $b \ne 0$, và $Q(h, 1) = 2bh + c$ nhận cả hai dấu khi $h$ chạy trên $\mathbb{R}$.

Giả sử $D = 0$. Nếu $a \ne 0$, thì $aQ(h, k) = (ah + bk)^2 \ge 0$, nên $Q$ cùng dấu với $a$ hoặc bằng 0, và $Q(-b, a) = 0$. Nếu $a = 0$, thì $b = 0$, nên $Q = ck^2$, dạng này có một dấu và bằng 0 tại $(1, 0)$.
:::

::: lean prop:ext-two-by-two-forms
:::

Các trị riêng cho cùng kết quả. Theo @thm:trace-det-eigenvalues, hai trị riêng của $A$ có tích là $D$ và tổng là $a + c$, tức là vết. Nếu $D > 0$, chúng cùng dấu, đó là dấu của vết, và cũng là dấu của $a$. Nếu $D < 0$, chúng trái dấu.

::: example ex:ext-three-forms (Ba dạng toàn phương và các đường mức của chúng)
Dạng $x^2 + xy + y^2$ có ma trận với $a = c = 1$ và $b = \tfrac12$, nên $D = \tfrac34 > 0$ và $a > 0$. Dạng này xác định dương, và các đường mức của nó là các elip. Dạng $x^2 + 3xy + y^2$ có $b = \tfrac32$ và $D = 1 - \tfrac94 = -\tfrac54 < 0$. Dạng này không xác định dấu, và các đường mức của nó là các hypebol. Dạng $(x + y)^2 = x^2 + 2xy + y^2$ có $D = 1 - 1 = 0$. Dạng này nửa xác định dương, nó bằng không trên đường thẳng $x + y = 0$, và các đường mức của nó là các cặp đường thẳng song song. @fig:ext-contour-classification cho thấy ba hình ảnh đó.
:::

::: figure fig:ext-contour-classification {fig=n2-contour-classification width=0.95}
Các đường mức của ba dạng toàn phương. (a) Dạng xác định dương $x^2 + xy + y^2$: các elip bao quanh gốc tọa độ. (b) Dạng không xác định dấu $x^2 + 3xy + y^2$: các hypebol, với mức 0 gồm hai đường thẳng qua gốc tọa độ. (c) Dạng nửa xác định $(x + y)^2$: các đường thẳng song song, với mức 0 nằm trên đường thẳng $x + y = 0$.
:::

::: example ex:ext-three-by-three (Một ma trận xác định âm cỡ 3 nhân 3)
Cho
$$ A = \begin{bmatrix} -2 & 1 & 0 \\ 1 & -2 & 1 \\ 0 & 1 & -2 \end{bmatrix} . $$
Các định thức con chính góc của nó là $\det A_1 = -2$, $\det A_2 = 4 - 1 = 3$ và $\det A = -2(4 - 1) - 1(-2 - 0) = -4$. Các dấu là $-, +, -$, nên $-A$ có các định thức con chính $2, 3, 4$ và xác định dương. Vậy $A$ xác định âm. Dạng toàn phương là
$$ \mathbf{h}^{\mathsf T} A \mathbf{h} = -2h_1^2 - 2h_2^2 - 2h_3^2 + 2h_1h_2 + 2h_2h_3 = -h_1^2 - (h_1 - h_2)^2 - (h_2 - h_3)^2 - h_3^2 , $$
và biểu thức cuối âm trừ khi $\mathbf{h} = \mathbf{0}$.
:::

::: check chk:ext-quadratic
Tìm loại của mỗi ma trận.

1. $\begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix}$
2. $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$
3. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$
:::
