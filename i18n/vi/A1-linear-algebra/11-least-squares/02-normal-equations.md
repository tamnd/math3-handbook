---
title: Hệ phương trình chuẩn
source: content/A1-linear-algebra/11-least-squares/02-normal-equations.md
source_hash: "cc8aead1"
translator: agent
reviewed_by: ""
---

Trong @ex:lsq-opening, ta tìm phần dư nhờ một vectơ pháp tuyến của mặt phẳng $C(A)$. Với bốn điểm của @eq:lsq-four-points, không gian cột là một mặt phẳng trong $\mathbb{R}^4$, và phần bù trực giao của nó cũng là một mặt phẳng, nên không có một vectơ pháp tuyến duy nhất nào để dùng. Ta cần một cách làm dùng được cho mọi $A$. Phần dư phải trực giao với mọi cột của $A$, và các điều kiện này là $n$ phương trình tuyến tính đối với $\hat{\mathbf{x}}$.

## Các phương trình

Các cột của $A$ là các hàng của $A^{\mathsf T}$. Vậy với một vectơ $\mathbf{r}$ của $\mathbb{R}^m$, thành phần thứ $j$ của $A^{\mathsf T}\mathbf{r}$ là tích vô hướng $\mathbf{a}_j \cdot \mathbf{r}$ của cột $j$ với $\mathbf{r}$. Do đó $\mathbf{r}$ trực giao với mọi cột, và vì thế với toàn bộ $C(A)$, khi và chỉ khi $A^{\mathsf T}\mathbf{r} = \mathbf{0}$. Đây chính là đẳng thức $C(A)^{\perp} = N(A^{\mathsf T})$ của @prop:fundamental-orthogonality.

::: theorem thm:normal-equations (Hệ phương trình chuẩn)
Cho $A$ là ma trận cỡ $m \times n$ và $\mathbf{b}$ là một vectơ của $\mathbb{R}^m$. Một vectơ $\hat{\mathbf{x}}$ của $\mathbb{R}^n$ là nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ khi và chỉ khi
$$ A^{\mathsf T}A\,\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b} . $$ {#eq:lsq-normal-equations}
:::

::: proof
Theo @prop:lsq-projection, $\hat{\mathbf{x}}$ là nghiệm bình phương tối thiểu khi và chỉ khi $A\hat{\mathbf{x}}$ là hình chiếu trực giao $\mathbf{p}$ của $\mathbf{b}$ lên $C(A)$. Vectơ $A\hat{\mathbf{x}}$ luôn nằm trong $C(A)$. Vậy theo @def:orthogonal-projection và tính duy nhất của hình chiếu, $A\hat{\mathbf{x}} = \mathbf{p}$ khi và chỉ khi $\mathbf{b} - A\hat{\mathbf{x}}$ nằm trong $C(A)^{\perp}$. Theo nhận xét ở trên, điều này xảy ra khi và chỉ khi $A^{\mathsf T}(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$, tức là @eq:lsq-normal-equations.
:::

::: lean thm:normal-equations
:::

::: definition def:normal-equations (Hệ phương trình chuẩn)
Với ma trận $A$ cỡ $m \times n$ và vectơ $\mathbf{b}$ của $\mathbb{R}^m$, hệ $n \times n$ gồm các phương trình $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}\mathbf{b}$ được gọi là **hệ phương trình chuẩn** của $A\mathbf{x} = \mathbf{b}$.
:::

::: lean def:normal-equations
:::

Tên tiếng Anh “normal equations” nói rằng phần dư “normal”, tức là trực giao, với không gian cột. Các phương trình này đã xuất hiện trong @eq:orth-normal-equations như các phương trình cho các hệ số của một hình chiếu. Để có chúng từ $A\mathbf{x} = \mathbf{b}$, nhân bên trái cả hai vế với $A^{\mathsf T}$. Hệ mới là hệ vuông, và @thm:least-squares-unique dưới đây chứng minh rằng nó luôn có nghiệm, kể cả khi $A\mathbf{x} = \mathbf{b}$ không có nghiệm nào.

::: example ex:lsq-normal-opening (Lại ví dụ mở đầu)
Với $A$ có các cột $(1, 1, 0)$, $(0, 1, 1)$ và $\mathbf{b} = (1, 0, 0)$,
$$ A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
Hệ $2x_1 + x_2 = 1$, $x_1 + 2x_2 = 0$ cho $x_1 = -2x_2$, rồi $-3x_2 = 1$, nên $\hat{\mathbf{x}} = (\tfrac23, -\tfrac13)$, như trong @ex:lsq-opening. Phần dư $\mathbf{r} = (\tfrac13, -\tfrac13, \tfrac13)$ thỏa mãn $A^{\mathsf T}\mathbf{r} = (\tfrac13 - \tfrac13, -\tfrac13 + \tfrac13) = \mathbf{0}$.
:::

::: example ex:lsq-normal-line (Bốn điểm)
Với bốn điểm của @eq:lsq-four-points,
$$ A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 1 + 2 + 2 + 4 \\ 0 + 2 + 4 + 12 \end{bmatrix} = \begin{bmatrix} 9 \\ 18 \end{bmatrix} . $$
Các phần tử của $A^{\mathsf T}A$ là số điểm $4$, $\sum t_i = 6$ và $\sum t_i^2 = 14$. Lấy phương trình thứ hai $6c + 14d = 18$ trừ đi $\tfrac32$ lần phương trình thứ nhất $4c + 6d = 9$, ta được $5d = 4.5$. Vậy $d = 0.9$ và $c = (9 - 5.4)/4 = 0.9$, và đường thẳng tốt nhất là $y = 0.9 + 0.9t$. @sec:fitting vẽ đường thẳng này.
:::

Bạn cũng có thể tìm hệ phương trình chuẩn bằng giải tích. Tổng bình phương $E(\mathbf{x}) = \lVert \mathbf{b} - A\mathbf{x} \rVert^2$ là một đa thức bậc 2 theo $x_1, \dots, x_n$, và tại điểm nó đạt giá trị nhỏ nhất, mọi đạo hàm riêng bằng 0. Đạo hàm theo $x_j$ là $-2\,\mathbf{a}_j \cdot (\mathbf{b} - A\mathbf{x})$, nên các điều kiện lại là $A^{\mathsf T}(\mathbf{b} - A\mathbf{x}) = \mathbf{0}$. Giải tích cho thấy các điều kiện này là cần. Hình học của @thm:best-approximation cho thấy nhiều hơn: mỗi nghiệm cho giá trị nhỏ nhất, chứ không chỉ là một điểm dừng.

## Khi nào nghiệm là duy nhất

Hệ phương trình chuẩn có thể có nhiều nghiệm, như trong @ex:lsq-not-unique. Điều đó xảy ra hay không chỉ phụ thuộc vào các cột của $A$.

::: theorem thm:ata-invertible (Hạng của $A^{\mathsf T}A$)
Cho $A$ là ma trận cỡ $m \times n$. Khi đó $N(A^{\mathsf T}A) = N(A)$ và $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$. Ma trận $A^{\mathsf T}A$ cỡ $n \times n$ khả nghịch khi và chỉ khi các cột của $A$ độc lập tuyến tính.
:::

::: proof
Nếu $A\mathbf{x} = \mathbf{0}$ thì $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$. Nếu $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ thì
$$ 0 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x})^{\mathsf T}(A\mathbf{x}) = \lVert A\mathbf{x} \rVert^2 , $$
nên $A\mathbf{x} = \mathbf{0}$. Do đó $N(A^{\mathsf T}A) = N(A)$, như trong @prop:orth-gram-invertible. Cả hai ma trận đều có $n$ cột, nên theo @thm:rank-nullity, hạng của chúng đều bằng $n$ trừ đi cùng một số khuyết. Ma trận vuông $A^{\mathsf T}A$ khả nghịch khi và chỉ khi không gian null của nó là $\{\mathbf{0}\}$, tức là khi $N(A) = \{\mathbf{0}\}$, và theo @prop:independence-test, điều này nói rằng các cột của $A$ độc lập tuyến tính.
:::

::: lean thm:ata-invertible
:::

::: theorem thm:least-squares-unique (Tập các nghiệm bình phương tối thiểu)
Cho $A$ là ma trận cỡ $m \times n$ và $\mathbf{b}$ là một vectơ của $\mathbb{R}^m$. Hệ phương trình chuẩn luôn có nghiệm. Nếu $\hat{\mathbf{x}}$ là một nghiệm thì tập mọi nghiệm bình phương tối thiểu là $\hat{\mathbf{x}} + N(A)$. Nếu các cột của $A$ độc lập tuyến tính thì nghiệm bình phương tối thiểu là duy nhất:
$$ \hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}, \qquad A\hat{\mathbf{x}} = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b} = \mathbf{p} . $$
:::

::: proof
Theo @prop:lsq-projection, nghiệm bình phương tối thiểu tồn tại, và theo @thm:normal-equations, nó là nghiệm của hệ phương trình chuẩn. Giờ cho $\hat{\mathbf{x}}$ là một nghiệm. Một vectơ $\mathbf{x}$ là một nghiệm khác khi và chỉ khi $A^{\mathsf T}A(\mathbf{x} - \hat{\mathbf{x}}) = \mathbf{0}$, tức là khi $\mathbf{x} - \hat{\mathbf{x}}$ nằm trong $N(A^{\mathsf T}A) = N(A)$ theo @thm:ata-invertible. Nếu các cột độc lập tuyến tính thì $N(A) = \{\mathbf{0}\}$ và $A^{\mathsf T}A$ khả nghịch, từ đó có công thức. Đẳng thức cuối cùng là @eq:orth-projection-matrix.
:::

::: lean thm:least-squares-unique
:::

Ma trận $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ là ma trận chiếu của @prop:orth-projection-matrix. Định lý nói rằng giá trị khớp bình phương tối thiểu $A\hat{\mathbf{x}}$ là $P\mathbf{b}$, và phần dư là $(I - P)\mathbf{b}$.

::: example ex:lsq-normal-dependent (Các cột phụ thuộc tuyến tính)
Trong @ex:lsq-not-unique, các cột là $(1, 1)$, $(1, 1)$ và $\mathbf{b} = (1, 3)$. Hệ phương trình chuẩn là
$$ \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}\mathbf{x} = \begin{bmatrix} 4 \\ 4 \end{bmatrix} , $$
và các nghiệm của nó là $(2, 0) + s(-1, 1)$ với mọi $s$. Không gian null $N(A)$ là đường thẳng đi qua $(-1, 1)$, đúng như định lý nói. Trong các nghiệm này, nghiệm có độ dài nhỏ nhất là $(1, 1)$, vì nó trực giao với $(-1, 1)$. Chương 13 tìm nghiệm ngắn nhất này cho mọi $A$ bằng phân tích giá trị kỳ dị.
:::

::: example ex:lsq-through-origin (Một đường thẳng đi qua gốc tọa độ)
Khớp $y = d\,t$ với các điểm $(t_1, y_1), \dots, (t_m, y_m)$, trong đó không phải mọi $t_i$ đều bằng $0$. Ở đây $A$ chỉ có một cột $\mathbf{t} = (t_1, \dots, t_m)$, và hệ phương trình chuẩn là hệ $1 \times 1$ gồm phương trình $(\mathbf{t} \cdot \mathbf{t})\,d = \mathbf{t} \cdot \mathbf{y}$. Vậy
$$ \hat d = \frac{\mathbf{t} \cdot \mathbf{y}}{\mathbf{t} \cdot \mathbf{t}} = \frac{t_1 y_1 + \dots + t_m y_m}{t_1^2 + \dots + t_m^2} , $$
là hệ số của hình chiếu của $\mathbf{y}$ lên đường thẳng đi qua $\mathbf{t}$. Với bốn điểm của @eq:lsq-four-points, $\hat d = 18/14 = 9/7$.
:::

## Thể tích của hình hộp nhiều chiều

Ma trận $A^{\mathsf T}A$ chứa các tích vô hướng $\mathbf{a}_i \cdot \mathbf{a}_j$ của các cột, nên nó biết độ dài và góc của chúng. Nó cũng biết thể tích của hình hộp mà chúng căng nên. Ở Chương 7, $|\det A|$ đo thể tích căng bởi $n$ vectơ của $\mathbb{R}^n$ (@thm:det-volume). Với $n$ vectơ trong $\mathbb{R}^m$, $m > n$, không có ma trận vuông nào, nhưng $A^{\mathsf T}A$ là ma trận vuông.

Thể tích $n$ chiều của hình hộp nhiều chiều có các cạnh $\mathbf{a}_1, \dots, \mathbf{a}_n$ là đáy nhân chiều cao, lặp đi lặp lại. Thể tích 1 chiều của nó là độ dài $\lVert \mathbf{a}_1 \rVert$. Mỗi cạnh mới $\mathbf{a}_k$ nhân thể tích với chiều cao của nó, tức là độ dài của phần $\mathbf{v}_k$ của $\mathbf{a}_k$ trực giao với $\mathbf{a}_1, \dots, \mathbf{a}_{k-1}$. Trong quá trình Gram-Schmidt, các độ dài này là các phần tử đường chéo $r_{kk} = \lVert \mathbf{v}_k \rVert$ của $R$ (@thm:gram-schmidt). Vậy thể tích là $r_{11} r_{22} \cdots r_{nn}$.

::: proposition prop:lsq-gram-determinant (Thể tích từ $A^{\mathsf T}A$)
Cho $A$ là ma trận cỡ $m \times n$ có các cột độc lập tuyến tính $\mathbf{a}_1, \dots, \mathbf{a}_n$. Khi đó $\det(A^{\mathsf T}A) > 0$, và $\sqrt{\det(A^{\mathsf T}A)}$ là thể tích $n$ chiều $r_{11} \cdots r_{nn}$ của hình hộp nhiều chiều có các cạnh $\mathbf{a}_1, \dots, \mathbf{a}_n$. Khi $m = n$, nó bằng $|\det A|$.
:::

::: proof
Viết $A = QR$ như trong @thm:qr. Các cột của $Q$ trực chuẩn, nên $Q^{\mathsf T}Q = I$ và
$$ A^{\mathsf T}A = R^{\mathsf T}Q^{\mathsf T}QR = R^{\mathsf T}R . $$
Theo @thm:det-product và @prop:det-transpose, $\det(A^{\mathsf T}A) = (\det R)^2$. Ma trận $R$ là ma trận tam giác trên, nên $\det R = r_{11} \cdots r_{nn} > 0$. Khi $m = n$, $\det(A^{\mathsf T}A) = \det(A^{\mathsf T})\det A = (\det A)^2$.
:::

::: lean prop:lsq-gram-determinant
:::

Với hai vectơ, định thức bằng $\lVert \mathbf{a}_1 \rVert^2 \lVert \mathbf{a}_2 \rVert^2 - (\mathbf{a}_1 \cdot \mathbf{a}_2)^2 = \lVert \mathbf{a}_1 \rVert^2 \lVert \mathbf{a}_2 \rVert^2 \sin^2\theta$, bình phương của đáy $\lVert \mathbf{a}_1 \rVert$ nhân chiều cao $\lVert \mathbf{a}_2 \rVert \sin\theta$.

::: example ex:lsq-area (Diện tích trong mặt phẳng mở đầu)
Với các cột $(1, 1, 0)$ và $(0, 1, 1)$, $\det(A^{\mathsf T}A) = 2 \cdot 2 - 1 \cdot 1 = 3$. Vậy hình bình hành mà chúng căng nên có diện tích $\sqrt3$. Tích có hướng của Chương 1 cho cùng kết quả: $(1, 1, 0) \times (0, 1, 1) = (1, -1, 1)$ có độ dài $\sqrt3$. Tích có hướng chỉ dùng được trong $\mathbb{R}^3$, còn $\sqrt{\det(A^{\mathsf T}A)}$ dùng được trong mọi $\mathbb{R}^m$.
:::

::: pitfall pit:lsq-no-inverse
Đừng viết $(A^{\mathsf T}A)^{-1} = A^{-1}(A^{\mathsf T})^{-1}$ khi $A$ không vuông. Một ma trận không vuông không có nghịch đảo, và quy tắc $(BC)^{-1} = C^{-1}B^{-1}$ đòi hỏi các thừa số vuông và khả nghịch. Nếu vẫn áp dụng, bạn sẽ được $\hat{\mathbf{x}} = A^{-1}\mathbf{b}$, một biểu thức vô nghĩa. Khi $A$ vuông và khả nghịch, quy tắc đúng, và khi đó $\hat{\mathbf{x}} = A^{-1}\mathbf{b}$ là nghiệm thông thường với phần dư $\mathbf{0}$.
:::

::: pitfall pit:lsq-normal-accuracy
Hệ phương trình chuẩn đúng trong số học chính xác, nhưng một máy tính lập ma trận $A^{\mathsf T}A$ có thể mất một nửa số chữ số của nó. @sec:least-squares-qr cho thấy điều này xảy ra như thế nào và phân tích QR tránh nó ra sao.
:::

::: check chk:normal-equations
1. Viết hệ phương trình chuẩn của $x_1 = 1$, $x_2 = 1$, $x_1 + x_2 = 0$, và giải nó.
2. Chứng minh rằng $A^{\mathsf T}A$ đối xứng với mọi ma trận $A$.
3. Một ma trận $A$ cỡ $5 \times 3$ có hạng 2. Tập các nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ có số chiều bằng bao nhiêu?
4. Tìm diện tích của hình bình hành trong $\mathbb{R}^4$ có các cạnh $(1, 1, 1, 1)$ và $(1, 0, 0, 1)$.
:::
