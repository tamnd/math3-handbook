---
title: Định lý Cayley-Hamilton
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/04-minp-cayley-hamilton.md
source_hash: "cf65264a"
translator: agent
reviewed_by: ""
---

Phép đếm số chiều của mục trước cho một đa thức triệt tiêu có bậc nhiều nhất $n^2$. Sự thật tốt hơn nhiều: đa thức đặc trưng $\chi_A(x) = \det(xI - A)$, có bậc $n$, triệt tiêu $A$.

::: theorem thm:minp-cayley-hamilton (Cayley-Hamilton)
Với mọi ma trận $A$ cỡ $n \times n$ trên một trường $F$, $\chi_A(A) = 0$. Vậy $m_A$ chia hết $\chi_A$, và $\deg m_A \leq n$. Điều tương tự đúng với một toán tử $T$ trên một không gian số chiều $n$.
:::

::: lean thm:minp-cayley-hamilton
:::

Với $n = 2$, định lý nói rằng $A^2 - (\operatorname{tr} A) A + (\det A) I = 0$, điều bạn có thể kiểm tra từ các phần tử. Với ma trận của phần mở đầu, $\operatorname{tr} A = 5$ và $\det A = -2$, và đây chính là $A^2 = 5A + 2I$.

::: pitfall pit:minp-fake-proof (Thay A vào định thức)
“Đặt $x = A$ trong $\det(xI - A)$ để được $\det(AI - A) = \det 0 = 0$.” Đây không phải là một chứng minh. Số $\det(AI - A)$ là một vô hướng, còn $\chi_A(A)$ là một ma trận. Các phần tử của $xI - A$ là các đa thức theo một biến vô hướng $x$, và ta không thể đặt một ma trận vào chỗ của $x$ bên trong các phần tử rồi lấy định thức.
:::

Chứng minh dùng ma trận phụ hợp. Trong A1 ta đã chứng minh $M \operatorname{adj}(M) = \det(M) I$ cho một ma trận trên một trường (A1, @prop:adjugate). Chứng minh đó chỉ dùng khai triển theo phần bù đại số, tức là tổng và tích của các phần tử. Vậy đẳng thức đúng cho các ma trận có phần tử là đa thức theo $x$, vì các phần tử này cộng và nhân theo cùng các quy tắc.

::: proof
Đặt $B(x) = \operatorname{adj}(xI - A)$. Mỗi phần tử của $B(x)$ là một phần bù đại số của $xI - A$, một định thức cỡ $n - 1$, nên nó là một đa thức bậc nhiều nhất $n - 1$. Gom các hệ số của mỗi lũy thừa của $x$ thành một ma trận:
$$ B(x) = B_0 + B_1 x + \dots + B_{n-1} x^{n-1}, $$
với các $B_k$ là ma trận trên $F$. Viết $\chi_A(x) = c_0 + c_1 x + \dots + c_{n-1} x^{n-1} + x^n$. Đẳng thức $(xI - A) B(x) = \chi_A(x) I$ đúng với các phần tử đa thức. So sánh các hệ số của mỗi lũy thừa của $x$ ở hai vế:
$$ -AB_0 = c_0 I, \qquad B_{k-1} - AB_k = c_k I \;\; (1 \leq k \leq n - 1), \qquad B_{n-1} = I. $$
Nhân bên trái phương trình ứng với $x^k$ với $A^k$, rồi cộng tất cả lại:
$$ -AB_0 + (AB_0 - A^2 B_1) + (A^2 B_1 - A^3 B_2) + \dots + A^n B_{n-1} = c_0 I + c_1 A + \dots + c_{n-1} A^{n-1} + A^n. $$
Ở vế trái mỗi số hạng triệt tiêu số hạng kế tiếp (@fig:minp-cayley-hamilton-2x2), và tổng bằng $0$. Vế phải là $\chi_A(A)$. Các khẳng định còn lại suy ra từ @thm:minp-minimal-polynomial và từ ma trận của $T$ trong một cơ sở.
:::

::: figure fig:minp-cayley-hamilton-2x2 {fig=a2-minp-cayley-hamilton-2x2 width=0.85}
Chứng minh với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, với $n = 2$. Các hàng là các phương trình ứng với $x^0$, $x^1$ và $x^2$, được nhân với $I$, $A$ và $A^2$. Ở bên trái, mỗi tích triệt tiêu tích ở hàng kế tiếp; ở bên phải tổng là $\chi_A(A) = A^2 - 5A - 2I$.
:::

Định lý mang tên Arthur Cayley, người phát biểu nó năm 1858 và kiểm tra nó cho các ma trận cỡ $2 \times 2$ và $3 \times 3$, và William Rowan Hamilton, người tìm ra một trường hợp của nó cho quaternion. Ferdinand Georg Frobenius đưa ra chứng minh đầu tiên cho mọi $n$ vào năm 1878 (xem phần ghi chú).

## Hệ quả

Đa thức tối tiểu và đa thức đặc trưng có cùng các nghiệm trong $F$: cả hai đều có các trị riêng là nghiệm, theo @thm:minp-minimal-polynomial và A1. Khi $\chi_T$ tách thành các nhân tử bậc nhất, với các trị riêng phân biệt $\lambda_1, \dots, \lambda_k$, đa thức tối tiểu phải có dạng
$$ \chi_T = \prod_{i=1}^{k} (x - \lambda_i)^{a_i}, \qquad m_T = \prod_{i=1}^{k} (x - \lambda_i)^{e_i}, \qquad 1 \leq e_i \leq a_i, $$
trong đó $a_i$ là bội đại số của $\lambda_i$. Chương 6 chỉ ra rằng $e_i$ là cỡ của khối Jordan lớn nhất ứng với $\lambda_i$. Tổng quát, mỗi nhân tử bất khả quy của $\chi_T$ đều chia hết $m_T$ (@exr:minp-same-factors).

Định lý cũng giúp tính toán. Nếu $\chi_A = c_0 + c_1 x + \dots + x^n$ thì $c_0 = \chi_A(0) = \det(-A) = (-1)^n \det A$. Khi $A$ khả nghịch, $c_0 \neq 0$, và
$$ A(c_1 I + c_2 A + \dots + A^{n-1}) = -c_0 I \quad \text{cho} \quad A^{-1} = -\frac{1}{c_0}\left(c_1 I + c_2 A + \dots + A^{n-1}\right). $$
Vậy $A^{-1}$ là một đa thức của $A$. Cách này cũng dùng được với $m_A$ thay cho $\chi_A$, và cho một đa thức bậc nhỏ hơn khi $m_A \neq \chi_A$.

Các lũy thừa bậc cao được rút gọn theo cùng cách. Để tìm $A^N$, chia $x^N$ cho $m_A$ (hoặc cho $\chi_A$): $x^N = q(x) m_A(x) + r(x)$ với $\deg r < \deg m_A$. Khi đó $A^N = q(A) m_A(A) + r(A) = r(A)$.

::: example ex:minp-power (Lũy thừa bậc một trăm của một phép trượt)
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, với $m_A = (x - 1)^2$. Chia $x^{100}$ cho $(x - 1)^2$. Số dư $r(x) = \alpha + \beta x$ thỏa $r(1) = 1$, giá trị của $x^{100}$ tại $1$. Lấy đạo hàm $x^{100} = q(x)(x - 1)^2 + r(x)$ và đặt $x = 1$: $\beta = r'(1) = 100$. Vậy $r(x) = 100x - 99$, và
$$ A^{100} = 100A - 99I = \begin{bmatrix} 1 & 100 \\ 0 & 1 \end{bmatrix}. $$
:::

Phương pháp của ví dụ dùng được mỗi khi $m_A$ tách thành các nhân tử bậc nhất: tại một nghiệm $\lambda$ bội $e$, số dư $r$ trùng với $x^N$ về giá trị và $e - 1$ đạo hàm đầu tiên. Chương 6 dùng điều này cho $e^{tA}$.

::: check chk:minp-cayley-hamilton
Dùng định lý Cayley-Hamilton để viết $A^{-1}$ thành một đa thức của $A$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, và kiểm tra câu trả lời.
:::
