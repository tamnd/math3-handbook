---
title: Đọc phân tích
source: content/A1-linear-algebra/13-svd/03-reading-the-svd.md
source_hash: "27ed7177"
translator: agent
reviewed_by: ""
---

Một phân tích giá trị kỳ dị chứa câu trả lời cho phần lớn các câu hỏi của những chương đầu. Hạng, các cơ sở của bốn không gian con, định thức và ma trận nghịch đảo đều đọc được từ ba nhân tử.

::: theorem thm:svd-rank (SVD và bốn không gian con)
Cho $A = U\Sigma V^{\mathsf T}$ là một phân tích giá trị kỳ dị của ma trận $A$ cỡ $m \times n$, với $r$ giá trị kỳ dị dương. Khi đó $r$ là hạng của $A$, và

1. $\mathbf{v}_1, \dots, \mathbf{v}_r$ là một cơ sở trực chuẩn của không gian hàng $C(A^{\mathsf T})$;
2. $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ là một cơ sở trực chuẩn của không gian null $N(A)$;
3. $\mathbf{u}_1, \dots, \mathbf{u}_r$ là một cơ sở trực chuẩn của không gian cột $C(A)$;
4. $\mathbf{u}_{r+1}, \dots, \mathbf{u}_m$ là một cơ sở trực chuẩn của không gian null trái $N(A^{\mathsf T})$.
:::

::: proof
Vì $V$ trực giao, $AV = U\Sigma$ cho $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ với mỗi $i$, trong đó $\sigma_i = 0$ với $i > r$. Tương tự, $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$ cho $A^{\mathsf T}\mathbf{u}_i = \sigma_i\mathbf{v}_i$, cũng với $\sigma_i = 0$ khi $i > r$.

Các vectơ $A\mathbf{v}_1, \dots, A\mathbf{v}_n$ sinh ra $C(A)$, và chúng là $\sigma_1\mathbf{u}_1, \dots, \sigma_r\mathbf{u}_r$ cùng các vectơ không. Vậy $\mathbf{u}_1, \dots, \mathbf{u}_r$ sinh ra $C(A)$, và vì trực chuẩn nên chúng độc lập tuyến tính. Điều này chứng minh khẳng định 3 và $r = \operatorname{rank} A$. Lập luận tương tự với $A^{\mathsf T}$ chứng minh khẳng định 1.

Các vectơ $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ nằm trong $N(A)$ và trực chuẩn, nên độc lập tuyến tính. Số lượng của chúng là $n - r$, và theo @thm:rank-nullity, đó là $\dim N(A)$. Vậy chúng là một cơ sở của $N(A)$, đó là khẳng định 2. Khẳng định 4 là khẳng định 2 áp dụng cho $A^{\mathsf T}$, ma trận có không gian null với số chiều $m - r$.
:::

::: lean thm:svd-rank
:::

Định lý cho các cơ sở trực chuẩn của cả bốn không gian con cùng một lúc, và ghép chúng thành từng cặp. @fig:svd-subspaces là hình vẽ các không gian con cơ bản ở Chương 5 cùng với các cơ sở này. Ma trận $A$ biến vectơ cơ sở $\mathbf{v}_i$ của không gian hàng thành $\sigma_i$ lần vectơ cơ sở $\mathbf{u}_i$ của không gian cột. Trong các cơ sở này, thu hẹp của $A$ lên không gian hàng là ma trận đường chéo $\Sigma_r$, và phần còn lại của $\mathbb{R}^n$ biến thành không. Tính trực giao của không gian hàng và không gian null ở @prop:fundamental-orthogonality hiện ra qua tính trực giao của các cột của $V$.

::: figure fig:svd-subspaces {fig=a1-svd-subspaces width=0.9}
Bốn không gian con cùng các cơ sở của @thm:svd-rank. Các vectơ kỳ dị phải $\mathbf{v}_1, \dots, \mathbf{v}_r$ sinh ra không gian hàng và $\mathbf{v}_{r+1}, \dots, \mathbf{v}_n$ sinh ra không gian null. Các vectơ kỳ dị trái chia $\mathbb{R}^m$ theo cùng cách đó. $A$ biến $\mathbf{v}_i$ thành $\sigma_i\mathbf{u}_i$, $A^{\mathsf T}$ biến $\mathbf{u}_i$ ngược lại thành $\sigma_i\mathbf{v}_i$, và cả hai biến các vectơ cơ sở còn lại thành không.
:::

::: example ex:svd-subspaces
Với ma trận cao $B$ của @ex:svd-tall, hạng bằng 2 và $N(B) = \{\mathbf{0}\}$, vì cả hai cột của $V$ đều ứng với các giá trị kỳ dị dương. Không gian cột là mặt phẳng sinh bởi $\mathbf{u}_1 = (2, 1, 1)/\sqrt6$ và $\mathbf{u}_2 = (0, 1, -1)/\sqrt2$, và không gian null trái là đường thẳng đi qua $\mathbf{u}_3 = (1, -1, -1)/\sqrt3$. Một vectơ $\mathbf{b}$ thuộc $C(B)$ khi và chỉ khi $\mathbf{u}_3 \cdot \mathbf{b} = 0$, tức là $b_1 = b_2 + b_3$.
:::

## Tổng các mảnh hạng một

Dạng rút gọn @eq:svd-reduced viết $A$ thành tổng của $r$ ma trận hạng một,
$$ A = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \sigma_2\mathbf{u}_2\mathbf{v}_2^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T} . $$ {#eq:svd-rank-one-sum}
Mỗi mảnh $\mathbf{u}_i\mathbf{v}_i^{\mathsf T}$ là tích ngoài của hai vectơ đơn vị, nên mọi phần tử của nó có giá trị tuyệt đối không quá 1, và hệ số $\sigma_i$ cho biết mảnh đó nặng bao nhiêu. Các mảnh trực giao với nhau theo hai nghĩa: các cột của chúng nằm trên các đường thẳng trực giao đi qua các $\mathbf{u}_i$, và các hàng của chúng nằm trên các đường thẳng trực giao đi qua các $\mathbf{v}_i$.

Với ví dụ xuyên suốt, hai mảnh là
$$ \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} = 3\sqrt5\,\frac{1}{\sqrt{20}}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} + \sqrt5\,\frac{1}{\sqrt{20}}\begin{bmatrix} 3 & -3 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix} + \begin{bmatrix} 1.5 & -1.5 \\ -0.5 & 0.5 \end{bmatrix} . $$
Mảnh thứ nhất là mảnh lớn hơn. Bỏ mảnh thứ hai, ta được một ma trận hạng một, với sai số bằng $\sqrt5$ theo cả hai chuẩn, như @sec:low-rank chỉ ra.

Các tổng riêng $A_k = \sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{v}_k^{\mathsf T}$ là các ma trận hạng $k$. @fig:rank-one-sum vẽ chúng cho một ma trận cỡ $8 \times 8$ gồm các số không và một, vẽ thành hình một ô cửa sổ. Các hàng của nó chỉ có ba mẫu, nên hạng của nó là 3, và ba mảnh dựng lại nó một cách chính xác. Ngay mảnh thứ nhất đã cho hình dạng đại thể. Đây là ý tưởng đằng sau việc nén ảnh ở @sec:image-compression.

::: figure fig:rank-one-sum {fig=a1-rank-one-sum width=0.95}
Hàng trên: ba mảnh $\sigma_i\mathbf{u}_i\mathbf{v}_i^{\mathsf T}$ của một ma trận $A$ cỡ $8 \times 8$ có hạng 3, vẽ thành ảnh với màu đậm cho các phần tử lớn. Hàng dưới: các tổng riêng $A_1$, $A_2$ và $A_3 = A$. Mỗi mảnh là một tích ngoài, nên nó không đổi dọc theo các đường có cùng mẫu hàng hoặc mẫu cột.
:::

## Định thức, ma trận nghịch đảo và lũy thừa

Với một ma trận vuông $A = U\Sigma V^{\mathsf T}$, định thức là $\det A = \det U \det\Sigma \det V$, và $\det U$ và $\det V$ bằng $\pm 1$. Vậy
$$ |\det A| = \sigma_1\sigma_2\cdots\sigma_n . $$ {#eq:svd-det}
Hệ số co giãn thể tích của @fig:svd-opening là tích các hệ số kéo giãn, vì phép quay và phép đối xứng không làm thay đổi thể tích. Với ví dụ xuyên suốt, $\det A = 15 = 3\sqrt5 \cdot \sqrt5$.

Ma trận $A$ khả nghịch khi cả $n$ giá trị kỳ dị đều dương, và khi đó
$$ A^{-1} = V\Sigma^{-1}U^{\mathsf T} = \frac{1}{\sigma_1}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} + \dots + \frac{1}{\sigma_n}\mathbf{v}_n\mathbf{u}_n^{\mathsf T} . $$ {#eq:svd-inverse}
Vai trò của $\mathbf{u}$ và $\mathbf{v}$ đổi chỗ cho nhau, và hệ số kéo giãn lớn nhất của $A^{-1}$ là $1/\sigma_n$. Một giá trị kỳ dị nhỏ của $A$ nghĩa là một ma trận nghịch đảo lớn. @sec:norms biến điều này thành một thước đo độ nhạy, và @sec:pseudoinverse mở rộng công thức cho mọi ma trận.

SVD không cho các lũy thừa theo cách phân tích phổ cho: $A^2 = U\Sigma V^{\mathsf T}U\Sigma V^{\mathsf T}$, và nói chung $V^{\mathsf T}U$ không phải là ma trận đơn vị. Nhưng nó cho các tích $A^{\mathsf T}A = V\Sigma^{\mathsf T}\Sigma V^{\mathsf T}$ và $AA^{\mathsf T} = U\Sigma\Sigma^{\mathsf T}U^{\mathsf T}$. Đây là các phân tích phổ của hai ma trận đối xứng, với các trị riêng $\sigma_i^2$ và các số không.

::: check chk:svd-reading
1. Một ma trận cỡ $5 \times 3$ có các giá trị kỳ dị 4, 2, 0. Số chiều của bốn không gian con của nó là bao nhiêu?
2. Những cột nào của $U$ và $V$ trong @ex:svd-tall cho một cơ sở của không gian null trái của $B$, và những cột nào cho một cơ sở của không gian null?
3. Một ma trận cỡ $3 \times 3$ có các giá trị kỳ dị 5, 2, 0.1. Tính $|\det A|$, và giá trị kỳ dị lớn nhất của $A^{-1}$ là bao nhiêu?
:::
