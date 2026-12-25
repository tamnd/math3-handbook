---
title: "Bình phương tối thiểu làm bài toán thử"
source: content/C4-optimization/06-gradient-descent/04-gdes-least-squares.md
source_hash: "5f530597"
translator: agent
reviewed_by: ""
---

Bài toán bình phương tối thiểu là bài toán thử cho phần còn lại của C4. Các hằng số $L$ và $\mu$ của nó là bình phương của các giá trị kỳ dị, nên các tốc độ ở @sec:gdes-convex và @sec:gdes-strong cho dự đoán chính xác. Nó cũng cho thấy một hiện tượng mới: trên dữ liệu có nhiễu, các điểm lặp trước hết đến gần nghiệm đúng rồi đi ra xa, nên dừng sớm cho một đáp số tốt hơn điểm cực tiểu chính xác.

## Các hằng số

Cho $A$ là một ma trận $m \times n$ và $b \in \mathbb{R}^m$, và đặt
$$ f(x) = \frac12 \lVert Ax - b \rVert^2 , \qquad \nabla f(x) = A^{\mathsf T} (Ax - b) , \qquad \nabla^2 f(x) = A^{\mathsf T} A . $$ {#eq:gdes-ls}
Các điểm cực tiểu của $f$ là các [[least-squares-solution|nghiệm bình phương tối thiểu]] của $Ax = b$. Cho $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_n \ge 0$ là các [[singular-value|giá trị kỳ dị]] của $A$, với $\sigma_i = 0$ khi $i > m$ nếu $m < n$.

::: proposition prop:gdes-least-squares-constants (Các hằng số của bình phương tối thiểu) {lean="none: chứng minh cần giá trị kỳ dị của ma trận, mà Mathlib không liên hệ với các hằng số trơn"}
Hàm $f$ của @eq:gdes-ls là lồi và L-trơn với $L = \sigma_1^2$, và đây là $L$ nhỏ nhất như vậy. Nó lồi mạnh khi và chỉ khi $A$ có hạng $n$, và khi đó môđun tốt nhất là $\mu = \sigma_n^2$, nên
$$ \kappa = \frac{L}{\mu} = \Big( \frac{\sigma_1}{\sigma_n} \Big)^2 . $$
:::

::: proof
Ma trận Hesse $A^{\mathsf T} A$ không phụ thuộc vào $x$. Theo phân tích giá trị kỳ dị (@thm:svd), $A = U \Sigma V^{\mathsf T}$ với $U$ và $V$ trực giao, nên $A^{\mathsf T} A = V (\Sigma^{\mathsf T} \Sigma) V^{\mathsf T}$, và các trị riêng của $A^{\mathsf T} A$ là $\sigma_1^2, \dots, \sigma_n^2$. Do đó $\sigma_n^2 I \preceq A^{\mathsf T} A \preceq \sigma_1^2 I$, và các vectơ riêng $v_1$ và $v_n$ cho thấy không cận nào làm tốt hơn được. Vậy $f$ lồi, và @prop:cvxf-hessian-bounds cho $L = \sigma_1^2$. Nếu hạng bằng $n$ thì $\sigma_n > 0$ và cùng mệnh đề đó cho $\mu = \sigma_n^2$. Nếu hạng nhỏ hơn $n$ thì có $v \ne 0$ với $Av = 0$. Khi đó $f(x + sv) = f(x)$ với mọi $s$, nên $f$ là hằng trên một đường thẳng, còn một hàm lồi mạnh thì không như vậy.
:::

Với $A$ vuông khả nghịch, tỉ số $\sigma_1 / \sigma_n$ là [[condition-number|số điều kiện]] $\kappa(A)$, nên số điều kiện của $f$ là $\kappa(A)^2$. Theo @cor:gdes-iteration-count, $\kappa(A) = 10^3$ có nghĩa là khoảng $2.3 \cdot 10^6$ bước cỡ $1/L$ cho mỗi chữ số thập phân.

Số hạng phạt ridge cộng thêm $\frac{\lambda}{2} \lVert x \rVert^2$ với $\lambda > 0$:
$$ f_\lambda(x) = \frac12 \lVert Ax - b \rVert^2 + \frac{\lambda}{2} \lVert x \rVert^2 , \qquad \nabla^2 f_\lambda = A^{\mathsf T} A + \lambda I . $$ {#eq:gdes-ridge}
Các trị riêng của ma trận Hesse tăng thêm $\lambda$, nên $f_\lambda$ lồi mạnh với mọi $A$, với
$$ \kappa = \frac{\sigma_1^2 + \lambda}{\sigma_n^2 + \lambda} \le 1 + \frac{\sigma_1^2}{\lambda} . $$
Một $\lambda$ lớn hơn cho tốc độ tốt hơn nhưng cho điểm cực tiểu xa các nghiệm bình phương tối thiểu hơn.

Hàm `LeastSquares` của gói `gradient` tính $\nabla f(x)$ dưới dạng $A^{\mathsf T} r$ với phần dư $r = Ax - b$. Mỗi bước tốn một phép nhân với $A$ và một phép nhân với $A^{\mathsf T}$, và ma trận $A^{\mathsf T} A$ không bao giờ được lập ra.

## Phép lặp Landweber

Với một bước cố định $t$, phương pháp hạ gradient trên @eq:gdes-ls là
$$ x_{k+1} = x_k - t A^{\mathsf T} (A x_k - b) . $$ {#eq:gdes-landweber}
Đây là [phép lặp Landweber]{.idx}, mà L. Landweber đã nghiên cứu năm 1951 cho các phương trình tích phân loại một [@landweber1951].

Phân tích giá trị kỳ dị giải @eq:gdes-landweber ở dạng đóng. Cho $r$ là hạng của $A$, và viết $A = \sum_{i = 1}^{r} \sigma_i u_i v_i^{\mathsf T}$ với $u_1, \dots, u_r$ trực chuẩn trong $\mathbb{R}^m$ và một cơ sở trực chuẩn $v_1, \dots, v_n$ của $\mathbb{R}^n$. Đặt $z_i = v_i^{\mathsf T} x$ và $c_i = u_i^{\mathsf T} b$. Với $i \le r$ ta có $v_i^{\mathsf T} A^{\mathsf T} (Ax - b) = \sigma_i (\sigma_i z_i - c_i)$, và với $i > r$ vectơ $v_i$ nằm trong không gian không của $A$, nên $v_i^{\mathsf T} A^{\mathsf T} = (A v_i)^{\mathsf T} = 0$. Trong các tọa độ này, phép lặp tách thành $n$ phép lặp vô hướng:
$$ z_{k+1, i} - \frac{c_i}{\sigma_i} = (1 - t \sigma_i^2) \Big( z_{k, i} - \frac{c_i}{\sigma_i} \Big) \quad (i \le r) , \qquad z_{k+1, i} = z_{k, i} \quad (i > r) . $$
Từ $x_0 = 0$ ta được
$$ x_k = \sum_{i = 1}^{r} \varphi_i^{(k)} \, \frac{u_i^{\mathsf T} b}{\sigma_i} \, v_i , \qquad \varphi_i^{(k)} = 1 - (1 - t \sigma_i^2)^k . $$ {#eq:gdes-filter}
Cho $0 < t < 2 / \sigma_1^2 = 2/L$. Khi đó $\lvert 1 - t \sigma_i^2 \rvert < 1$ với mọi $i \le r$, nên mỗi $\varphi_i^{(k)}$ dần tới $1$, và $x_k$ dần tới $\sum_{i \le r} (u_i^{\mathsf T} b / \sigma_i) v_i = A^{+} b$. Theo @thm:pseudoinverse, đây là nghiệm bình phương tối thiểu có chuẩn nhỏ nhất, nghiệm cho bởi [[pseudoinverse|giả nghịch đảo]]. Điều này cũng đúng khi hạng nhỏ hơn $n$, vì các điểm lặp nằm trong không gian sinh bởi $v_1, \dots, v_r$.

Với $t \le 1/L$, mọi hệ số đều nằm trong $[0, 1]$, và tổng @eq:gdes-filter là một nghiệm được lọc theo nghĩa của C3 (@eq:svdc-filtered), còn các số $\varphi_i^{(k)}$ là các hệ số lọc của nó. Khi $t \sigma_i^2 k$ nhỏ, $\varphi_i^{(k)} \approx k t \sigma_i^2$; khi nó lớn, $\varphi_i^{(k)} \approx 1$. Số hạng phạt ridge @eq:gdes-ridge cho các hệ số lọc $\sigma_i^2 / (\sigma_i^2 + \lambda)$ (@thm:svdc-filter, với $\lambda^2$ thay cho $\lambda$), với cùng hai chế độ và chỗ chuyển tại $\sigma_i^2 = \lambda$. Vậy $k$ bước tác động gần giống số hạng phạt ridge với $\lambda = 1/(tk)$: số bước là một tham số chính quy hóa [@hansen2010].

## Dừng sớm

Giả sử dữ liệu đến từ một nghiệm đúng $\bar x$ kèm một sai số: $b = A \bar x + e$. Với $A$ vuông khả nghịch,
$$ A^{-1} b = \bar x + \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} e}{\sigma_i} \, v_i . $$
Khi có những $\sigma_i$ rất nhỏ, nghiệm chính xác là vô dụng. Các hệ số lọc của @eq:gdes-filter giữ các thành phần này lại: số hạng nhiễu của thành phần $i$ trong $x_k$ có độ lớn $\varphi_i^{(k)} \lvert u_i^{\mathsf T} e \rvert / \sigma_i$, và theo bất đẳng thức Bernoulli $\varphi_i^{(k)} \le k t \sigma_i^2$, nên độ lớn này không quá $k t \sigma_i \lvert u_i^{\mathsf T} e \rvert$. Các điểm lặp đầu khớp các thành phần có $\sigma_i$ lớn, và chỉ nhận các thành phần có $\sigma_i$ nhỏ sau khoảng $1/(t \sigma_i^2)$ bước. Sai số $\lVert x_k - \bar x \rVert$ giảm trước rồi tăng sau. Hành vi này được gọi là [bán hội tụ]{.idx}.

Ta thử điều này trên ma trận Hilbert $H$ cấp $10$, với các phần tử $h_{ij} = 1/(i + j - 1)$. Các giá trị kỳ dị của nó là các trị riêng của nó, từ $\sigma_1 = 1.7519$ xuống đến $\sigma_{10} = 1.09 \cdot 10^{-13}$, nên $\kappa \approx 2.6 \cdot 10^{26}$ và @thm:gdes-strong-rate không cho điều gì hữu ích. Cho $\bar x = (1, \dots, 1)$ và $b = H \bar x + e$ với $e_i = 0.01 (-1)^{i + 1} \lVert H \bar x \rVert / \sqrt{10}$, một sai số một phần trăm. Nghiệm chính xác $H^{-1} b$ có sai số $\lVert H^{-1} b - \bar x \rVert \approx 2.9 \cdot 10^{11}$.

Phương pháp hạ gradient với $t = 1/L$ từ $x_0 = 0$ làm tốt hơn nhiều. Sai số là $\sqrt{10}$ tại $k = 0$, $1.23$ tại $k = 10$ và $0.339$ tại $k = 1000$, nhỏ nhất, $0.191$, tại $k = 2949$, rồi tăng lên $1.16$ tại $k = 10^5$ và $4.77$ tại $k = 10^6$ (`TestSemiconvergence`). @fig:gdes-least-squares (a) vẽ sai số, và ô (b) giải thích nó. Tại $k = 2949$ hệ số lọc vượt qua $\frac12$ gần $\sigma = \sigma_1 \sqrt{(\log 2)/k} \approx 0.027$, nên chỉ ba giá trị kỳ dị lớn nhất, $1.75$, $0.343$ và $0.0357$, được khớp. Bảy thành phần còn lại chủ yếu mang nhiễu và bị giữ lại. Sau $10^6$ bước, chỗ cắt ở gần $0.0015$, và thêm một thành phần nhiễu đã đi vào.

::: figure fig:gdes-least-squares {fig=c4-gdes-least-squares width=0.95}
Phương pháp hạ gradient với bước $1/L$ trên $\frac12 \lVert Hx - b \rVert^2$, trong đó $H$ là ma trận Hilbert cấp $10$ và $b$ có sai số một phần trăm. (a) Sai số $\lVert x_k - \bar x \rVert$ theo $k$ trên thang lôgarit. (b) Hệ số lọc $\varphi(\sigma) = 1 - (1 - \sigma^2/L)^k$ với $k = 10$, $2949$ và $10^6$, có các chấm tại mười giá trị kỳ dị của $H$ cho $k = 2949$.
:::

Trong thực hành, $\bar x$ không được biết, và một quy tắc phải chọn lúc dừng từ dữ liệu. Giả sử biết độ lớn $\delta$ của sai số $e$. [Nguyên lý độ lệch]{.idx} dừng tại $k$ đầu tiên có $\lVert A x_k - b \rVert \le \tau \delta$, với một $\tau$ cố định lớn hơn $1$ một chút. Khớp dữ liệu sát hơn mức nhiễu là vô ích. Hansen mô tả quy tắc này và các quy tắc khác [@hansen2010]. @sec:gdes-link-c1 so sánh phép lặp Landweber với các phương pháp cho hệ phương trình chuẩn.

::: check chk:gdes-least-squares
Cho $A = \operatorname{diag}(2, \frac12)$ và $b = (2, 1)$. Tìm $L$, $\mu$ và $\kappa$ cho $f(x) = \frac12 \lVert Ax - b \rVert^2$, và điểm cực tiểu. Chạy phép lặp Landweber với $t = 1/L$ từ $x_0 = 0$ ở dạng đóng. Sau bao nhiêu bước thì tọa độ thứ hai đạt ít nhất một nửa giới hạn của nó?
:::
