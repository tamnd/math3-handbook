---
title: Thiếu hạng và chọn trụ theo cột
source: content/C3-numerical-linear-algebra/04-qr-least-squares/07-qrl-pivoting.md
source_hash: "b1cb69e3"
translator: agent
reviewed_by: ""
---

Cho tới giờ $A$ có hạng cột đầy đủ. Trong dữ liệu thực, các cột thường gần phụ thuộc, và câu hỏi hữu ích là hạng số: có bao nhiêu giá trị kỳ dị nằm trên mức nhiễu. SVD của Chương 5 trả lời câu hỏi này với chi phí cao. QR với chọn trụ theo cột trả lời nó với chi phí của QR trong hầu hết các trường hợp, và mục này chỉ ra chỗ nó có thể thất bại.

## Chọn trụ theo cột

::: definition def:qrl-column-pivoting (Chọn trụ theo cột) {lean="none: một định nghĩa thuật toán bằng mã giả, và Mathlib không có QR Householder để thêm chọn trụ vào"}
QR với **chọn trụ theo cột** tính $A \Pi = Q R$ với một ma trận hoán vị $\Pi$. Ở bước $k$, nó chuyển cột có chuẩn lớn nhất trên các hàng $k$ tới $m$ về vị trí $k$, rồi áp dụng phép phản xạ của bước $k$ của @alg:qrl-householder-qr.
:::

Phương pháp này là của Businger và Golub [@businger1965].

::: algorithm alg:qrl-column-pivoting (QR Householder với chọn trụ theo cột)
1. $W \leftarrow A$; với $k = 1, \dots, n$:
2. | tìm $p \ge k$ sao cho $\lVert W_{k : m, p} \rVert_2$ lớn nhất
3. | đổi chỗ các cột $k$ và $p$ của $W$, và ghi lại phép đổi chỗ vào $\Pi$
4. | áp dụng phép phản xạ làm $W_{k + 1 : m, k}$ bằng 0 vào các cột $k$ tới $n$ của $W$
:::

Hàm `ColumnPivoting` tính lại các chuẩn cột ở mỗi bước, và khi có các cột bằng nhau thì nó giữ cột đầu tiên.

Phép phản xạ ở bước $k$ không thay đổi chuẩn của các cột trên các hàng $k$ tới $m$. Vậy cột được chọn thỏa mãn $\lvert r_{kk} \rvert^{2} \ge \sum_{i = k}^{j} r_{ij}^{2}$ với mọi $j > k$, và nói riêng
$$ \lvert r_{11} \rvert \ge \lvert r_{22} \rvert \ge \dots \ge \lvert r_{nn} \rvert . $$ {#eq:qrl-pivot-decreasing}
Nếu $A$ có hạng $k$, thì ở bước $k + 1$ mọi cột còn lại đều bằng 0 trong số học chính xác, và $R = \begin{bmatrix} R_{11} & R_{12} \\ 0 & 0 \end{bmatrix}$ với $R_{11}$ cấp $k$ và khả nghịch. Trong dấu phẩy động, các số 0 trở thành các số cỡ $u \lVert A \rVert$. Phép kiểm thử `TestKahan` dựng một ma trận cỡ $10 \times 6$ có hạng 3 bằng tích của các ma trận Gauss cỡ $10 \times 3$ và $3 \times 6$, và tìm được
$$ \lvert r_{ii} \rvert = 6.59 , \ 5.50 , \ 2.29 , \ 9.9 \cdot 10^{-16} , \ 6.9 \cdot 10^{-16} , \ 1.6 \cdot 10^{-16} . $$

## Ví dụ của Kahan

Một bước nhảy lớn trên đường chéo của $R$ cho thấy một bước nhảy trong các giá trị kỳ dị. Chiều ngược lại không đúng: đường chéo có thể giảm chậm trong khi $\sigma_n$ rất nhỏ.

::: definition def:qrl-kahan-matrix (Ma trận Kahan)
Cho $0 < \theta < \pi/2$, $s = \sin \theta$ và $c = \cos \theta$. **Ma trận Kahan** cấp $n$ là
$$ K_n(\theta) = \operatorname{diag}(1, s, \dots, s^{n - 1}) \begin{bmatrix} 1 & -c & -c & \cdots & -c \\ & 1 & -c & \cdots & -c \\ & & \ddots & \ddots & \vdots \\ & & & 1 & -c \\ & & & & 1 \end{bmatrix} . $$ {#eq:qrl-kahan}
:::

::: lean def:qrl-kahan-matrix
:::

::: proposition prop:qrl-kahan (Chọn trụ theo cột trên ma trận Kahan) {lean="none: phần thứ hai nói về quá trình chạy của QR với chọn trụ theo cột, và Mathlib không có QR Householder"}
Cho $K = K_n(\theta)$ với $n \ge 2$.

1. Mọi cột của $K$ có chuẩn 1.
2. Trong số học chính xác, nếu khi bằng nhau ta ưu tiên cột đầu tiên, thì chọn trụ theo cột không đổi chỗ cột nào, và $\lvert r_{ii} \rvert = s^{i - 1}$. Nói riêng $\lvert r_{nn} \rvert = s^{n - 1}$.
3. Giá trị kỳ dị nhỏ nhất thỏa mãn $\sigma_n(K) \le s^{n - 1} / (c (1 + c)^{n - 2})$. Vậy $\lvert r_{nn} \rvert / \sigma_n \ge c (1 + c)^{n - 2}$.
:::

::: proof
1. Cột $j$ có các phần tử $-c s^{i - 1}$ với $i < j$ và $s^{j - 1}$ trên đường chéo. Bình phương chuẩn của nó là
$$ c^{2} \sum_{i = 1}^{j - 1} s^{2(i - 1)} + s^{2(j - 1)} = c^{2} \frac{1 - s^{2(j - 1)}}{1 - s^{2}} + s^{2(j - 1)} = 1 , $$
vì $c^{2} = 1 - s^{2}$.

2. Cột đầu tiên là $e_1$, nên mọi cột bằng nhau và cột đầu được giữ. Phép phản xạ cho $e_1$ là $I - 2 e_1 e_1^{\mathsf T}$, nó đổi dấu hàng 1 và không thay đổi gì khác. Các hàng và cột từ 2 tới $n$ còn lại tạo thành $s K_{n - 1}(\theta)$. Theo phần 1, các cột của nó đều có chuẩn $s$, nên lại bằng nhau, và lập luận lặp lại. Ở bước $i$, phần tử đường chéo là $\pm s^{i - 1}$.

3. Viết $K = D U$ với $D = \operatorname{diag}(1, s, \dots, s^{n - 1})$. Cho $w$ là cột cuối của $U^{-1}$, nên $U w = e_n$. Khi đó $w_n = 1$, và hàng $i < n$ của $U w = e_n$ cho $w_i = c \sum_{k = i + 1}^{n} w_k$. Với $S_i = \sum_{k = i}^{n} w_k$, đây là $S_i = (1 + c) S_{i + 1}$, nên $S_{i + 1} = (1 + c)^{n - i - 1}$ và $w_i = c (1 + c)^{n - i - 1}$. Nói riêng $w_1 = c (1 + c)^{n - 2}$. Phần tử $(1, n)$ của $K^{-1} = U^{-1} D^{-1}$ là $w_1 s^{-(n - 1)}$, và chuẩn 2 của một ma trận ít nhất bằng độ lớn của mỗi phần tử. Vậy $1/\sigma_n = \lVert K^{-1} \rVert_2 \ge c (1 + c)^{n - 2} s^{1 - n}$.
:::

Trong dấu phẩy động, các sai số làm tròn phá vỡ sự bằng nhau, nên `Kahan(n, theta, pert)` cộng $\mathrm{pert} \cdot 2^{-52} (n - i + 1)$ vào phần tử $i$ của đường chéo, như các ma trận thử của Higham làm, và thứ tự tự nhiên thắng [@higham2002]. Phép kiểm thử `TestKahan` lấy $n = 50$, $\theta = 1.2$ và $\mathrm{pert} = 25$, kiểm tra rằng không có phép đổi chỗ nào xảy ra, và tìm được
$$ \lvert r_{nn} \rvert = s^{49} = 3.18 \cdot 10^{-2} , \qquad \sigma_{n} = 1.56 \cdot 10^{-8} , \qquad \sigma_{n - 1} = 3.98 \cdot 10^{-2} . $$
Tỉ số $\lvert r_{nn} \rvert / \sigma_n = 2.0 \cdot 10^{6}$ nằm trên cận $c (1 + c)^{48} = 1.0 \cdot 10^{6}$ của phần 3. Ma trận này gần có hạng 49, vì $\sigma_{50}/\sigma_{49} \approx 4 \cdot 10^{-7}$, nhưng đường chéo của $R$ không cho dấu hiệu nào về điều đó. @fig:qrl-kahan cho thấy hai dãy.

::: figure fig:qrl-kahan {fig=c3-qrl-kahan width=0.95}
Ma trận Kahan $K_{50}(1.2)$. Chấm đen: các phần tử đường chéo $\lvert r_{ii} \rvert = s^{i - 1}$ của $R$ từ chọn trụ theo cột. Chấm màu nhấn: các giá trị kỳ dị $\sigma_i$. Cả hai trên thang lũy thừa của mười theo $i$. Hai dãy có cùng cỡ cho tới chỉ số cuối, nơi $\sigma_{50}$ giảm xuống $1.6 \cdot 10^{-8}$ còn $\lvert r_{50, 50} \rvert$ vẫn ở gần $3 \cdot 10^{-2}$.
:::

## QR làm lộ hạng

Viết $A \Pi = Q R$ với các khối
$$ R = \begin{bmatrix} R_{11} & R_{12} \\ 0 & R_{22} \end{bmatrix} , \qquad R_{11} \in \mathbb{R}^{k \times k} . $$ {#eq:qrl-rrqr-blocks}
Với mọi $\Pi$, $\sigma_k(R_{11}) \le \sigma_k(A)$ và $\lVert R_{22} \rVert_2 \ge \sigma_{k + 1}(A)$, vì $R_{11}$ là một ma trận con của $R$ và $R$ khi bỏ $R_{22}$ có hạng không quá $k$. Theo Chan [@chan1987], một **phân tích QR làm lộ hạng** là một phân tích thỏa mãn
$$ \sigma_k(R_{11}) \ge \frac{\sigma_k(A)}{p(k, n)} , \qquad \lVert R_{22} \rVert_2 \le p(k, n) \, \sigma_{k + 1}(A) , $$ {#eq:qrl-rrqr}
trong đó $p(k, n)$ bị chặn bởi một đa thức bậc thấp. Khi đó một bước nhảy giữa $\sigma_k$ và $\sigma_{k + 1}$ hiện ra trong $R$.

Chọn trụ theo cột cho một phân tích QR làm lộ hạng trong hầu hết các trường hợp, nhưng ma trận Kahan với $k = n - 1$ cho thấy nó có thể sai lệch một thừa số tăng theo hàm mũ của $n$. Gu và Eisenstat đã chứng minh rằng với mọi $f > 1$ tồn tại một hoán vị với $p(k, n) = \sqrt{1 + f^{2} k (n - k)}$ và mọi phần tử của $R_{11}^{-1} R_{12}$ có độ lớn không quá $f$. Có thể tìm hoán vị đó với chi phí gần bằng chi phí của chọn trụ theo cột [@gu1996]. Đây là phân tích QR làm lộ hạng mạnh.

## Nghiệm có chuẩn nhỏ nhất

Khi $A$ có hạng $k < n$, bài toán bình phương tối thiểu có nhiều nghiệm, và A1 đã chọn ra nghiệm có chuẩn nhỏ nhất, $x^{+} = A^{+} b$ (@thm:pseudoinverse). Chọn trụ theo cột với $R_{22}$ được gán bằng 0 cho $A \Pi = Q \begin{bmatrix} R_{11} & R_{12} \\ 0 & 0 \end{bmatrix}$. Thêm một phân tích nữa, một ma trận trực giao $Z$ với $\begin{bmatrix} R_{11} & R_{12} \end{bmatrix} = \begin{bmatrix} T & 0 \end{bmatrix} Z^{\mathsf T}$ và $T$ khả nghịch, tam giác, cấp $k$, cho
$$ A = Q \begin{bmatrix} T & 0 \\ 0 & 0 \end{bmatrix} Z^{\mathsf T} \Pi^{\mathsf T} . $$ {#eq:qrl-complete-orthogonal}
Ở đây $Z$ đến từ một phân tích QR của $\begin{bmatrix} R_{11} & R_{12} \end{bmatrix}^{\mathsf T}$, và $T$ là chuyển vị của thừa số tam giác của nó. Với $y = Z^{\mathsf T} \Pi^{\mathsf T} x$ và $c = Q^{\mathsf T} b$, bình phương chuẩn của phần dư là $\lVert T y_{1 : k} - c_{1 : k} \rVert_2^{2} + \lVert c_{k + 1 : m} \rVert_2^{2}$, bất kể $y_{k + 1 : n}$ là gì. Ánh xạ từ $x$ tới $y$ là trực giao, nên chuẩn nhỏ nhất đạt được khi $y_{k + 1 : n} = 0$:
$$ x^{+} = \Pi Z \begin{bmatrix} T^{-1} c_{1 : k} \\ 0 \end{bmatrix} . $$
Cách này tốn ít hơn nhiều so với SVD, và nó đáng tin cậy ngang với cách chọn $k$.

::: check chk:qrl-pivoting
1. Tại sao @eq:qrl-pivot-decreasing đúng?
2. Với ma trận Kahan có $n = 3$, hãy tính $U^{-1}$ và kiểm tra phần tử $c (1 + c)$ ở vị trí $(1, 3)$.
3. Tại sao nghiệm có chuẩn nhỏ nhất đạt được với $y_{k + 1 : n} = 0$?
:::
