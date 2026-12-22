---
title: "Các phép nhân không kết hợp"
source: content/A9-lie-algebras/01-lie-algebras/01-lalg-opening.md
source_hash: "ad8e2e74"
translator: agent
reviewed_by: ""
---

## Tích có hướng

Tích có hướng của @def:cross-product biến hai vectơ của $\mathbb{R}^3$ thành một vectơ thứ ba. Theo @prop:cross-rules nó song tuyến tính và phản giao hoán: $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$, và nói riêng $\mathbf{u} \times \mathbf{u} = \mathbf{0}$. Trên cơ sở chính tắc nó cho
$$ \mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3, \qquad \mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1, \qquad \mathbf{e}_3 \times \mathbf{e}_1 = \mathbf{e}_2 . $$ {#eq:lalg-cross-basis}

Nhưng $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = -\mathbf{e}_2$, trong khi $(\mathbf{e}_1 \times \mathbf{e}_1) \times \mathbf{e}_2 = \mathbf{0}$. Vậy phép nhân này không kết hợp.

Một quy tắc yếu hơn thì đúng. A1 chứng minh $\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{u} \cdot \mathbf{w})\mathbf{v} - (\mathbf{u} \cdot \mathbf{v})\mathbf{w}$ trong @exr:double-cross. Hãy viết nó ba lần, với các chữ dịch theo vòng, rồi cộng lại. Sáu số hạng ở vế phải triệt tiêu từng cặp, vì tích vô hướng là đối xứng. Vậy
$$ \mathbf{u} \times (\mathbf{v} \times \mathbf{w}) + \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) = \mathbf{0} . $$ {#eq:lalg-cross-jacobi}

Đây là đồng nhất thức Jacobi.

## Hoán tử của hai ma trận

Với các ma trận $n \times n$ $X$ và $Y$ trên một trường, đặt $[X, Y] = XY - YX$. Phép nhân này song tuyến tính, với $[X, X] = 0$ và $[Y, X] = -[X, Y]$. Đồng nhất thức Jacobi cũng đúng. Hãy khai triển $[X, [Y, Z]] = XYZ - XZY - YZX + ZYX$ và hai phép dịch vòng của nó: mỗi từ trong sáu từ theo $X$, $Y$, $Z$ xuất hiện một lần với mỗi dấu, nên tổng bằng $0$. Phép nhân này cũng không kết hợp. Lấy
$$ e = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}, \qquad h = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} . $$ {#eq:lalg-efh}
Khi đó $[e, f] = h$ và $[e, h] = -2e$. Vậy $[e, [e, f]] = -2e$, trong khi $[[e, e], f] = 0$. Các ma trận $e$, $h$, $f$ sinh ra không gian các ma trận có vết $0$.

## Các phép quay nhỏ

Cho
$$ L_1 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{bmatrix}, \qquad L_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \qquad L_3 = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix} . $$ {#eq:lalg-l-matrices}
Trên mặt phẳng của tọa độ thứ hai và thứ ba, $L_1$ tác động như ma trận $J$ của @ex:dyn-exp-examples, và nó triệt tiêu $\mathbf{e}_1$. Vậy hàm mũ ma trận (@def:matrix-exponential) $e^{tL_1}$ là phép quay góc $t$ quanh trục $x$. Tương tự $e^{tL_2}$ và $e^{tL_3}$ quay quanh trục $y$ và trục $z$. Nhân ra ta được $L_1 L_2 = E_{21}$ và $L_2 L_1 = E_{12}$, trong đó $E_{ij}$ là đơn vị ma trận có $1$ ở vị trí $(i, j)$. Vậy $[L_1, L_2] = E_{21} - E_{12} = L_3$, và tương tự $[L_2, L_3] = L_1$ và $[L_3, L_1] = L_2$. Đây là các quy tắc @eq:lalg-cross-basis của tích có hướng, với $L_i$ ở chỗ của $\mathbf{e}_i$.

Bây giờ hãy so sánh hai thứ tự của hai phép quay nhỏ. Nhân các chuỗi của $e^{tX}$ và $e^{tY}$ và giữ các số hạng đến $t^2$:
$$ e^{tX} e^{tY} = I + t(X + Y) + t^2 \left( \tfrac12 X^2 + XY + \tfrac12 Y^2 \right) + t^3 (\dots) . $$
Tích $e^{tY} e^{tX}$ có cùng các số hạng, với $YX$ ở chỗ của $XY$. Vậy hiệu là $t^2 [X, Y]$ cộng với các số hạng cấp $t^3$. Với $X = L_1$ và $Y = L_2$ số hạng đầu là $t^2 L_3$, bước đầu tiên của một phép quay quanh trục $z$, như @fig:lalg-opening cho thấy. Mục 1.8 kiểm soát các số hạng cấp $t^3$ (@prop:lalg-group-commutator).

## Câu hỏi của cuốn sách này

Ba phép nhân đã cho thấy cùng hai quy tắc. Mục 1.2 lấy chúng làm tiên đề. Những không gian ma trận nào đóng với móc? Trong số đó, những không gian nào không cắt được thành các không gian nhỏ hơn, và các không gian còn lại tách ra thế nào? Chương 9 trả lời trên $\mathbb{C}$. Chương ấy liệt kê các đại số Lie đơn hữu hạn chiều, và các đại số cổ điển lấp đầy bốn họ vô hạn của danh sách.

::: check chk:lalg-opening
1. Tính $\mathbf{e}_2 \times (\mathbf{e}_2 \times \mathbf{e}_3)$ và $(\mathbf{e}_2 \times \mathbf{e}_2) \times \mathbf{e}_3$.
2. Với các ma trận của @eq:lalg-efh, tính $[h, f]$.
3. Tích $XY + YX$ của hai ma trận vuông có phản giao hoán không?
:::
