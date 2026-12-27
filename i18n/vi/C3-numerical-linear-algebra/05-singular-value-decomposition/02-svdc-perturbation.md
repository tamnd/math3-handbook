---
title: SVD dưới nhiễu
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/02-svdc-perturbation.md
source_hash: "cd4a3c84"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận thực cỡ $m \times n$ với $m \ge n$ và các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n \ge 0$, và viết $\sigma_i(A)$ khi cần nói rõ ma trận. SVD tồn tại (@thm:svd), với $A v_i = \sigma_i u_i$ và $A^{\mathsf T} u_i = \sigma_i v_i$. Các chuẩn là $\lVert A \rVert_2 = \sigma_1$ và $\lVert A \rVert_F^{2} = \sum \sigma_i^{2}$ (@thm:norm-sigma). Tổng cắt cụt $A_k$ là xấp xỉ tốt nhất có hạng $k$ (@thm:eckart-young). Bất đẳng thức Weyl @lem:weyl-singular chặn $\sigma_{i + j - 1}(X + Y)$ bởi $\sigma_i(X) + \sigma_j(Y)$.

## Một ma trận đối xứng có các trị riêng là các giá trị kỳ dị

::: proposition prop:svdc-jordan-wielandt (Ma trận Jordan-Wielandt)
Ma trận đối xứng cấp $m + n$
$$ J(A) = \begin{pmatrix} 0 & A \\ A^{\mathsf T} & 0 \end{pmatrix} $$ {#eq:svdc-jw}
có các trị riêng $\pm \sigma_1, \dots, \pm \sigma_n$ và $m - n$ số không. Các vectơ riêng ứng với $\pm \sigma_i$ là $(u_i, \pm v_i)/\sqrt{2}$, và các vectơ riêng ứng với các số không là $(u_j, 0)$ với $j > n$, trong đó $u_j$ lấy từ SVD đầy đủ.
:::

::: lean prop:svdc-jordan-wielandt
:::

Chứng minh chỉ cần nhân ra (@exr:svdc-jordan-wielandt). Mệnh đề này biến các câu hỏi về giá trị kỳ dị thành các câu hỏi về trị riêng của ma trận đối xứng, nơi A2 và C1 đã có câu trả lời.

## Các giá trị kỳ dị có điều kiện tốt

::: theorem thm:svdc-perturbation (Nhiễu của các giá trị kỳ dị) {lean="none: Mathlib không có các giá trị kỳ dị của ma trận chữ nhật theo thứ tự giảm dần, và chứng minh dùng đặc trưng minimax, mà Mathlib không có"}
Cho $A$ và $E$ là các ma trận thực cỡ $m \times n$. Với $i = 1, \dots, \min(m, n)$,
$$ \lvert \sigma_i(A + E) - \sigma_i(A) \rvert \le \lVert E \rVert_2 . $$ {#eq:svdc-weyl}
:::

::: proof
Giả sử $m \ge n$; nếu không thì chuyển vị. Ánh xạ $J$ của @eq:svdc-jw là tuyến tính, nên $J(A + E) = J(A) + J(E)$. Theo @prop:svdc-jordan-wielandt, các trị riêng của $J(A)$ xếp theo thứ tự giảm dần bắt đầu bằng $\sigma_1(A) \ge \dots \ge \sigma_n(A) \ge 0$, và mọi trị riêng còn lại đều không quá 0. Vậy trị riêng lớn thứ $i$ của $J(A)$ là $\sigma_i(A)$ với $i \le n$, và điều tương tự đúng cho $A + E$. Ngoài ra $\lVert J(E) \rVert_2 = \sigma_1(E) = \lVert E \rVert_2$, vì các trị riêng của $J(E)$ là $\pm \sigma_i(E)$ và các số không. Định lý Weyl (@cor:man-weyl) cho các ma trận đối xứng $J(A)$ và $J(E)$ cho ta khẳng định.
:::

Cận này là tuyệt đối: nó cho phép mọi giá trị kỳ dị dịch đi cùng một lượng. Các giá trị kỳ dị lớn được xác định với độ chính xác tương đối cao, còn một giá trị kỳ dị nằm dưới $\lVert E \rVert_2$ có thể bằng không. Một SVD ổn định ngược tính SVD chính xác của $A + E$ với $\lVert E \rVert_2$ là một bội vừa phải của $u \lVert A \rVert_2$. Vậy nó tìm mỗi $\sigma_i$ với sai số khoảng $u \sigma_1$, và đây chính là mức mà tại đó các giá trị trong @fig:svdc-opening chững lại.

@fig:svdc-perturbation cho thấy một trường hợp điển hình: cận được thỏa mãn và còn dư khá nhiều.

::: figure fig:svdc-perturbation {fig=c3-svdc-perturbation width=0.9}
Các giá trị kỳ dị của một ma trận $A$ cỡ $8 \times 6$ với $\sigma(A) = (4, 3.2, 3, 1.5, 0.8, 0.3)$ (các chấm đen) và của $A + E$ với một $E$ ngẫu nhiên có chuẩn $\lVert E \rVert_2 = 0.25$ (các chấm màu nhấn). Mỗi $\sigma_i(A + E)$ nằm trong khoảng $\sigma_i(A) \pm 0.25$ (xám) của @thm:svdc-perturbation. Thay đổi lớn nhất là 0.095.
:::

Với nhiều mục đích, một cận cho mọi thay đổi gộp lại thì tốt hơn. Nhắc lại rằng một chuẩn là [[unitarily-invariant-norm|bất biến unita]] khi $\lVert Q A Z \rVert = \lVert A \rVert$ với mọi ma trận trực giao $Q$ và $Z$.

::: theorem thm:svdc-mirsky (Mirsky) {lean="none: phát biểu áp dụng cho mọi chuẩn bất biến unita và dựa trên các hàm cỡ đối xứng, và Mathlib không có các hàm này, cũng không có giá trị kỳ dị được sắp thứ tự"}
Cho $\Sigma(A)$ là ma trận cỡ $m \times n$ có $\sigma_1(A), \dots, \sigma_p(A)$ trên đường chéo, $p = \min(m, n)$. Với mọi chuẩn bất biến unita, $\lVert \Sigma(A + E) - \Sigma(A) \rVert \le \lVert E \rVert$. Với chuẩn Frobenius,
$$ \sum_{i = 1}^{p} \bigl( \sigma_i(A + E) - \sigma_i(A) \bigr)^{2} \le \lVert E \rVert_F^{2} . $$ {#eq:svdc-mirsky}
:::

Mirsky đã chứng minh định lý này năm 1960 [@mirsky1960]. Chương 6 suy ra trường hợp Frobenius từ định lý Hoffman-Wielandt cho ma trận đối xứng, áp dụng cho @eq:svdc-jw. Trong @fig:svdc-perturbation, vế trái của @eq:svdc-mirsky nhỏ hơn $0.16^{2}$, còn $\lVert E \rVert_F \approx 0.40$.

## Các vectơ kỳ dị phụ thuộc vào khoảng cách

Trong @fig:svdc-perturbation, các giá trị $\sigma_2 = 3.2$ và $\sigma_3 = 3$ chỉ cách nhau 0.2, nhỏ hơn $\lVert E \rVert_2$. Các vectơ $v_2$ và $v_3$ của $A + E$ tạo với các vectơ tương ứng của $A$ những góc từ 16 tới 18 độ, trong khi các $v_i$ khác quay ít hơn 6 độ. Cái mà nhiễu giữ lại là mặt phẳng của $v_2$ và $v_3$: không gian sinh bởi $v_1, v_2, v_3$ chỉ quay 2.5 độ.

Định lý Wedin [@wedin1972] làm rõ điều này. Cho $V_k$ và $\tilde V_k$ chứa $k$ vectơ kỳ dị phải đầu tiên của $A$ và của $A + E$, và $U_k$, $\tilde U_k$ chứa các vectơ kỳ dị trái. Nếu $\delta = \sigma_k(A + E) - \sigma_{k + 1}(A) > 0$, thì sin của các góc giữa không gian sinh bởi $V_k$ và bởi $\tilde V_k$, và giữa không gian sinh bởi $U_k$ và bởi $\tilde U_k$, không quá $\lVert E \rVert_2 / \delta$. Với $k = 3$ trong hình, cận là $0.25 / (\sigma_3(A + E) - 1.5) = 0.25 / 1.496 < 0.17$. Một $v_i$ đơn lẻ được xác định tốt đến mức mà khoảng cách quanh $\sigma_i$ cho phép, còn một cụm các giá trị gần nhau chỉ xác định không gian con của nó.

::: check chk:svdc-perturbation
1. Một ma trận có $\sigma_n = 10^{-10}$, và một chương trình ổn định ngược tính SVD của nó với $\lVert E \rVert_2 \le 10^{-15}$. Giá trị $\sigma_n$ tính được có ít nhất bao nhiêu chữ số đúng?
2. Các trị riêng của $J(A)$ với $A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$ là gì?
3. Vì sao $v_2$ có thể quay một góc lớn trong khi $\sigma_2$ gần như không dịch chuyển?
:::
