---
title: Ma trận khối
source: content/A17-matrix-analysis/07-psd-matrices/02-psdm-blocks.md
source_hash: "5276c5eb"
translator: agent
reviewed_by: ""
---

Chia một ma trận Hermite thành các khối,
$$ M = \begin{pmatrix} A & B \\ B^* & C \end{pmatrix} , \qquad A \in H_p , \quad C \in H_q , \quad B \in M_{p, q} . $$ {#eq:psdm-block}
Khi nào $M$ là nửa xác định dương? Theo @lem:psdm-basics, các khối góc $A$ và $C$ phải nửa xác định dương, nhưng điều này chưa đủ: khối $B$ phải nhỏ so với $A$ và $C$. Mục này làm cho chữ “nhỏ” trở nên chính xác.

## Phần bù Schur

Cho $A$ khả nghịch. Ma trận
$$ S = C - B^*A^{-1}B $$ {#eq:psdm-schur-complement}
được gọi là phần bù Schur của $A$ trong $M$. Đặt
$$ L = \begin{pmatrix} I & A^{-1}B \\ 0 & I \end{pmatrix} , \qquad \text{khi đó} \qquad M = L^* \begin{pmatrix} A & 0 \\ 0 & S \end{pmatrix} L . $$ {#eq:psdm-factor}
Để kiểm tra điều này, nhân theo hai bước. Vì $A \cdot A^{-1}B = B$, tích thứ nhất là
$$ \begin{pmatrix} A & 0 \\ 0 & S \end{pmatrix} L = \begin{pmatrix} A & B \\ 0 & S \end{pmatrix} . $$
Ma trận $L^*$ có các khối $I$, $0$, $B^*A^{-1}$ và $I$, và
$$ L^* \begin{pmatrix} A & B \\ 0 & S \end{pmatrix} = \begin{pmatrix} A & B \\ B^* & B^*A^{-1}B + S \end{pmatrix} = M . $$
Ma trận $L$ khả nghịch với định thức $1$. Vậy @lem:inv-block-det cho $\det M = \det A \det S$. Theo luật quán tính Sylvester (@thm:form-hermitian-inertia), số trị riêng dương của $M$ bằng số trị riêng dương của $A$ và $S$ gộp lại, và điều tương tự đúng với các trị riêng âm. Phép phân tích này cũng biến đổi dạng của $M$ thành một bình phương đầy đủ. Với $x \in \mathbb{C}^p$ và $y \in \mathbb{C}^q$,
$$ \begin{pmatrix} x \\ y \end{pmatrix}^* M \begin{pmatrix} x \\ y \end{pmatrix} = (x + A^{-1}By)^*A(x + A^{-1}By) + y^*Sy . $$ {#eq:psdm-complete-square}
Với $A \succ 0$, số hạng thứ nhất ít nhất bằng $0$, và nó bằng $0$ với $x = -A^{-1}By$. Vậy $y^*Sy$ là giá trị nhỏ nhất của dạng của $M$ trên các vectơ có phần thứ hai là $y$.

::: example ex:psdm-elimination (Một phần bù Schur bằng phép khử)
Cho
$$ M = \begin{pmatrix} 4 & 2 & -2 \\ 2 & 5 & 1 \\ -2 & 1 & 3 \end{pmatrix} , \qquad A = (4) , \quad B = (2 \;\; -2) . $$
Khi đó $B^*A^{-1}B = \frac14\begin{pmatrix} 4 & -4 \\ -4 & 4 \end{pmatrix}$, và
$$ S = \begin{pmatrix} 5 & 1 \\ 1 & 3 \end{pmatrix} - \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 4 & 2 \\ 2 & 2 \end{pmatrix} . $$
Đây là ma trận còn lại trong các hàng $2$ và $3$ sau bước thứ nhất của phép khử Gauss. Ta trừ $\frac12$ hàng $1$ khỏi hàng $2$ và cộng $\frac12$ hàng $1$ vào hàng $3$. Phần bù Schur của phần tử $4$ trong $S$ là $2 - 2 \cdot 2/4 = 1$. Vậy các phần tử trụ của phép khử là $4$, $4$ và $1$. Chúng đều dương, và @thm:psdm-block ở dưới, dùng hai lần, cho thấy $M \succ 0$. Ngoài ra $\det M = 4 \det S = 4 \cdot 4 = 16$, và nhân tử Cholesky của @thm:cholesky có các phần tử đường chéo $\sqrt 4$, $\sqrt 4$ và $\sqrt 1$. @fig:psdm-schur cho thấy các khối.
:::

::: figure fig:psdm-schur {fig=a17-psdm-schur width=0.9}
Ma trận $M$ của @ex:psdm-elimination với khối góc $A = (4)$, khối $B$ và khối góc $C$. Một bước khử thay $C$ bằng phần bù Schur $S = C - B^*A^{-1}B$. Các phần tử trụ trên đường chéo là $4$, $4$ và $1$.
:::

## Định lý về ma trận khối

::: theorem thm:psdm-block (Các ma trận khối nửa xác định dương) {lean="none: Mathlib có trường hợp một khối góc xác định dương dưới tên Matrix.PosSemidef.fromBlocks₁₁, nhưng không có dạng với một ma trận co"}
Cho $M$ là ma trận Hermite @eq:psdm-block.

1. Nếu $A \succ 0$, thì $M \succeq 0$ khi và chỉ khi $C \succeq B^*A^{-1}B$, và $M \succ 0$ khi và chỉ khi $C \succ B^*A^{-1}B$. Nếu $C \succ 0$, thì $M \succeq 0$ khi và chỉ khi $A \succeq BC^{-1}B^*$.
2. $M \succeq 0$ khi và chỉ khi $A \succeq 0$, $C \succeq 0$ và $B = A^{1/2}KC^{1/2}$ với một $K \in M_{p, q}$ nào đó có $\lVert K \rVert \le 1$.
:::

::: proof
Phần 1. Trong @eq:psdm-factor, ma trận $L$ khả nghịch. Theo phần 2 của @lem:psdm-basics, áp dụng với $X = L$ và với $X = L^{-1}$, $M \succeq 0$ khi và chỉ khi $A \oplus S \succeq 0$. Vì $A \succ 0$, điều này đúng khi và chỉ khi $S \succeq 0$. Cùng lập luận đó với trường hợp xác định dương của @lem:psdm-basics cho khẳng định thứ hai. Với khẳng định thứ ba, cho $P$ là ma trận hoán vị đổi chỗ hai nhóm tọa độ. Khi đó $P^*MP = \begin{pmatrix} C & B^* \\ B & A \end{pmatrix}$, và $P^*MP \succeq 0$ khi và chỉ khi $M \succeq 0$. Áp dụng khẳng định thứ nhất cho $P^*MP$.

Phần 2. Trước hết cho $A$, $C$ và $K$ như trong phát biểu. Đặt $D = A^{1/2} \oplus C^{1/2}$. Khi đó
$$ M = D \begin{pmatrix} I & K \\ K^* & I \end{pmatrix} D . $$
Ma trận ở giữa là nửa xác định dương theo phần 1, vì $I - K^*K \succeq 0$ theo phần 6 của @lem:psdm-basics. Vậy $M \succeq 0$.

Ngược lại, cho $M \succeq 0$. Các khối góc $A$ và $C$ là nửa xác định dương theo @lem:psdm-basics. Với $\varepsilon > 0$ đặt $A_\varepsilon = A + \varepsilon I$ và $C_\varepsilon = C + \varepsilon I$. Các ma trận này xác định dương, và $M + \varepsilon I$ có các khối góc $A_\varepsilon$, $C_\varepsilon$ và khối $B$. Đặt $K_\varepsilon = A_\varepsilon^{-1/2}BC_\varepsilon^{-1/2}$ và $D_\varepsilon = A_\varepsilon^{-1/2} \oplus C_\varepsilon^{-1/2}$. Khi đó
$$ D_\varepsilon (M + \varepsilon I) D_\varepsilon = \begin{pmatrix} I & K_\varepsilon \\ K_\varepsilon^* & I \end{pmatrix} \succeq 0 . $$
Theo phần 1, $I - K_\varepsilon^*K_\varepsilon \succeq 0$, nên $\lVert K_\varepsilon \rVert \le 1$. Mỗi phần tử của $K_\varepsilon$ là $e_i^*K_\varepsilon e_j$, nên giá trị tuyệt đối của nó nhiều nhất là $1$. Lấy $\varepsilon = 1/k$ với $k = 1, 2, \dots$. Áp dụng @thm:bolzano-weierstrass cho phần thực và phần ảo của từng phần tử, lần lượt từng cái một, và mỗi lần chuyển sang một dãy con. Ta được $\varepsilon_j \to 0$ với $K_{\varepsilon_j} \to K$ cho một $K \in M_{p, q}$ nào đó. Giới hạn của $I - K_{\varepsilon_j}^*K_{\varepsilon_j}$ là $I - K^*K$, nên $I - K^*K \succeq 0$ theo @prop:psdm-cone và $\lVert K \rVert \le 1$.

Còn phải chỉ ra rằng $A_\varepsilon^{1/2} \to A^{1/2}$ khi $\varepsilon \to 0$. Viết $A = \sum_i \lambda_iu_iu_i^*$ với một cơ sở trực chuẩn gồm các vectơ riêng. Khi đó $A_\varepsilon$ có cùng các vectơ riêng với các trị riêng $\lambda_i + \varepsilon$. Vậy $A_\varepsilon^{1/2} = \sum_i (\lambda_i + \varepsilon)^{1/2}u_iu_i^*$, và ma trận này dần đến $\sum_i \lambda_i^{1/2}u_iu_i^* = A^{1/2}$. Điều tương tự đúng với $C$. Bây giờ $B = A_{\varepsilon_j}^{1/2}K_{\varepsilon_j}C_{\varepsilon_j}^{1/2}$ với mọi $j$, và vế phải dần đến $A^{1/2}KC^{1/2}$. Vậy $B = A^{1/2}KC^{1/2}$.
:::

Ma trận co $K$ không nhất thiết duy nhất. Với $M = \operatorname{diag}(0, 1)$ ta có $A = 0$ và $B = 0$, và mọi $K$ với $|K| \le 1$ đều dùng được. Khi $A$ và $C$ xác định dương, $K = A^{-1/2}BC^{-1/2}$ là lựa chọn duy nhất.

Với $p = q = 1$, phần 1 là một phép kiểm tra quen thuộc: nếu $a > 0$, thì $\begin{pmatrix} a & b \\ \bar b & c \end{pmatrix} \succeq 0$ khi và chỉ khi $c \ge |b|^2/a$. Phần 2 thêm trường hợp $a = 0$, trong đó $b$ phải bằng $0$. Hệ quả tiếp theo là một dạng của bất đẳng thức Cauchy-Schwarz cho các khối.

::: corollary cor:psdm-block-cs (Bất đẳng thức Cauchy-Schwarz cho một ma trận khối) {lean="none: Mathlib không phát biểu bất đẳng thức này cho các khối"}
Cho ma trận $M$ của @eq:psdm-block là nửa xác định dương.

1. Với $x \in \mathbb{C}^p$ và $y \in \mathbb{C}^q$, $|x^*By|^2 \le (x^*Ax)(y^*Cy)$.
2. Nếu $Ax = 0$, thì $B^*x = 0$. Nếu $Cy = 0$, thì $By = 0$.
:::

::: proof
Phần 1. Cho $X$ là ma trận cỡ $(p + q) \times 2$ với các cột $(x, 0)$ và $(0, y)$. Theo @lem:psdm-basics, ma trận
$$ X^*MX = \begin{pmatrix} x^*Ax & x^*By \\ y^*B^*x & y^*Cy \end{pmatrix} $$
là nửa xác định dương, và phần 3 của cùng bổ đề đó cho bất đẳng thức. Phần 2. Cho $Ax = 0$ và lấy $y = B^*x$ trong phần 1. Khi đó $\lvert B^*x \rvert^4 = |x^*BB^*x|^2 \le 0$, nên $B^*x = 0$. Khẳng định thứ hai là cùng lập luận đó với vai trò được đổi cho nhau.
:::

## Phần bù Schur như một giá trị cực trị

::: proposition prop:psdm-schur-variational (Phần bù Schur là lượng trừ đi lớn nhất) {lean="none: Mathlib không phát biểu tính chất cực trị này"}
Cho $M$ là ma trận Hermite @eq:psdm-block với $A \succ 0$, và cho $S$ là phần bù Schur @eq:psdm-schur-complement của nó.

1. $M - (0 \oplus S) \succeq 0$. Nếu $X \in H_q$ và $M - (0 \oplus X) \succeq 0$, thì $X \preceq S$.
2. Cho $M' \in H_{p + q}$ có các khối $A'$, $B'$ và $C'$. Nếu $M \preceq M'$, thì $A' \succ 0$, và phần bù Schur $S'$ của $A'$ trong $M'$ thỏa mãn $S \preceq S'$.
3. Cho $M'$ như trong phần 2 với $A' \succ 0$ và phần bù Schur $S'$, và cho $0 \le t \le 1$. Khi đó khối góc của $tM + (1 - t)M'$ là xác định dương, và phần bù Schur của nó trong $tM + (1 - t)M'$ là $\succeq tS + (1 - t)S'$.
:::

::: proof
Phần 1. Ma trận $M - (0 \oplus X)$ có các khối $A$, $B$ và $C - X$. Theo phần 1 của @thm:psdm-block, nó là nửa xác định dương khi và chỉ khi $C - X \succeq B^*A^{-1}B$, tức là $X \preceq S$. Với $X = S$ điều này đúng.

Phần 2. Khối góc $A' - A$ của $M' - M$ là nửa xác định dương, nên $A' \succeq A \succ 0$. Khi đó $M' - (0 \oplus S) = (M' - M) + (M - (0 \oplus S)) \succeq 0$, và phần 1 cho $M'$ cho $S \preceq S'$.

Phần 3. Khối góc $tA + (1 - t)A'$ là xác định dương. Đặt $N = tM + (1 - t)M'$. Khi đó
$$ N - \bigl(0 \oplus (tS + (1 - t)S')\bigr) = t\bigl(M - (0 \oplus S)\bigr) + (1 - t)\bigl(M' - (0 \oplus S')\bigr) \succeq 0 , $$
và phần 1 cho $N$ cho khẳng định.
:::

Vậy $M \mapsto S$ là đơn điệu và lõm trên các ma trận Hermite có khối góc $A$ xác định dương. Mục 7.7 dùng điều này cho tổng song song, và Chương 8 dùng lại nó.

::: check chk:psdm-blocks
1. Với những số thực $t$ nào thì $\begin{pmatrix} 1 & t \\ t & 4 \end{pmatrix}$ là nửa xác định dương? Trả lời bằng phần 1 của @thm:psdm-block.
2. Tìm một ma trận co $K$ với $B = A^{1/2}KC^{1/2}$ cho ma trận $A$ của @eq:psdm-pair, được chia thành các khối $1 \times 1$.
3. Tính $\det M$ cho ma trận của @ex:psdm-elimination bằng phép phân tích @eq:psdm-factor, và so sánh với tích của các phần tử trụ.
:::
