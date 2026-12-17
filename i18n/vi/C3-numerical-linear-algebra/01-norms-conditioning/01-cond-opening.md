---
title: Vì sao cần tính điều kiện
source: content/C3-numerical-linear-algebra/01-norms-conditioning/01-cond-opening.md
source_hash: "013da71c"
translator: agent
reviewed_by: ""
---

Cho $\delta > 0$ và cho $A$ là ma trận có các hàng $(1, 1)$ và $(1, 1 + \delta)$. Định thức của nó là $\delta$, và
$$ A^{-1} = \frac{1}{\delta} \begin{bmatrix} 1 + \delta & -1 \\ -1 & 1 \end{bmatrix} . $$ {#eq:cond-opening-inverse}
Tổng hàng lớn nhất của $|A|$ là $2 + \delta$, và của $|A^{-1}|$ là $(2 + \delta)/\delta$. Vậy theo @prop:man-norm-formulas
$$ \kappa_\infty(A) = \lVert A \rVert_\infty \, \lVert A^{-1} \rVert_\infty = \frac{(2 + \delta)^2}{\delta} . $$ {#eq:cond-opening-kappa}
Với $\delta = 10^{-10}$, số này là $4.0000000004 \cdot 10^{10}$. Phép thử `TestOpening` của gói `norms` tính nó một cách chính xác.

## Số điều kiện nói gì

Nghiệm của $Ax = b$ là $x_2 = (b_2 - b_1)/\delta$ và $x_1 = b_1 - x_2$. Với $b = (2, 2 + \delta)$ nghiệm là $(1, 1)$, và với $b = (2, 2 + 2\delta)$ nghiệm là $(0, 2)$. Dữ liệu thay đổi một lượng $\lVert \Delta b \rVert_\infty / \lVert b \rVert_\infty = \delta/(2 + \delta) \approx 5 \cdot 10^{-11}$, còn nghiệm thay đổi một lượng $\lVert \Delta x \rVert_\infty / \lVert x \rVert_\infty = 1$. Tỉ số là khoảng $2 \cdot 10^{10}$, một nửa của $\kappa_\infty(A)$.

Máy tính thậm chí không lưu được bài toán này một cách chính xác. Trong độ chính xác kép, phần tử $1 + 10^{-10}$ được làm tròn với sai số tương đối tới $u = 2^{-53} \approx 1.1 \cdot 10^{-16}$. Theo định lý nhiễu của A2 (@thm:man-perturbation), riêng việc làm tròn này đã có thể làm $x$ thay đổi một lượng tương đối gần $\kappa_\infty(A) \, u \approx 4.4 \cdot 10^{-6}$. Vậy không phương pháp nào có thể hứa hẹn nhiều hơn năm hay sáu chữ số đúng cho hệ này. Một phương pháp cho năm chữ số đã làm xong việc của nó. Một phương pháp không cho chữ số nào là đã thất bại, và số điều kiện cho phép ta phân biệt hai trường hợp đó.

Đây là cách dùng chính của tính điều kiện trong cuốn sách này. Mỗi chương sau chứng minh rằng một thuật toán là ổn định ngược: nó tính đáp số chính xác của một bài toán có dữ liệu bị thay đổi vài đơn vị $u$. Khi đó số điều kiện biến sai số ngược thành một cận cho sai số của đáp số:
$$ \text{sai số thuận} \lesssim \text{số điều kiện} \times \text{sai số ngược} . $$ {#eq:cond-rule-of-thumb}
C1 đã phát biểu quy tắc này cho hàm một biến (@def:flp-condition-number). Ở đây ta làm cho nó chính xác với hệ tuyến tính, với tích và với nghịch đảo. Chương 6 làm điều tương tự cho trị riêng.

## Kế hoạch của cuốn sách

Cuốn sách có năm phần.

1. Tính điều kiện và làm tròn (Chương 1 và 2): chuẩn và số điều kiện, và phân tích sai số của các phép toán cơ bản của đại số tuyến tính trong dấu phẩy động.
2. Các phép phân tích (Chương 3 đến 5): LU và Cholesky với chọn trụ và ước lượng số điều kiện, QR và bình phương tối thiểu, và việc tính phân tích giá trị kỳ dị.
3. Trị riêng (Chương 6 và 7): lý thuyết nhiễu của trị riêng và không gian con bất biến, và thuật toán QR với phép dịch.
4. Ma trận thưa và phép lặp cổ điển (Chương 8 và 9): các phương pháp trực tiếp giữ lại các số không, và các phương pháp Jacobi, Gauss-Seidel và SOR với lý thuyết của Young.
5. Phương pháp không gian con Krylov (Chương 10 đến 13): Arnoldi và Lanczos, GMRES, gradient liên hợp và tiền điều kiện.

Cột mốc của cuốn sách nằm ở Chương 12. C1 đã chứng minh rằng gradient liên hợp giảm sai số trong chuẩn năng lượng ít nhất với hệ số $2\sigma^k$ sau $k$ bước, với $\sigma = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$. Chương 12 giải chính xác bài toán đứng sau cận này: trong mọi đa thức $p$ bậc $k$ với $p(0) = 1$, đa thức nào nhỏ nhất trên một khoảng $[a, b]$ với $0 < a$? Đáp số là một đa thức Chebyshev được chia tỉ lệ, và nó cho cận của C1 với hằng số tốt nhất. Số điều kiện $\kappa = b/a$ của chương này là con số điều khiển nó.

::: check chk:cond-opening
1. Tìm $\kappa_\infty(A)$ với $\delta = 1$, và giải $Ax = b$ với $b = (2, 3)$ và $b = (2, 4)$.
2. Với những $\delta > 0$ nào thì $\kappa_\infty(A) \le 10$?
3. Một hệ có $\kappa_\infty(A) = 10^{12}$ và dữ liệu của nó được lưu trong độ chính xác kép. Một phương pháp có thể hứa hẹn bao nhiêu chữ số đúng?
:::
