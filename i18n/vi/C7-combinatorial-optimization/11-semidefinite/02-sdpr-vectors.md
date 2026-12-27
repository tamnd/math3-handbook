---
title: "Các số trở thành các vectơ"
source: content/C7-combinatorial-optimization/11-semidefinite/02-sdpr-vectors.md
source_hash: "da660d86"
translator: agent
reviewed_by: ""
---

## Bảng các tích trong

Ba vectơ đơn vị có các tích trong $v_1 \cdot v_2 = v_1 \cdot v_3 = v_2 \cdot v_3 = -\frac12$. Có các vectơ như vậy không? Có, trong mặt phẳng, với các góc 120 độ. Còn khi thay $-\frac12$ bằng $-\frac35$ thì sao? Giả sử có các vectơ như vậy. Tổng $s = v_1 + v_2 + v_3$ có bình phương độ dài $s \cdot s = 3 - 6 \cdot \frac35 < 0$, và điều này là không thể. Vậy một bảng các tích trong phải qua được một phép thử: không “bình phương độ dài” nào như thế là số âm.

::: proposition prop:sdpr-gram (Bảng các tích trong) {lean="none: Mathlib có Matrix.posSemidef_gram cho một chiều của phần 1; @exr:sdpr-lean-gram phát biểu nó"}
Cho $X$ là một ma trận thực đối xứng cỡ $n \times n$.

1. $X$ nửa xác định dương khi và chỉ khi có một số $d$ và các vectơ $v_1, \dots, v_n \in \mathbb{R}^d$ sao cho $x_{ij} = v_i \cdot v_j$ với mọi $i, j$.
2. Nếu $X$ nửa xác định dương, thì $d$ nhỏ nhất có thể là hạng của $X$.
:::

::: proof
Giả sử $x_{ij} = v_i \cdot v_j$, và gọi $V$ là ma trận cỡ $d \times n$ có các cột $v_1, \dots, v_n$. Khi đó $X = V^{\mathsf T} V$. Với mỗi $z \in \mathbb{R}^n$, ta có $z^{\mathsf T} X z = \lVert V z \rVert^2 \ge 0$, nên $X$ nửa xác định dương. Hạng của $X$ nhiều nhất bằng hạng của $V$, và hạng của $V$ nhiều nhất là $d$.

Ngược lại, giả sử $X$ nửa xác định dương và có hạng $r$. Theo định lý phổ (@thm:spectral-real), có các vectơ riêng trực chuẩn $q_1, \dots, q_n$ với $X = \sum_k \lambda_k q_k q_k^{\mathsf T}$. Các trị riêng ít nhất là 0, và đúng $r$ trị riêng trong số đó là dương, chẳng hạn $r$ trị riêng đầu tiên. Cho $v_i \in \mathbb{R}^r$ có các tọa độ $\sqrt{\lambda_k} \, q_k(i)$ với $k = 1, \dots, r$. Khi đó $v_i \cdot v_j = \sum_{k \le r} \lambda_k q_k(i) q_k(j) = x_{ij}$. Vậy $r$ chiều là đủ, và theo phần đầu của chứng minh, ít chiều hơn thì không đủ.
:::

Với một ma trận xác định dương, có một cách nhanh hơn các vectơ riêng: các cột của thừa số $R$ trong [[cholesky-factorization|phân tích Cholesky]] $X = R^{\mathsf T} R$ là các vectơ như vậy (@thm:cholesky). Nếu ta quay mọi vectơ cùng nhau, thì không tích trong nào thay đổi.

::: definition def:sdpr-vector-program (Bài toán quy hoạch vectơ) {lean="none: Mathlib không có bài toán tối ưu trên các bộ vectơ"}
Một **bài toán quy hoạch vectơ** yêu cầu tìm các vectơ $v_1, \dots, v_n \in \mathbb{R}^n$ làm cho một hàm tuyến tính của các tích trong của chúng lớn nhất hoặc nhỏ nhất, với điều kiện là các phương trình và bất đẳng thức tuyến tính giữa các tích trong của chúng:
$$ \max \sum_{i,j} c_{ij} \, v_i \cdot v_j \quad \text{với điều kiện} \quad \sum_{i,j} a^{(k)}_{ij} \, v_i \cdot v_j \le b_k \quad \text{với } k = 1, \dots, m , $$ {#eq:sdpr-vector-program}
trong đó một số dấu $\le$ có thể là $=$.
:::

Theo @prop:sdpr-gram, các tích trong $x_{ij} = v_i \cdot v_j$ chạy qua mọi ma trận nửa xác định dương. Số chiều $n$ là đủ, vì hạng của $X$ nhiều nhất là $n$. Vậy một bài toán quy hoạch vectơ là một bài toán quy hoạch nửa xác định cho ma trận $X$. Một bất đẳng thức cần thêm một số $s_k \ge 0$ lấp khoảng cách đến $b_k$, và ta đặt các số này trên đường chéo của một ma trận lớn hơn.

## Bài toán quy hoạch cho lát cắt lớn nhất

Với một đồ thị có các đỉnh $1, \dots, n$ và các trọng số $w_{ij}$ trên các cạnh, bài toán quy hoạch là
$$ \operatorname{sdp}(G, w) = \max \sum_{ij} w_{ij} \frac{1 - v_i \cdot v_j}{2} \quad \text{với điều kiện} \quad v_i \cdot v_i = 1 \quad \text{với } i = 1, \dots, n . $$ {#eq:sdpr-cut-program}
Tổng chạy trên các cạnh, mỗi cạnh một lần. Giá trị lớn nhất đạt được. Viết theo $X$, tập chấp nhận được là một tập ma trận có $x_{ii} = 1$ và mọi $\lvert x_{ij} \rvert \le 1$. Nó bị chặn, và nó đóng vì các điều kiện $z^{\mathsf T} X z \ge 0$ là đóng. Vậy hàm mục tiêu liên tục có giá trị lớn nhất (@thm:extreme-value-rn).

Ma trận Laplace có trọng số $L$ làm cho bài toán quy hoạch ngắn hơn. Nó có *bậc có trọng số* $d_i = \sum_j w_{ij}$ trên đường chéo và $-w_{ij}$ ở ngoài đường chéo, trong đó $w_{ij} = 0$ nếu $ij$ không là cạnh. Nếu khai triển các bình phương, ta thấy
$$ \sum_{ij} w_{ij} \frac{1 - v_i \cdot v_j}{2} = \frac14 \sum_{ij} w_{ij} \lVert v_i - v_j \rVert^2 = \frac14 \sum_{i,j = 1}^{n} l_{ij} \, v_i \cdot v_j = \frac14 \langle L, X \rangle . $$ {#eq:sdpr-laplacian}
Hai tổng đầu chạy trên các cạnh, và tổng thứ ba chạy trên mọi cặp chỉ số.

Với $n = 3$, ma trận $X$ chỉ có ba số tự do, $x_{12}$, $x_{13}$ và $x_{23}$. Vậy ta có thể vẽ mọi ma trận chấp nhận được thành một vật thể trong không gian, xem @fig:sdpr-elliptope.

::: figure fig:sdpr-elliptope {fig=c7-sdpr-elliptope width=0.72}
Vật thể gồm các ma trận nửa xác định dương cỡ $3 \times 3$ có các số 1 trên đường chéo, theo các tọa độ $x_{12}$, $x_{13}$, $x_{23}$. Bốn điểm được đánh dấu là các ma trận của các cách chia ba đỉnh, chẳng hạn $(1, 1, 1)$ nếu cả ba đỉnh ở cùng nhau. Chúng là các điểm cực biên của vật thể, và sáu đoạn thẳng giữa chúng nằm trên mặt của nó. Phần cong của mặt này còn có vô hạn điểm cực biên khác.
:::

Một hàm tuyến tính trên vật thể này đạt giá trị lớn nhất trên mặt của nó. Nếu chỉ các điểm trên phần cong đạt giá trị đó, thì cận lớn hơn mọi lát cắt.

::: example ex:sdpr-triangle (Tam giác)
Ba đỉnh, mọi trọng số bằng 1. Với mọi vectơ đơn vị, $0 \le \lVert v_1 + v_2 + v_3 \rVert^2 = 3 + 2 (v_1 \cdot v_2 + v_1 \cdot v_3 + v_2 \cdot v_3)$. Vậy tổng của ba tích trong ít nhất là $-\frac32$, và giá trị của bài toán quy hoạch nhiều nhất là $\frac12 (3 + \frac32) = \frac94$. Các vectơ có góc 120 độ đạt được giá trị này. Lát cắt lớn nhất có 2 cạnh, nên thương là $\frac89$.
:::

## Bài toán đối ngẫu

Chứng minh cho tam giác là một tổng các bình phương. Bài toán đối ngẫu tìm chứng minh tốt nhất thuộc loại này. Với các số $y_1, \dots, y_n$, gọi $\operatorname{Diag}(y)$ là ma trận có các số này trên đường chéo và các số 0 ở ngoài. Bài toán đối ngẫu của @eq:sdpr-cut-program là
$$ \min \sum_{i=1}^{n} y_i \quad \text{với điều kiện} \quad \operatorname{Diag}(y) - \tfrac14 L \succeq 0 . $$ {#eq:sdpr-cut-dual}

::: proposition prop:sdpr-cut-duality (Hai bài toán quy hoạch cho lát cắt lớn nhất) {lean="none: Mathlib không có tính đối ngẫu cho các bài toán quy hoạch nửa xác định"}
Cho $w$ là các trọng số thực trên các cạnh của một đồ thị.

1. Nếu $y$ chấp nhận được cho @eq:sdpr-cut-dual, thì $\operatorname{opt} \le \operatorname{sdp}(G, w) \le \sum_i y_i$.
2. Cả hai bài toán quy hoạch có các điểm chấp nhận được ngặt. Cả hai có nghiệm tối ưu, và các giá trị của chúng bằng nhau.
3. Nếu $v_1, \dots, v_n$ và $y$ là tối ưu, thì $y_i = \frac14 \bigl( d_i + \lVert s_i \rVert \bigr)$, trong đó $s_i = \sum_j w_{ij} v_j$ là tổng có trọng số của các vectơ của các đỉnh kề.
:::

::: proof
*Phần 1.* Các dấu $x_i = \pm 1$ của một lát cắt là các vectơ đơn vị trong một chiều, nên $\operatorname{opt} \le \operatorname{sdp}(G, w)$. Đặt $M = \operatorname{Diag}(y) - \frac14 L$, và cho $v_1, \dots, v_n$ là các vectơ đơn vị có các tọa độ $v_i(k)$. Khi đó
$$ \sum_i y_i - \frac14 \sum_{i,j} l_{ij} \, v_i \cdot v_j = \sum_{i,j} m_{ij} \, v_i \cdot v_j = \sum_{k} \sum_{i,j} m_{ij} \, v_i(k) v_j(k) \ge 0 , $$ {#eq:sdpr-weak}
vì mỗi tổng bên trong là giá trị của dạng toàn phương của $M$ tại một vectơ.

*Phần 2.* Ma trận $X = I$ xác định dương và có các số 1 trên đường chéo: mọi vectơ trực giao với nhau. Trong bài toán đối ngẫu, cho mọi $y_i$ bằng cùng một số lớn hơn $\frac14 \lambda_{\max}(L)$. Khi đó các trị riêng của $M$ là dương. Phần còn lại là @thm:ipm-sdp-duality, trong đó bài toán cực đại hóa của ta là bài toán cực tiểu hóa với ma trận $-\frac14 L$.

*Phần 3.* Bây giờ vế trái của @eq:sdpr-weak bằng 0. Vậy với mỗi $k$, dạng toàn phương của $M \succeq 0$ có giá trị 0 tại vectơ $(v_1(k), \dots, v_n(k))$, và do đó $M$ biến vectơ này thành 0. Hàng $i$ của các phương trình này nói rằng $(y_i - \frac14 d_i) v_i + \frac14 s_i = 0$. Số $y_i - \frac14 d_i$ là một phần tử trên đường chéo của $M$, nên nó ít nhất là 0. Lấy độ dài thì được $y_i - \frac14 d_i = \frac14 \lVert s_i \rVert$.
:::

Phần 3 có một ý nghĩa hình học. Trong một nghiệm tối ưu, mỗi vectơ chỉ đúng theo hướng ngược với tổng có trọng số của các vectơ kề, nếu tổng này khác 0. Mục 11.9 xây dựng một chương trình giải và một chứng chỉ từ điều này.

Với tam giác, $d_i = 2$, và $s_i = v_j + v_k = -v_i$ có độ dài 1. Vậy $y_i = \frac34$ với cả ba đỉnh, và tổng là $\frac94$.

::: check chk:sdpr-vectors
1. Viết các số 1, 1, 1 trên đường chéo và $x_{12} = 1$, $x_{13} = 0$. Các số $x_{23}$ nào cho một bảng các tích trong?
2. Một đồ thị có một cạnh duy nhất với trọng số 5. Đưa ra một nghiệm tối ưu của bài toán quy hoạch và một nghiệm tối ưu của bài toán đối ngẫu.
3. “Cực đại hóa số nhỏ nhất trong các số $\lVert v_i - v_j \rVert^2$ với $i \neq j$, trên các vectơ đơn vị” có phải là một bài toán quy hoạch vectơ không? Nếu bạn cần một ẩn số mới, hãy nói cách viết nó.
4. Thêm điều kiện $v_1 \cdot v_2 = 1$ vào @eq:sdpr-cut-program. Điều kiện này có nghĩa gì với lát cắt?
:::
