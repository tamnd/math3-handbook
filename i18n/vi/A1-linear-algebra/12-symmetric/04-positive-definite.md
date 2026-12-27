---
title: Ma trận xác định dương
source: content/A1-linear-algebra/12-symmetric/04-positive-definite.md
source_hash: "81d3221a"
translator: agent
reviewed_by: ""
---

Cái bát trong @fig:quadratic-surfaces đi lên theo mọi hướng từ điểm thấp nhất của nó tại $\mathbf{0}$. Năng lượng của nó dương tại mọi điểm khác $\mathbf{0}$. Những ma trận như vậy xuất hiện mỗi khi một bài toán đòi tìm cực tiểu.

::: definition def:positive-definite (Ma trận xác định dương)
Ma trận đối xứng $A$ là **xác định dương** khi $\mathbf{x}^{\mathsf T}A\mathbf{x} > 0$ với mọi vectơ $\mathbf{x} \neq \mathbf{0}$.
:::

::: lean def:positive-definite
:::

::: definition def:positive-semidefinite (Ma trận nửa xác định dương)
Ma trận đối xứng $A$ là **nửa xác định dương** khi $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge 0$ với mọi vectơ $\mathbf{x}$.
:::

::: lean def:positive-semidefinite
:::

Các thuật ngữ xác định âm và nửa xác định âm có nghĩa tương tự với các bất đẳng thức đổi chiều, tức là $-A$ xác định dương hay nửa xác định dương. Một ma trận đối xứng có năng lượng nhận cả hai dấu là [không xác định dấu]{.idx}. Chẳng hạn, $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ xác định dương: $2x^2 + 2xy + 2y^2 = x^2 + y^2 + (x + y)^2$ dương trừ khi $x = y = 0$. Ma trận $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ nửa xác định dương nhưng không xác định dương, vì $(x + y)^2$ bằng 0 tại $(1, -1)$. Ma trận $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ không xác định dấu: năng lượng của nó bằng 6 tại $(1, 1)$ và bằng $-2$ tại $(1, -1)$. Các phần tử dương không làm cho một ma trận xác định dương.

## Năm tiêu chuẩn

Định nghĩa đòi hỏi xét vô số vectơ $\mathbf{x}$. Định lý sau thay nó bằng các tiêu chuẩn chỉ cần một khối lượng tính toán hữu hạn. Với ma trận $A$ cỡ $n$, gọi $A_k$ là góc trên bên trái cỡ $k \times k$ của nó, tức là ma trận tạo bởi $k$ hàng đầu và chừng ấy cột đầu. Các định thức $\det A_1, \dots, \det A_n$ là các [định thức con chính góc]{.idx} của $A$.

::: theorem thm:positive-definite-tests (Các tiêu chuẩn của ma trận xác định dương)
Với một ma trận đối xứng thực $A$ cỡ $n \times n$, các khẳng định sau tương đương.

1. Năng lượng: $\mathbf{x}^{\mathsf T}A\mathbf{x} > 0$ với mọi $\mathbf{x} \neq \mathbf{0}$.
2. Trị riêng: mọi trị riêng của $A$ đều dương.
3. Phân tích: $A = R^{\mathsf T}R$ với một ma trận $R$ nào đó, có thể là ma trận chữ nhật, có các cột độc lập tuyến tính.
4. Định thức con: $\det A_k > 0$ với $k = 1, \dots, n$.
5. Phần tử trụ: phép khử không đổi chỗ hàng đi đến $n$ phần tử trụ, và mọi phần tử trụ đều dương.
:::

::: proof
Ta chứng minh $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, rồi $1 \Rightarrow 4 \Rightarrow 5 \Rightarrow 1$.

$1 \Rightarrow 2$. Cho $A\mathbf{q} = \lambda\mathbf{q}$ với $\mathbf{q}$ là một vectơ đơn vị thực (@thm:symmetric-real-eigenvalues). Khi đó $0 < \mathbf{q}^{\mathsf T}A\mathbf{q} = \lambda\, \mathbf{q}^{\mathsf T}\mathbf{q} = \lambda$.

$2 \Rightarrow 3$. Cho $A = Q\Lambda Q^{\mathsf T}$, và gọi $\sqrt\Lambda$ là ma trận đường chéo có các phần tử $\sqrt{\lambda_k}$, các căn này tồn tại vì $\lambda_k > 0$. Đặt $R = \sqrt\Lambda\, Q^{\mathsf T}$. Khi đó $R^{\mathsf T}R = Q\sqrt\Lambda\sqrt\Lambda Q^{\mathsf T} = A$. Ma trận $R$ là tích của hai ma trận khả nghịch, nên các cột của nó độc lập tuyến tính.

$3 \Rightarrow 1$. Theo @eq:transpose-dot, $\mathbf{x}^{\mathsf T}R^{\mathsf T}R\mathbf{x} = (R\mathbf{x}) \cdot (R\mathbf{x}) = \|R\mathbf{x}\|^2$. Với $\mathbf{x} \neq \mathbf{0}$, vectơ $R\mathbf{x}$ là một tổ hợp của các cột độc lập tuyến tính của $R$ với các hệ số không đồng thời bằng không, nên $R\mathbf{x} \neq \mathbf{0}$ và $\|R\mathbf{x}\|^2 > 0$.

$1 \Rightarrow 4$. Cho $\mathbf{z} \in \mathbb{R}^k$ khác không, và gọi $\mathbf{x} \in \mathbb{R}^n$ là vectơ gồm $\mathbf{z}$ tiếp theo là $n - k$ số không. Khi đó $\mathbf{z}^{\mathsf T}A_k\mathbf{z} = \mathbf{x}^{\mathsf T}A\mathbf{x} > 0$. Vậy $A_k$ thỏa mãn tiêu chuẩn 1, do đó thỏa mãn tiêu chuẩn 2: các trị riêng của nó dương. Với phân tích phổ riêng của nó $A_k = Q\Lambda Q^{\mathsf T}$, quy tắc tích cho $\det A_k = \det\Lambda$, tích các trị riêng của $A_k$, và tích này dương.

$4 \Rightarrow 5$. Giả sử phép khử không đổi chỗ hàng đã tìm được các phần tử trụ $d_1, \dots, d_{k-1}$, tất cả đều khác không. Các bước này chỉ cộng bội của các hàng $1, \dots, k - 1$ vào các hàng phía dưới, nên phần nằm trên $k$ hàng đầu và chừng ấy cột đầu của ma trận hiện tại chính là kết quả của cùng các bước đó áp dụng cho $A_k$. Góc cỡ $k \times k$ đó là ma trận tam giác trên với đường chéo $d_1, \dots, d_k$, và việc cộng bội của các hàng không làm thay đổi định thức (@thm:det-elimination). Vậy $\det A_k = d_1d_2\cdots d_k$, và
$$ d_k = \frac{\det A_k}{\det A_{k-1}} , $$ {#eq:pivot-minors}
với $\det A_0 = 1$. Nếu mọi $\det A_k > 0$ thì mỗi $d_k$ đều dương, và quy nạp theo $k$ cho thấy phép khử không bao giờ cần đổi chỗ hàng.

$5 \Rightarrow 1$. Phép khử không đổi chỗ hàng cho $A = LU$ với $L$ tam giác dưới có các số 1 trên đường chéo và $U$ tam giác trên có các phần tử trụ $d_k$ trên đường chéo (@thm:lu). Gọi $D$ là ma trận đường chéo của các phần tử trụ và viết $U = DM$, trong đó $M$ tam giác trên có các số 1 trên đường chéo. Khi đó $A = LDM$ và, vì $A = A^{\mathsf T}$, ta cũng có $A = M^{\mathsf T}DL^{\mathsf T}$. Từ $LDM = M^{\mathsf T}DL^{\mathsf T}$ ta được $(M^{\mathsf T})^{-1}LD = DL^{\mathsf T}M^{-1}$. Vế trái là ma trận tam giác dưới và vế phải là ma trận tam giác trên, nên cả hai đều là ma trận đường chéo. Đường chéo của vế trái là $D$, nên $(M^{\mathsf T})^{-1}LD = D$, và từ đó $L = M^{\mathsf T}$ vì $D$ khả nghịch. Vậy
$$ A = LDL^{\mathsf T} , \qquad \mathbf{x}^{\mathsf T}A\mathbf{x} = (L^{\mathsf T}\mathbf{x})^{\mathsf T}D(L^{\mathsf T}\mathbf{x}) = \sum_{k=1}^n d_k\, (L^{\mathsf T}\mathbf{x})_k^2 . $$ {#eq:ldlt}
Với $\mathbf{x} \neq \mathbf{0}$, vectơ $L^{\mathsf T}\mathbf{x}$ khác không vì $L^{\mathsf T}$ khả nghịch, và mọi $d_k > 0$. Vậy tổng này dương.
:::

::: lean thm:positive-definite-tests
:::

Phân tích @eq:ldlt đáng ghi nhớ. Với một ma trận đối xứng không cần đổi chỗ hàng, các hệ số nhân của phép khử đã cho sẵn thừa số trên: $U = DL^{\mathsf T}$. Công thức @eq:ldlt cũng viết năng lượng thành một tổng các bình phương với các phần tử trụ làm hệ số, và đó chính là điều mà phép [tách bình phương]{.idx} làm bằng tay. Chẳng hạn, $2x^2 + 2xy + 2y^2 = 2(x + \tfrac12 y)^2 + \tfrac32 y^2$ có các phần tử trụ 2 và $\tfrac32$ và hệ số nhân $\tfrac12$.

::: example ex:sym-second-difference (Ma trận sai phân cấp hai)
Ma trận $K = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ của @eq:det-second-difference thỏa mãn cả năm tiêu chuẩn.

1. Năng lượng: $\mathbf{x}^{\mathsf T}K\mathbf{x} = 2x_1^2 + 2x_2^2 + 2x_3^2 - 2x_1x_2 - 2x_2x_3 = x_1^2 + (x_2 - x_1)^2 + (x_3 - x_2)^2 + x_3^2$. Biểu thức này bằng 0 chỉ khi $x_1 = 0$, $x_2 = x_1$, $x_3 = x_2$, tức là khi $\mathbf{x} = \mathbf{0}$.
2. Trị riêng: $2 - \sqrt2$, $2$ và $2 + \sqrt2$, với các vectơ riêng $(1, \sqrt2, 1)$, $(1, 0, -1)$ và $(1, -\sqrt2, 1)$.
3. Phân tích: tổng các bình phương trong tiêu chuẩn 1 bằng $\|R\mathbf{x}\|^2$, với $R$ là ma trận sai phân cỡ $4 \times 3$ có các hàng $(1, 0, 0)$, $(-1, 1, 0)$, $(0, -1, 1)$ và $(0, 0, -1)$. Các cột của nó độc lập tuyến tính, và $R^{\mathsf T}R = K$.
4. Định thức con: $\det K_1 = 2$, $\det K_2 = 3$, $\det K_3 = 4$.
5. Phần tử trụ: $2$, $\tfrac32$, $\tfrac43$, chính là các thương $\tfrac21$, $\tfrac32$, $\tfrac43$ của @eq:pivot-minors.
:::

Nên dùng tiêu chuẩn nào? Với một ma trận $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ cỡ $2 \times 2$, tiêu chuẩn định thức con nhanh nhất: $a > 0$ và $ac - b^2 > 0$. Với ma trận lớn, tiêu chuẩn 5 dưới dạng phân tích Cholesky của @sec:cholesky là phương pháp mà các chương trình dùng, với chi phí khoảng $n^3/3$ phép toán. Tiêu chuẩn 3 dành cho chứng minh: một ma trận có dạng $R^{\mathsf T}R$, chẳng hạn ma trận $A^{\mathsf T}A$ của @ex:gram, là nửa xác định dương, và xác định dương khi các cột của $R$ độc lập tuyến tính (@exr:sym-ata). Tiêu chuẩn 1 là định nghĩa, và nó hữu ích để chứng minh rằng tổng của các ma trận xác định dương là xác định dương (@exr:sym-sum-pd).

Với một ma trận nửa xác định, các tiêu chuẩn 1, 2 và 3 vẫn đúng khi thay “$> 0$” bằng “$\ge 0$” và cho phép $R$ bất kỳ trong tiêu chuẩn 3, với cùng các chứng minh. Tiêu chuẩn 4 không chuyển sang được: ma trận $\begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ có các định thức con chính góc là 0 và 0, nhưng năng lượng $-y^2$ của nó âm. @exr:sym-sylvester-semidefinite đưa ra tiêu chuẩn đúng.

::: pitfall pit:sym-minors-negative
Với một ma trận xác định âm, các định thức con chính góc không phải đều âm. Chúng đổi dấu xen kẽ: $\det A_k$ có dấu của $(-1)^k$, vì $\det(-B_k) = (-1)^k\det B_k$ với ma trận xác định dương $B = -A$. Chẳng hạn, ma trận $-I$ cỡ 2 có các định thức con $-1$ và $1$.
:::

## Cái bát

Một ma trận xác định dương cho một bài toán cực tiểu có đúng một nghiệm. Cho $A$ xác định dương, và đặt
$$ f(\mathbf{x}) = \tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x} . $$
Khi đó $A$ khả nghịch (các trị riêng của nó khác không), và với $\mathbf{x}^* = A^{-1}\mathbf{b}$, một phép tính ngắn dùng $A^{\mathsf T} = A$ cho
$$ f(\mathbf{x}) - f(\mathbf{x}^*) = \tfrac12(\mathbf{x} - \mathbf{x}^*)^{\mathsf T}A(\mathbf{x} - \mathbf{x}^*) . $$
Vế phải dương trừ khi $\mathbf{x} = \mathbf{x}^*$. Vậy nghiệm của $A\mathbf{x} = \mathbf{b}$ là điểm thấp nhất của một cái bát, và các đường mức của $f$ là các elip của @cor:principal-axes được tịnh tiến tới tâm $\mathbf{x}^*$. Với một hàm số nhiều biến, ma trận các đạo hàm cấp hai tại một điểm mà các đạo hàm cấp một triệt tiêu đóng vai trò của $A$. Khi ma trận này xác định dương, điểm đó là một cực tiểu địa phương. Đây là tiêu chuẩn đạo hàm cấp hai của giải tích nhiều biến.

Hình dạng của cái bát có ý nghĩa khi một chương trình tìm điểm thấp nhất của nó từng bước một. [Phương pháp giảm nhanh nhất]{.idx} đi từ $\mathbf{x}$ theo hướng mà $f$ giảm nhanh nhất, tức là hướng của $\mathbf{b} - A\mathbf{x}$, cho đến khi $f$ thôi giảm. Mỗi bước kết thúc tại nơi đường thẳng tiếp xúc với một đường mức, nên bước tiếp theo vuông góc với bước này. @fig:energy-bowl cho thấy kết quả. Khi $\lambda_{\max}/\lambda_{\min}$ gần 1, các đường mức gần như là đường tròn và vài bước là đến đáy. Khi tỉ số này lớn, cái bát là một thung lũng dài và các bước đi zíc zắc qua lại trong đó. Chương 13 đặt tên cho tỉ số này: số điều kiện.

::: figure fig:energy-bowl {fig=a1-energy-bowl width=0.95}
Phương pháp giảm nhanh nhất cho $f(\mathbf{x}) = \tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x}$ xuất phát từ $(10, 1)$, cùng các đường mức đi qua những điểm đầu tiên. (a) $A = \operatorname{diag}(1, 2)$: sau 4 bước, $f$ giảm xuống dưới $10^{-6}$ lần giá trị ban đầu. (b) $A = \operatorname{diag}(1, 10)$: các bước đi zíc zắc xuống một thung lũng dài và cần 35 bước.
:::

::: check chk:sym-tests
1. Với những số $b$ nào thì $\begin{bmatrix} 4 & b \\ b & 9 \end{bmatrix}$ xác định dương?
2. Tìm các phần tử trụ của $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 3 \\ 0 & 3 & 10 \end{bmatrix}$ và xác định xem nó có xác định dương không. Viết năng lượng của nó thành một tổng các bình phương.
3. Ma trận $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ xác định dương, nửa xác định dương hay không xác định dấu? Cho một vectơ có năng lượng bằng 0.
:::
