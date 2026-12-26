---
title: Định lý phổ
source: content/A1-linear-algebra/12-symmetric/02-spectral-theorem.md
source_hash: "ddb36d4f"
translator: agent
reviewed_by: ""
---

Ma trận trực giao (@def:orthogonal-matrix) là một ma trận vuông $Q$ có các cột trực chuẩn. Khi đó $Q^{\mathsf T}Q = I$, nên $Q^{-1} = Q^{\mathsf T}$, và $Q$ giữ nguyên độ dài và tích vô hướng: $(Q\mathbf{x}) \cdot (Q\mathbf{y}) = \mathbf{x}^{\mathsf T}Q^{\mathsf T}Q\mathbf{y} = \mathbf{x} \cdot \mathbf{y}$. Các hàng của nó cũng trực chuẩn, vì $Q^{\mathsf T}$ là nghịch đảo của $Q$ nên $QQ^{\mathsf T} = I$.

::: definition def:spectral-decomposition (Phân tích phổ)
Một **phân tích phổ** của ma trận vuông $A$ là một phân tích
$$ A = Q\Lambda Q^{\mathsf T} $$
với $Q$ trực giao và $\Lambda$ đường chéo. Các phần tử trên đường chéo $\lambda_1, \dots, \lambda_n$ của $\Lambda$ là các trị riêng của $A$, và các cột $\mathbf{q}_1, \dots, \mathbf{q}_n$ của $Q$ là các vectơ riêng trực chuẩn: $A\mathbf{q}_k = \lambda_k\mathbf{q}_k$.
:::

::: lean def:spectral-decomposition
:::

Câu cuối suy ra từ $AQ = Q\Lambda Q^{\mathsf T}Q = Q\Lambda$: cột $k$ của $AQ$ là $A\mathbf{q}_k$, và cột $k$ của $Q\Lambda$ là $\lambda_k\mathbf{q}_k$. Ngược lại, đặt $n$ vectơ riêng trực chuẩn làm các cột của $Q$ thì ta được $AQ = Q\Lambda$, do đó $A = Q\Lambda Q^{\mathsf T}$. Một phân tích phổ là một phép chéo hóa $A = S\Lambda S^{-1}$ của Chương 8 trong đó ma trận các vectơ riêng là ma trận trực giao, nên nghịch đảo của nó là ma trận chuyển vị của nó.

## Định lý

::: theorem thm:spectral-real (Định lý phổ)
Một ma trận vuông thực $A$ có phân tích phổ $A = Q\Lambda Q^{\mathsf T}$ với $Q$ và $\Lambda$ thực khi và chỉ khi $A$ đối xứng.
:::

::: proof
Nếu $A = Q\Lambda Q^{\mathsf T}$ thì $A^{\mathsf T} = (Q^{\mathsf T})^{\mathsf T}\Lambda^{\mathsf T}Q^{\mathsf T} = Q\Lambda Q^{\mathsf T} = A$, vì ma trận chuyển vị của một ma trận đường chéo là chính nó.

Với chiều ngược lại, ta quy nạp theo cỡ $n$. Một ma trận $[a]$ cỡ $1 \times 1$ bằng $[1][a][1]$. Cho $n \ge 2$, và giả sử mọi ma trận đối xứng thực cỡ $n - 1$ đều có phân tích phổ. Cho $A$ là ma trận đối xứng thực cỡ $n$.

Theo định lý cơ bản của đại số, đa thức đặc trưng của $A$ có một nghiệm, có thể là số phức. Theo @thm:symmetric-real-eigenvalues, nghiệm $\lambda_1$ này là số thực và có một vectơ riêng thực. Chia vectơ riêng đó cho độ dài của nó, ta được một vectơ riêng đơn vị $\mathbf{q}_1$. Bổ sung $\mathbf{q}_1$ thành một cơ sở trực chuẩn $\mathbf{q}_1, \mathbf{w}_2, \dots, \mathbf{w}_n$ của $\mathbb{R}^n$: thêm $n - 1$ vectơ để được một cơ sở, rồi áp dụng quá trình Gram-Schmidt của @thm:gram-schmidt, quá trình này giữ $\mathbf{q}_1$ làm vectơ đầu tiên. Gọi $Q_1$ là ma trận trực giao có các cột này, và xét $B = Q_1^{\mathsf T}AQ_1$.

Cột đầu tiên của $B$ là $Q_1^{\mathsf T}A\mathbf{q}_1 = \lambda_1 Q_1^{\mathsf T}\mathbf{q}_1 = \lambda_1\mathbf{e}_1$, vì các hàng của $Q_1^{\mathsf T}$ là các cột trực chuẩn của $Q_1$. Ma trận $B$ đối xứng: $B^{\mathsf T} = Q_1^{\mathsf T}A^{\mathsf T}Q_1 = B$. Vậy hàng đầu tiên của nó cũng là $\lambda_1\mathbf{e}_1^{\mathsf T}$, và
$$ Q_1^{\mathsf T}AQ_1 = \begin{bmatrix} \lambda_1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & C \end{bmatrix} $$
với $C$ là một ma trận đối xứng thực cỡ $n - 1$. Theo giả thiết quy nạp, $C = Q_2\Lambda_2Q_2^{\mathsf T}$. Đặt
$$ Q = Q_1\begin{bmatrix} 1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & Q_2 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} \lambda_1 & \mathbf{0}^{\mathsf T} \\ \mathbf{0} & \Lambda_2 \end{bmatrix} . $$
Ma trận khối có các cột trực chuẩn, và tích của các ma trận trực giao là ma trận trực giao, vì $(Q_1P)^{\mathsf T}(Q_1P) = P^{\mathsf T}Q_1^{\mathsf T}Q_1P = I$. Nhân các khối, ta được $Q^{\mathsf T}AQ = \Lambda$, nên $A = Q\Lambda Q^{\mathsf T}$.
:::

::: lean thm:spectral-real
:::

Chứng minh tìm một vectơ riêng, tách nó ra, rồi lặp lại trên không gian trực giao với nó. Tính đối xứng làm hai việc: nó làm cho trị riêng là số thực, và nó làm cho hàng đầu tiên của $B$ bằng không sau phần tử đầu tiên, để bài toán cỡ $n - 1$ lại là một bài toán đối xứng.

Sau đây là ba hệ quả. Mọi ma trận đối xứng đều chéo hóa được, kể cả khi có trị riêng lặp lại. Một trị riêng là nghiệm bội $m$ của đa thức đặc trưng thì xuất hiện $m$ lần trên đường chéo của $\Lambda$, nên có $m$ vectơ riêng trực chuẩn trong số các cột của $Q$. Và theo @thm:symmetric-real-eigenvalues, các không gian riêng ứng với các trị riêng khác nhau thì trực giao với nhau. Để tìm $Q$ bằng tay, hãy lấy một cơ sở trực chuẩn của từng không gian riêng, dùng quá trình Gram-Schmidt ở những không gian riêng có số chiều từ 2 trở lên.

::: example ex:sym-three-spectral (Một phân tích phổ với trị riêng lặp lại)
Tiếp tục @ex:sym-three-eigen. Trị riêng 4 cho $\mathbf{q}_1 = (1, 1, 1)/\sqrt3$. Không gian riêng của trị riêng 1 là mặt phẳng $x_1 + x_2 + x_3 = 0$. Bắt đầu với $\mathbf{w} = (1, -1, 0)$ trong mặt phẳng này, và lấy $\mathbf{q}_2 = (1, -1, 0)/\sqrt2$. Một vectơ thứ hai của mặt phẳng trực giao với $\mathbf{q}_2$ thỏa mãn $x_1 + x_2 + x_3 = 0$ và $x_1 - x_2 = 0$, chẳng hạn $(1, 1, -2)$, nên $\mathbf{q}_3 = (1, 1, -2)/\sqrt6$. Khi đó
$$ A = \begin{bmatrix} \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt2} & \tfrac{1}{\sqrt6} \\ \tfrac{1}{\sqrt3} & -\tfrac{1}{\sqrt2} & \tfrac{1}{\sqrt6} \\ \tfrac{1}{\sqrt3} & 0 & -\tfrac{2}{\sqrt6} \end{bmatrix} \begin{bmatrix} 4 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt3} & \tfrac{1}{\sqrt3} \\ \tfrac{1}{\sqrt2} & -\tfrac{1}{\sqrt2} & 0 \\ \tfrac{1}{\sqrt6} & \tfrac{1}{\sqrt6} & -\tfrac{2}{\sqrt6} \end{bmatrix} . $$
Mọi cặp trực chuẩn khác trong mặt phẳng cũng dùng được, nên ở đây $Q$ không duy nhất. Với một ma trận có $n$ trị riêng khác nhau, $Q$ là duy nhất, chỉ sai khác thứ tự các cột và dấu của chúng.
:::

::: pitfall pit:sym-repeated
Với một trị riêng lặp lại, các vectơ riêng tìm bằng phép khử nói chung không trực giao: @ex:sym-three-eigen tìm được $(1, -1, 0)$ và $(1, 0, -1)$, có tích vô hướng bằng 1. Hãy trực giao hóa trong từng không gian riêng trước khi đặt các vectơ vào $Q$. Các vectơ từ những không gian riêng khác nhau thì không cần xử lý gì, chúng đã trực giao sẵn.
:::

## Tổng các phép chiếu

Nhân $Q\Lambda Q^{\mathsf T}$ theo kiểu cột nhân hàng. Cột $k$ của $Q\Lambda$ là $\lambda_k\mathbf{q}_k$, và hàng $k$ của $Q^{\mathsf T}$ là $\mathbf{q}_k^{\mathsf T}$.

::: proposition prop:spectral-sum (Tổng phổ)
Nếu $A = Q\Lambda Q^{\mathsf T}$ và $Q$ có các cột $\mathbf{q}_1, \dots, \mathbf{q}_n$ thì
$$ A = \lambda_1\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + \lambda_2\mathbf{q}_2\mathbf{q}_2^{\mathsf T} + \dots + \lambda_n\mathbf{q}_n\mathbf{q}_n^{\mathsf T} , \qquad A\mathbf{x} = \sum_{k=1}^n \lambda_k\, (\mathbf{q}_k \cdot \mathbf{x})\, \mathbf{q}_k . $$ {#eq:spectral-sum}
Mỗi $P_k = \mathbf{q}_k\mathbf{q}_k^{\mathsf T}$ là ma trận đối xứng hạng 1, thỏa mãn $P_k^2 = P_k$ và $P_jP_k = 0$ với $j \neq k$, và $P_1 + \dots + P_n = I$.
:::

::: proof
Theo dạng cột nhân hàng của tích ma trận ở Chương 3, tích của một ma trận cỡ $n \times n$ có các cột $\mathbf{c}_k$ với một ma trận cỡ $n \times n$ có các hàng $\mathbf{r}_k^{\mathsf T}$ là $\sum_k \mathbf{c}_k\mathbf{r}_k^{\mathsf T}$. Với $\mathbf{c}_k = \lambda_k\mathbf{q}_k$ và $\mathbf{r}_k = \mathbf{q}_k$, đó là công thức thứ nhất. Áp dụng công thức này cho $\mathbf{x}$, với $\mathbf{q}_k^{\mathsf T}\mathbf{x} = \mathbf{q}_k \cdot \mathbf{x}$, ta được công thức thứ hai. Tiếp theo, $P_jP_k = \mathbf{q}_j(\mathbf{q}_j^{\mathsf T}\mathbf{q}_k)\mathbf{q}_k^{\mathsf T}$, và $\mathbf{q}_j^{\mathsf T}\mathbf{q}_k$ bằng 1 khi $j = k$ và bằng 0 trong các trường hợp còn lại. Tổng các $P_k$ là $QIQ^{\mathsf T} = I$.
:::

::: lean prop:spectral-sum
:::

Ma trận $P_k$ biến $\mathbf{x}$ thành $(\mathbf{q}_k \cdot \mathbf{x})\mathbf{q}_k$, hình chiếu trực giao của $\mathbf{x}$ lên đường thẳng chứa $\mathbf{q}_k$ ở Chương 1. Vậy @eq:spectral-sum cho biết $A$ tác động thế nào: tách $\mathbf{x}$ thành các phần nằm trên các đường thẳng riêng, kéo giãn mỗi phần theo trị riêng của nó, rồi cộng lại. @fig:spectral-rank-one làm điều này cho ma trận $S$ của @fig:symmetric-opening.

::: figure fig:spectral-rank-one {fig=a1-spectral-rank-one width=0.95}
Tính $S\mathbf{x}$ bằng tổng phổ, với $S = 4\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + 2\mathbf{q}_2\mathbf{q}_2^{\mathsf T}$ và $\mathbf{x} = (1, 0)$. (a) Các phần $\mathbf{p}_1 = (\tfrac12, \tfrac12)$ và $\mathbf{p}_2 = (\tfrac12, -\tfrac12)$ của $\mathbf{x}$ trên hai đường thẳng riêng. (b) Chúng được kéo giãn thành $4\mathbf{p}_1 = (2, 2)$ và $2\mathbf{p}_2 = (1, -1)$. (c) Tổng của chúng là $S\mathbf{x} = (3, 1)$.
:::

Tổng phổ làm cho các hàm của $A$ trở nên dễ tính. Vì $P_jP_k = 0$ và $P_k^2 = P_k$,
$$ A^2 = \sum_k \lambda_k^2 P_k , \qquad A^m = Q\Lambda^mQ^{\mathsf T} = \sum_k \lambda_k^m P_k , $$
và nếu không có trị riêng nào bằng 0 thì $A^{-1} = \sum_k \lambda_k^{-1}P_k$. Khi mọi trị riêng đều không âm, ma trận $\sum_k \sqrt{\lambda_k}\, P_k$ đối xứng và có bình phương bằng $A$. @exr:sym-square-root chỉ ra rằng đó là căn bậc hai duy nhất như vậy có các trị riêng không âm.

Định lý còn cho một tính chất được dùng ở @sec:rayleigh. Tổng bình phương mọi phần tử của một ma trận đối xứng bằng tổng các phần tử trên đường chéo của $A^{\mathsf T}A = A^2 = Q\Lambda^2Q^{\mathsf T}$. Phần tử thứ $i$ trên đường chéo của $Q\Lambda^2Q^{\mathsf T}$ là $\sum_k q_{ik}^2\lambda_k^2$, và tổng theo $i$ là $\sum_k \lambda_k^2$, vì mỗi cột của $Q$ có độ dài 1. Vậy
$$ \sum_{i,j} a_{ij}^2 = \lambda_1^2 + \lambda_2^2 + \dots + \lambda_n^2 . $$ {#eq:sym-sum-squares}

::: check chk:sym-spectral
1. Tìm một phân tích phổ của $\begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$.
2. Viết $\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$ thành một tổng phổ. Các phép chiếu $P_1$ và $P_2$ là gì?
3. Một ma trận đối xứng có các trị riêng 2 và $-1$ với các vectơ riêng đơn vị $\mathbf{q}_1 = (3, 4)/5$ và $\mathbf{q}_2 = (-4, 3)/5$. Tìm ma trận đó.
:::
