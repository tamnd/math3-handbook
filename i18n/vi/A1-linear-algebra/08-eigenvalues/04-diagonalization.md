---
title: Chéo hóa
source: content/A1-linear-algebra/08-eigenvalues/04-diagonalization.md
source_hash: "f36cd3fd"
translator: agent
reviewed_by: ""
---

Trở lại với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và các vectơ riêng $\mathbf{v}_1 = (1, 1)$ và $\mathbf{v}_2 = (1, -2)$ của nó. Viết một vectơ $\mathbf{x}$ trong cơ sở này, $\mathbf{x} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$. Khi đó $A\mathbf{x} = 5c_1\mathbf{v}_1 + 2c_2\mathbf{v}_2$. Trong tọa độ $(c_1, c_2)$, ma trận chỉ làm một việc: nhân tọa độ thứ nhất với 5 và tọa độ thứ hai với 2. Đó là tác động của ma trận đường chéo $\begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$. @fig:eigenbasis-grid vẽ lưới của các tọa độ này trước và sau khi tác động $A$.

::: figure fig:eigenbasis-grid {fig=a1-eigenbasis-grid}
(a) Lưới tọa độ theo các vectơ riêng của $A$, dựng trên $\mathbf{v}_1 = (1, 1)$ và $\mathbf{v}_2 = (1, -2)$, vẽ với kích thước một nửa. (b) Ảnh của lưới qua $A$. Mỗi ô bị kéo giãn 5 lần dọc theo $\mathbf{v}_1$ và 2 lần dọc theo $\mathbf{v}_2$, và các đường của lưới giữ nguyên phương. Trong các tọa độ này, $A$ tác động như một ma trận đường chéo.
:::

## Phân tích

Đặt các vectơ riêng vào các cột của một ma trận $P = [\mathbf{v}_1 \; \mathbf{v}_2]$. Theo quy tắc nhân theo cột, $AP = [A\mathbf{v}_1 \; A\mathbf{v}_2] = [5\mathbf{v}_1 \; 2\mathbf{v}_2]$. Nhân các cột của $P$ với 5 và 2 cũng chính là nhân $P$ bên phải với ma trận đường chéo $D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$. Vậy $AP = PD$. Các cột của $P$ độc lập, nên $P$ khả nghịch, và
$$ A = PDP^{-1} , \qquad \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix} \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} . $$ {#eq:eig-factor-a}

::: definition def:diagonalizable (Ma trận chéo hóa được)
Một ma trận $A$ cỡ $n \times n$ là **chéo hóa được** nếu có một ma trận khả nghịch $P$ cỡ $n \times n$ và một ma trận đường chéo $D$ sao cho
$$ A = PDP^{-1} . $$ {#eq:eig-diagonalization}
[Chéo hóa]{.idx} $A$ là tìm các ma trận $P$ và $D$ như vậy.
:::

::: lean def:diagonalizable
:::

Hãy đọc @eq:eig-diagonalization từ phải sang trái, như ba bước tác động lên một vectơ $\mathbf{x}$. Trước hết, $P^{-1}\mathbf{x}$ cho tọa độ của $\mathbf{x}$ trong cơ sở gồm các cột của $P$. Sau đó $D$ nhân mỗi tọa độ với một hệ số. Cuối cùng $P$ biến các tọa độ trở lại thành một vectơ. Theo ngôn ngữ của Chương 6, $D$ là ma trận của cùng ánh xạ đó trong một cơ sở khác.

::: theorem thm:diagonalizable-criterion (Khi nào một ma trận chéo hóa được)
Cho $A$ là ma trận cỡ $n \times n$. Các khẳng định sau tương đương.

1. $A$ chéo hóa được.
2. $\mathbb{R}^n$ có một cơ sở gồm các vectơ riêng của $A$.
3. Tổng số chiều của các không gian riêng của $A$ bằng $n$.

Khi các khẳng định này đúng, $A = PDP^{-1}$, trong đó các cột của $P$ là một cơ sở gồm các vectơ riêng, và các phần tử trên đường chéo của $D$ là các trị riêng ứng với các cột đó, theo cùng thứ tự.
:::

::: proof
(1 suy ra 2.) Cho $A = PDP^{-1}$, với các cột $\mathbf{p}_1, \dots, \mathbf{p}_n$ của $P$ và các phần tử trên đường chéo $d_1, \dots, d_n$ của $D$. Khi đó $AP = PD$. Cột $j$ của $AP$ là $A\mathbf{p}_j$, và cột $j$ của $PD$ là $d_j\mathbf{p}_j$. Vậy $A\mathbf{p}_j = d_j\mathbf{p}_j$. Vì $P$ khả nghịch nên theo @thm:invertible-elementary, các cột của nó độc lập và khác không. Vậy mỗi $\mathbf{p}_j$ là một vectơ riêng ứng với $d_j$, và $n$ cột lập thành một cơ sở của $\mathbb{R}^n$.

(2 suy ra 1.) Cho $\mathbf{p}_1, \dots, \mathbf{p}_n$ là một cơ sở gồm các vectơ riêng với $A\mathbf{p}_j = d_j\mathbf{p}_j$. Lấy $P$ có các cột này và $D$ có đường chéo $d_1, \dots, d_n$. Cùng phép tính theo cột cho $AP = PD$. Các cột của $P$ độc lập, nên $P$ khả nghịch, và $A = PDP^{-1}$.

(2 suy ra 3.) Nhóm các vectơ cơ sở theo các trị riêng $\lambda_1, \dots, \lambda_k$ của chúng. $m_i$ vectơ ứng với $\lambda_i$ là các vectơ độc lập trong $E_{\lambda_i}$, nên $m_i \le \dim E_{\lambda_i}$. Khi đó $n = m_1 + \dots + m_k \le \sum \dim E_{\lambda_i}$, và @prop:eig-union-independent cho $\sum \dim E_{\lambda_i} \le n$. Vậy tổng bằng $n$.

(3 suy ra 2.) Ghép các cơ sở của mọi không gian riêng. Theo @prop:eig-union-independent, danh sách này độc lập, và nó có $n$ vectơ. Vậy nó là một cơ sở của $\mathbb{R}^n$ gồm các vectơ riêng.
:::

::: lean thm:diagonalizable-criterion
:::

Trường hợp đặc biệt sau là trường hợp bạn gặp thường xuyên nhất.

::: corollary cor:distinct-eigenvalues (Các trị riêng phân biệt)
Một ma trận cỡ $n \times n$ có $n$ trị riêng thực phân biệt thì chéo hóa được.
:::

::: proof
Chọn một vectơ riêng cho mỗi trị riêng trong $n$ trị riêng. Theo @thm:eigenvectors-independent, chúng là $n$ vectơ độc lập trong $\mathbb{R}^n$, nên chúng lập thành một cơ sở. Áp dụng @thm:diagonalizable-criterion.
:::

::: lean cor:distinct-eigenvalues
:::

Điều ngược lại không đúng. Ma trận đơn vị $I$ chỉ có trị riêng 1, và nó đã là ma trận đường chéo. Ma trận $B$ của @ex:eig-eigenspaces-b có trị riêng lặp 1, và các không gian riêng của nó có số chiều 2 và 1, với tổng bằng 3. Vậy $B$ chéo hóa được, với $P$ dựng từ $(-1, 1, 0)$, $(-1, 0, 1)$, $(1, 1, 1)$ và $D = \operatorname{diag}(1, 1, 4)$.

::: example ex:eig-not-diagonalizable (Một phản ví dụ)
Phép trượt $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ không chéo hóa được. Theo @ex:eig-eigenspaces-shear, không gian riêng duy nhất của nó là trục $x$, có số chiều 1, và $1 < 2$. Phép quay $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ cũng không chéo hóa được bằng các ma trận thực, vì nó không có vectơ riêng thực nào. @sec:complex-eigenvalues chỉ ra rằng $Q$ trở thành chéo hóa được khi cho phép dùng số phức, còn $S$ thì không.
:::

## Lũy thừa

Phép phân tích biến lũy thừa của ma trận thành lũy thừa của các số. Trong $A^2 = PDP^{-1}PDP^{-1}$, hai thừa số ở giữa triệt tiêu thành $I$, nên $A^2 = PD^2P^{-1}$. Tương tự, bằng quy nạp theo $k$,
$$ A^k = PD^kP^{-1} , \qquad D^k = \operatorname{diag}(d_1^k, \dots, d_n^k) . $$ {#eq:eig-powers}
Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ và @eq:eig-factor-a,
$$ A^k = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix} \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \cdot 5^k + 2^k & 5^k - 2^k \\ 2 \cdot 5^k - 2 \cdot 2^k & 5^k + 2 \cdot 2^k \end{bmatrix} . $$ {#eq:eig-powers-a}
Với $k = 1$, công thức cho $\frac{1}{3}\begin{bmatrix} 12 & 3 \\ 6 & 9 \end{bmatrix} = A$, đúng như mong đợi. Với $k = 10$, nó cho các phần tử của $A^{10}$ chỉ với bốn lũy thừa và không cần tích ma trận nào.

Công thức cũng cho thấy dáng điệu của $A^k\mathbf{x}$ khi $k$ lớn. Viết $\mathbf{x} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$. Khi đó
$$ A^k\mathbf{x} = c_1 5^k\mathbf{v}_1 + c_2 2^k\mathbf{v}_2 = 5^k\Big(c_1\mathbf{v}_1 + c_2 (2/5)^k\mathbf{v}_2\Big) . $$
Vì $(2/5)^k \to 0$, phương của $A^k\mathbf{x}$ tiến tới phương của $\mathbf{v}_1$ khi $c_1 \neq 0$. Trị riêng có độ lớn lớn nhất thắng thế. @fig:diagonal-powers minh họa điều này với ma trận $A/4$, có các trị riêng $5/4$ và $1/2$, để các điểm không ra khỏi trang giấy.

::: figure fig:diagonal-powers {fig=a1-diagonal-powers width=0.85}
Các điểm $\mathbf{x}_k = (A/4)^k\mathbf{x}_0$ với $\mathbf{x}_0 = (0, 1.5) = 0.5\,\mathbf{v}_1 - 0.5\,\mathbf{v}_2$ và $k = 0, \dots, 8$. (a) Trong tọa độ thông thường, đường đi uốn cong về phía đường thẳng riêng của $\mathbf{v}_1$. (b) Trong tọa độ theo các vectơ riêng $(c_1, c_2)$, ở mỗi bước tọa độ thứ nhất được nhân với $5/4$ và tọa độ thứ hai được nhân với $1/2$, không có sự pha trộn nào.
:::

::: example ex:eig-diagonalize-three (Chéo hóa một ma trận $3 \times 3$)
Ma trận $C = \begin{bmatrix} 3 & 0 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ của @ex:eig-method có các không gian riêng $E_3$ số chiều 1 và $E_2$ số chiều 2. Tổng bằng 3, nên
$$ C = PDP^{-1} , \qquad P = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} , \quad D = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix} . $$
Bạn có thể kiểm tra $CP = PD$ theo từng cột: $C(1, 1, 0) = (3, 3, 0)$, $C(0, 1, 0) = (0, 2, 0)$ và $C(0, 0, 1) = (0, 0, 2)$. Khi đó $C^k = PD^kP^{-1}$, với $P^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, cho
$$ C^k = \begin{bmatrix} 3^k & 0 & 0 \\ 3^k - 2^k & 2^k & 0 \\ 0 & 0 & 2^k \end{bmatrix} . $$
:::

## Phương pháp

Để chéo hóa một ma trận $A$ cỡ $n \times n$:

1. Tìm các trị riêng và một cơ sở của mỗi không gian riêng, như trong @sec:eigenspaces.
2. Cộng các số chiều. Nếu tổng nhỏ hơn $n$, dừng lại: $A$ không chéo hóa được.
3. Đặt các vectơ cơ sở vào các cột của $P$, và đặt trị riêng ứng với mỗi cột vào cùng vị trí trên đường chéo của $D$.
4. Kiểm tra $AP = PD$. Phép kiểm tra này không cần ma trận nghịch đảo.

::: pitfall pit:eig-order
Thứ tự các cột của $P$ và thứ tự trên đường chéo của $D$ phải khớp nhau. Với $P = [\mathbf{v}_2 \; \mathbf{v}_1]$, bạn phải lấy $D = \operatorname{diag}(2, 5)$. Với $P = [\mathbf{v}_1 \; \mathbf{v}_2]$ và $D = \operatorname{diag}(2, 5)$, tích $PDP^{-1}$ là một ma trận khác, không phải $A$.
:::

::: pitfall pit:eig-diag-invertible
Chéo hóa được và khả nghịch là hai tính chất khác nhau. Phép chiếu $\frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ của @ex:eig-gallery chéo hóa được, với $D = \operatorname{diag}(1, 0)$, nhưng không khả nghịch. Phép trượt $S$ khả nghịch, với $\det S = 1$, nhưng không chéo hóa được. Trị riêng 0 quyết định tính khả nghịch (@prop:eig-zero-singular). Số chiều của các không gian riêng quyết định tính chéo hóa được.
:::

::: pitfall pit:eig-a-not-d
Các ma trận $A$ và $D$ không bằng nhau, và $A^k$ không phải là $D^k$. Các lũy thừa của $D$ dễ tính, nhưng bạn phải nhân với $P$ và $P^{-1}$ để trở lại $A^k$.
:::

::: check chk:eig-diagonalization
1. Chéo hóa $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$.
2. Một ma trận $3 \times 3$ có các trị riêng 1, 2 và 3. Nó có chéo hóa được không? Hãy giải thích.
3. Cho $A = PDP^{-1}$ với $D = \operatorname{diag}(1, -1)$. Tìm $A^{2}$ mà không cần biết $P$.
:::
