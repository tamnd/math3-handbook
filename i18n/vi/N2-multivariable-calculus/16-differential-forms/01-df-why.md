---
title: Vì sao cần dạng
source: content/N2-multivariable-calculus/16-differential-forms/01-df-why.md
source_hash: "13439e2c"
translator: agent
reviewed_by: ""
---

Bốn định lý của tập này có cùng một hình thức. Đây là bốn định lý đó, từ số chiều 1 đến số chiều 3:
$$ \begin{aligned} \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} &= f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) , \\ \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA &= \oint_{\partial D} P \, dx + Q \, dy , \\ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} &= \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} , \\ \iiint_E \operatorname{div} \mathbf{F} \, dV &= \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} . \end{aligned} $$ {#eq:df-four-theorems}
Đó là định lý gradient (@thm:gradient-theorem), định lý Green (@thm:green-general), định lý Stokes (@thm:stokes-surface) và định lý Gauss (@thm:gauss-general). Định lý cơ bản của giải tích, $\int_a^b G' = G(b) - G(a)$, là định lý gradient trên đường thẳng thực.

## Một khuôn mẫu

Trong mỗi dòng, vế trái lấy tích phân một đạo hàm trên một tập $M$ có số chiều $k$: một đường cong, một miền phẳng, một mặt hoặc một khối. Vế phải lấy tích phân đối tượng trước khi lấy đạo hàm trên biên $\partial M$, một tập có số chiều $k - 1$. Biên của một đường cong là cặp hai điểm mút của nó, và tích phân trên một cặp điểm là hiệu của hai giá trị. Điểm cuối được tính với dấu $+$ và điểm đầu với dấu $-$.

| $k$ | tập $M$ | biên $\partial M$ | đối tượng | đạo hàm của nó |
| --- | --- | --- | --- | --- |
| 1 | một đường cong | hai điểm | một hàm $f$ | $\nabla f$ |
| 2 | một miền phẳng | các đường cong đóng | một trường $(P, Q)$ | $Q_x - P_y$ |
| 2 | một mặt trong không gian | các đường cong đóng | một trường $\mathbf{F}$ | $\operatorname{curl} \mathbf{F}$ |
| 3 | một khối | các mặt kín | một trường $\mathbf{F}$ | $\operatorname{div} \mathbf{F}$ |

Bảng này che giấu một vấn đề. Cùng một trường $\mathbf{F}$ có đạo hàm $\operatorname{curl} \mathbf{F}$ ở dòng thứ ba và $\operatorname{div} \mathbf{F}$ ở dòng thứ tư. Sự khác nhau đến từ tích phân: ở dòng thứ ba ta lấy tích phân $\mathbf{F}$ dọc theo các đường cong, còn ở dòng thứ tư ta lấy tích phân nó qua các mặt. Vậy đối tượng đúng để lấy đạo hàm không phải là trường. Đó là biểu thức dưới dấu tích phân: $\mathbf{F} \cdot d\mathbf{r}$ trong trường hợp này và $\mathbf{F} \cdot d\mathbf{S}$ trong trường hợp kia.

Các biểu thức này là các dạng vi phân của chương này. Chương 12 đã viết tích phân đường dưới dạng $\int P \, dx + Q \, dy + R \, dz$, và biểu thức $P \, dx + Q \, dy + R \, dz$ là một dạng bậc 1. Thông lượng của $\mathbf{F} = (P, Q, R)$ sẽ là tích phân của một dạng bậc 2, viết là $P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy$, và một tích phân bội ba là tích phân của một dạng bậc 3, $f \, dx \wedge dy \wedge dz$. Một toán tử $d$ duy nhất, đạo hàm ngoài, thay thế gradient, rot và độ phân kỳ. Khi đó bốn định lý trở thành một:
$$ \int_M d\omega = \int_{\partial M} \omega . $$ {#eq:df-stokes-general}
Trong chương này, ta chứng minh @eq:df-stokes-general khi $M$ là ảnh của một hình lập phương $[0, 1]^k$ qua một ánh xạ trơn (@thm:stokes-cube).

## Dấu và số chiều

Các dạng có thêm hai ưu điểm. Ưu điểm thứ nhất là dấu. Trong một tích phân kép, $dx \, dy$ và $dy \, dx$ cho cùng một số theo định lý Fubini, và công thức đổi biến @eq:cov-formula có giá trị tuyệt đối $|\det J_{\boldsymbol{\Phi}}|$. Nhưng tích phân đường trong định lý Green phụ thuộc vào chiều của đường cong, và thông lượng phụ thuộc vào phía của mặt. Các dạng ghi nhận chiều: tích của các dạng thỏa mãn $dy \wedge dx = -dx \wedge dy$, và phép đổi biến cho các dạng có $\det J_{\boldsymbol{\Phi}}$ không có giá trị tuyệt đối (@sec:df-pullback).

Ưu điểm thứ hai là số chiều. Rot của một trường chỉ là một trường vectơ trong $\mathbb{R}^3$. Trong $\mathbb{R}^4$, cái tương tự của rot có sáu thành phần, mỗi thành phần ứng với một cặp trục tọa độ, và sáu không phải là bốn. Các dạng bậc $k$ trên $\mathbb{R}^n$ có $\binom{n}{k}$ thành phần, và $d$ dùng được trong mọi số chiều. Trong $\mathbb{R}^3$, các số này là 1, 3, 3 và 1. Đây là lý do mà hàm và trường vectơ mỗi loại xuất hiện hai lần trong bảng trên.

::: check chk:df-why
1. Viết định lý cơ bản của giải tích cho $G$ trên $[a, b]$ theo hình thức @eq:df-stokes-general. $M$, $\partial M$ cùng các dấu của nó, $\omega$ và $d\omega$ là gì?
2. Một dạng bậc 2 trên $\mathbb{R}^5$ có bao nhiêu thành phần? Với $n$ nào thì số thành phần của một dạng bậc 2 trên $\mathbb{R}^n$ bằng $n$?
:::
