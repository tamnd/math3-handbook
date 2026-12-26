---
title: Tích trong và tích ma trận
source: content/C3-numerical-linear-algebra/02-backward-stability/03-bks-products.md
source_hash: "4dca1256"
translator: agent
reviewed_by: ""
---

Mọi thuật toán của tập sách này được xây từ các tích trong. Phép khử cập nhật các phần tử bằng tích trong, và phép thế, các phép phản xạ Householder và các tích ma trận với vectơ của các phương pháp Krylov cũng vậy. Vì thế sai số của một tích trong là điều đầu tiên cần biết.

## Tích trong

A2 đã chứng minh cận cho một tích trong được cộng từ trái sang phải (@prop:nla-dot). Thứ tự của tổng ảnh hưởng tới các hằng số, và chứng minh dưới đây theo dõi từng số hạng.

::: proposition prop:bks-dot-order (Tích trong theo mọi thứ tự) {lean="none: the order of the additions is a binary tree that the text leaves informal, and the rounding model is an assumption about the hardware, as in A2"}
Cho $x, y \in \mathbb{R}^n$ chứa các số của $F$ với $nu < 1$, và cho $\hat{s}$ là $s = x^{\mathsf T} y$ được tính theo mô hình chuẩn với các tích được cộng theo một thứ tự bất kỳ. Khi đó
$$ \hat{s} = \sum_{i = 1}^{n} x_i y_i (1 + \theta^{(i)}) , \qquad \lvert \theta^{(i)} \rvert \le \gamma_{1 + a_i} , $$ {#eq:bks-dot-order}
trong đó $a_i$ là số phép cộng mà số hạng $x_i y_i$ đi qua. Vậy $\lvert \hat{s} - s \rvert \le \gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$ với mọi thứ tự, và $\lvert \hat{s} - s \rvert \le \gamma_{\lceil \log_2 n \rceil + 1} \lvert x \rvert^{\mathsf T} \lvert y \rvert$ khi tổng được cộng theo cặp.
:::

::: proof
Tích tính được là $x_i y_i (1 + \delta)$. Mỗi phép cộng nhân kết quả của nó, và do đó mọi số hạng trong kết quả đó, với một thừa số $1 + \delta$. Vậy số hạng $x_i y_i$ tới $\hat{s}$ với $1 + a_i$ thừa số, và @lem:bks-gamma-rules cho @eq:bks-dot-order. Một tổng của $n$ số hạng có $n - 1$ phép cộng, nên $a_i \le n - 1$. Trong một tổng theo cặp, mỗi số hạng đi qua nhiều nhất $\lceil \log_2 n \rceil$ phép cộng, như trong @prop:flp-pairwise. Các cận cho $\lvert \hat{s} - s \rvert$ suy ra từ bất đẳng thức tam giác và $\gamma_k \le \gamma_n$ với $k \le n$.
:::

Từ trái sang phải, hai số hạng đầu đi qua $n - 1$ phép cộng và số hạng cuối đi qua 1. Vì thế nên cộng các số hạng nhỏ trước. Một lựa chọn khác chia tổng thành các khối $b$ số hạng. Khi đó mỗi số hạng đi qua nhiều nhất $b - 1 + n/b - 1$ phép cộng, tức là khoảng $2 \sqrt n$ với $b = \sqrt n$. Với FMA, một bước $s \leftarrow \operatorname{fl}(x_i y_i + s)$ làm tròn một lần thay vì hai. Khi đó cùng chứng minh ấy cho ít hơn một thừa số với mọi số hạng trừ số hạng đầu.

Cận $\gamma_n$ là một trường hợp xấu nhất. Mỗi sai số làm tròn có một dấu, và sai số của nhiều lần làm tròn triệt tiêu nhau một phần. @fig:bks-dot-error cho thấy các tích trong của các số ngẫu nhiên trong độ chính xác đơn. Phép thử `TestDotError` đo được sai số tương đối $1.35u$ với $n = 10$, $13.1u$ với $n = 10^4$ và $2.44 \cdot 10^3 u$ với $n = 10^6$. Số cuối bằng $2.44 \sqrt n \, u$ và nhỏ hơn $nu$ $400$ lần. @sec:bks-precision giải thích tốc độ $\sqrt n$.

::: figure fig:bks-dot-error {fig=c3-bks-dot-error width=0.95}
Sai số tương đối của tích trong của hai vectơ độ dài $n$ có các phần tử phân phối đều trên $[0, 1]$, trong độ chính xác đơn, với $u = 2^{-24}$. Khi cộng từ trái sang phải, sai số đi theo đường $\sqrt n \, u$ và vượt lên trên nó ở gần $n = 10^6$, nhưng vẫn ở xa bên dưới cận $nu$. Tổng theo cặp luôn nhỏ hơn $2u$ với mọi $n$.
:::

## Tích ma trận

Một tích $C = AB$ với $A$ cỡ $m \times n$ và $B$ cỡ $n \times p$ gồm $mp$ tích trong độ dài $n$. Các thứ tự vòng lặp thông thường, và các dạng khối mà các thư viện nhanh dùng, đều tính mỗi $c_{ij}$ như một tổng của $n$ tích $a_{ik} b_{kj}$ theo một thứ tự nào đó. Vì vậy định lý sau đúng cho tất cả chúng.

::: theorem thm:bks-matmul (Sai số của một tích ma trận) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $A$ và $B$ chứa các số của $F$, với $nu < 1$, và cho $\hat{C}$ được tính bởi một thuật toán bất kỳ tạo mỗi phần tử của $C = AB$ như một tổng của các tích $a_{ik} b_{kj}$ theo mô hình chuẩn. Khi đó
$$ \lvert C - \hat{C} \rvert \le \gamma_n \lvert A \rvert \, \lvert B \rvert . $$ {#eq:bks-matmul}
Trong chuẩn 1, chuẩn $\infty$ và chuẩn Frobenius, $\lVert C - \hat{C} \rVert \le \gamma_n \lVert A \rVert \, \lVert B \rVert$.
:::

::: proof
Phần tử $\hat{c}_{ij}$ là tích trong của hàng $i$ của $A$ và cột $j$ của $B$, được tính theo một thứ tự nào đó. Theo @prop:bks-dot-order, $\lvert c_{ij} - \hat{c}_{ij} \rvert \le \gamma_n \sum_k \lvert a_{ik} \rvert \lvert b_{kj} \rvert = \gamma_n (\lvert A \rvert \, \lvert B \rvert)_{ij}$. Đây là @eq:bks-matmul. Với ba chuẩn trên, $\lVert M \rVert = \lVert\, \lvert M \rvert \,\rVert$ với mọi ma trận $M$, và $\lvert M \rvert \le \lvert N \rvert$ cho $\lVert M \rVert \le \lVert N \rVert$. Vậy $\lVert C - \hat{C} \rVert \le \gamma_n \lVert\, \lvert A \rvert \, \lvert B \rvert \,\rVert \le \gamma_n \lVert A \rVert \, \lVert B \rVert$, vì các chuẩn này là tương thích.
:::

Cận này là theo thành phần, đó là dạng mạnh nhất. Nó nói rằng mỗi phần tử có sai số nhỏ so với $(\lvert A \rvert \, \lvert B \rvert)_{ij}$, chứ không phải so với $\lvert c_{ij} \rvert$. Khi các tích triệt tiêu nhau, $\lvert c_{ij} \rvert$ có thể nhỏ hơn rất nhiều so với $(\lvert A \rvert \, \lvert B \rvert)_{ij}$, và khi đó $\hat{c}_{ij}$ có thể có sai số tương đối lớn. Không thuật toán nào tạo các tích rồi cộng chúng lại có thể tránh được điều này. @fig:bks-matmul đo tỉ số này cho các ma trận ngẫu nhiên.

::: figure fig:bks-matmul {fig=c3-bks-matmul width=0.95}
Giá trị lớn nhất và giá trị trung bình của $\lvert c_{ij} - \hat{c}_{ij} \rvert / (\lvert A \rvert \, \lvert B \rvert)_{ij}$ trên các phần tử của một tích các ma trận ngẫu nhiên $n \times n$ có các phần tử phân phối đều trên $[-1, 1]$, trong độ chính xác đơn. Giá trị lớn nhất luôn nằm giữa $u$ và $4u$, và giá trị trung bình ở gần $u/3$, trong khi cận $\gamma_n$ của @thm:bks-matmul tăng tới $256 u$.
:::

Phép thử `TestMatmul` cho các tỉ số lớn nhất $1.24u$, $1.98u$, $2.58u$ và $3.83u$ với $n = 8$, 32, 128 và 256. Trong ví dụ này, cận $\gamma_n$ quá lớn từ 6 tới 70 lần.

## Phương pháp Strassen

A2 đã chứng minh đồng nhất thức Strassen (@prop:tp-strassen), nó nhân các ma trận khối $2 \times 2$ bằng bảy tích khối thay vì tám. Áp dụng một cách đệ quy, nó nhân các ma trận $n \times n$ với $O(n^{\log_2 7}) \approx O(n^{2.81})$ phép toán [@strassen1969]. Trong thực hành, phép đệ quy dừng lại ở các khối cấp $n_0$, các khối này được nhân theo cách cổ điển. Phương pháp tạo các tổng như $A_{11} + A_{22}$ trước khi nhân. Vì vậy một phần tử của $\hat{C}$ không còn là một tổng của các tích $a_{ik} b_{kj}$, và @thm:bks-matmul không áp dụng được. Cận tốt nhất đã biết là theo chuẩn của phần tử lớn nhất, $\lVert M \rVert_{\max} = \max_{i, j} \lvert m_{ij} \rvert$.

::: proposition prop:bks-strassen (Sai số của phương pháp Strassen) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $n = 2^k$ và cho $\hat{C}$ là tích $AB$ của các ma trận $n \times n$ được tính bằng phương pháp Strassen, với phương pháp cổ điển cho các khối cấp $n_0 = 2^r$. Khi đó
$$ \lVert C - \hat{C} \rVert_{\max} \le \Bigl[ \Bigl( \frac{n}{n_0} \Bigr)^{\log_2 12} (n_0^2 + 5 n_0) - 5n \Bigr] u \, \lVert A \rVert_{\max} \lVert B \rVert_{\max} + O(u^2) . $$ {#eq:bks-strassen}
:::

Với $n_0 = n$, biểu thức trong ngoặc vuông bằng $n^2$, đó là cận $n \gamma_n \approx n^2 u$ mà @thm:bks-matmul cho trong chuẩn này. Mỗi tầng đệ quy thêm vào nhân cận với khoảng 3 tới 4, và nó tiết kiệm một tích khối trong tám. Chứng minh theo dõi sai số qua một tầng của phép đệ quy và giải hệ thức truy hồi [@higham2002, Theorem 23.2]. @exr:bks-strassen-error yêu cầu chứng minh này. Cận không có dạng theo thành phần, và @fig:bks-strassen cho thấy sự tăng theo độ sâu của phép đệ quy là có thật, dù chậm hơn cận rất nhiều.

::: figure fig:bks-strassen {fig=c3-bks-strassen width=0.95}
Sai số $\lVert C - \hat{C} \rVert_{\max} / (u \lVert A \rVert_{\max} \lVert B \rVert_{\max})$ của phương pháp Strassen cho các ma trận ngẫu nhiên cấp 256 trong độ chính xác đơn, theo số tầng đệ quy. Độ sâu 0 là phương pháp cổ điển. Cận @eq:bks-strassen (nét đứt) tăng khoảng 3 lũy thừa của mười, sai số quan sát được tăng khoảng 1.
:::

Phép thử `TestStrassen` tìm được các sai số $1.16 \cdot 10^3$ ở độ sâu 0 và $2.25 \cdot 10^4$ ở độ sâu 6, theo đơn vị $u \lVert A \rVert_{\max} \lVert B \rVert_{\max}$, so với các cận $6.55 \cdot 10^4$ và $1.07 \cdot 10^8$. Vậy trong phép thử này, sai số tăng 19 lần trong khi số phép nhân vô hướng giảm $(8/7)^6 \approx 2.2$ lần. Khi tính cả các phép cộng khối, tổng số flop giảm khoảng 1.4 lần. Phương pháp Strassen ổn định theo nghĩa chuẩn nhưng không ổn định theo nghĩa thành phần. Các thư viện chỉ dùng nó khi điều này chấp nhận được.

::: check chk:bks-products
1. Trong một tổng $n = 8$ số hạng từ trái sang phải, mỗi số hạng đi qua bao nhiêu phép cộng? Hằng số cho số hạng cuối là bao nhiêu?
2. Với $A = \begin{bmatrix} 1 & 1 \end{bmatrix}$ và $B = \begin{bmatrix} 1 \\ -1 + 10^{-8} \end{bmatrix}$, hãy tính $\lvert A \rvert \, \lvert B \rvert$ và $AB$. @eq:bks-matmul cho phép sai số tương đối nào của $\hat{c}_{11}$ trong độ chính xác kép?
3. Với $n = 256$ và $n_0 = 32$, hãy tính giá trị của biểu thức trong ngoặc vuông của @eq:bks-strassen.
:::
