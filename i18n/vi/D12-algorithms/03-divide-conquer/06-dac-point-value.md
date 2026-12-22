---
title: "Đa thức qua các giá trị"
source: content/D12-algorithms/03-divide-conquer/06-dac-point-value.md
source_hash: "14281a6c"
translator: agent
reviewed_by: ""
---

Phương pháp Toom của @sec:dac-karatsuba nhân các đa thức qua các giá trị của chúng. Mục này làm cho ý tưởng đó tổng quát. Một đa thức bậc nhỏ hơn $n$ có hai dạng tự nhiên: $n$ hệ số của nó và các giá trị của nó tại $n$ điểm. Phép nhân rẻ ở dạng thứ hai, và mục tiếp theo chuyển đổi nhanh giữa hai dạng.

## Hai dạng của một đa thức

Dạng hệ số của $A(x) = \sum_{j<n} a_j x^j$ là vectơ $(a_0, \dots, a_{n-1})$. Ở dạng này, tổng của hai đa thức cần $n$ phép cộng. Tích $C = AB$ có các hệ số
$$
c_k = \sum_{j=0}^{k} a_j b_{k-j} , \qquad 0 \le k \le 2n - 2 ,
$$
trong đó $a_j = b_j = 0$ với $j \ge n$. Vectơ $c$ là tích chập của $a$ và $b$, và công thức này cần $n^2$ tích. Giá trị của $A$ tại một điểm $x_0$ cần $n - 1$ phép nhân và $n - 1$ phép cộng theo quy tắc Horner:
$$
A(x_0) = a_0 + x_0 \bigl( a_1 + x_0 ( a_2 + \dots + x_0 (a_{n-2} + x_0 a_{n-1}) \dots ) \bigr) .
$$

Cho $x_0, \dots, x_{m-1}$ là các số phân biệt. Danh sách các cặp $(x_0, A(x_0)), \dots, (x_{m-1}, A(x_{m-1}))$ là một **biểu diễn bằng giá trị tại các điểm** của $A$. Hai đa thức cho bởi các giá trị của chúng tại cùng các điểm được cộng và nhân theo từng điểm: $C(x_i) = A(x_i) B(x_i)$. Vậy tích chỉ cần $m$ phép nhân. Tích $C$ có bậc tới $2n - 2$, nên ta cần $m \ge 2n - 1$ điểm, và $A$ và $B$ phải được cho tại tất cả các điểm đó.

@fig:dac-point-value cho thấy hai đa thức bậc 2 và tích bậc 4 của chúng tại năm điểm.

::: figure fig:dac-point-value {fig=d12-dac-point-value width=0.9}
(a) Các đa thức $A(x) = 1 + x/2 - x^2/4$ và $B(x) = 1 - x/2 + x^2/4$ tại năm điểm $x = -2, -1, 0, 1, 2$. (b) Các tích của các giá trị, $-3, \frac{7}{16}, 1, \frac{15}{16}, 1$, và đa thức duy nhất có bậc nhiều nhất là 4 đi qua chúng, $C(x) = 1 - x^2/4 + x^3/4 - x^4/16$.
:::

## Một đa thức được xác định bởi các giá trị của nó

Dạng giá trị là một mô tả đầy đủ, như mệnh đề tiếp theo cho thấy. Chứng minh của nó đúng với các hệ số trong một trường bất kỳ, ví dụ các số hữu tỉ, các số thực hay các số phức, hoặc các số nguyên theo môđun một số nguyên tố.

::: proposition prop:dac-interpolation (Nội suy)
Cho $x_0, \dots, x_{n-1}$ phân biệt và $y_0, \dots, y_{n-1}$ là các số bất kỳ. Có đúng một đa thức $A$ bậc nhỏ hơn $n$ với $A(x_i) = y_i$ với mỗi $i$.
:::

::: proof
Sự tồn tại: công thức Lagrange
$$
A(x) = \sum_{i=0}^{n-1} y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}
$$
có bậc nhiều nhất là $n - 1$. Tích với $i$ bằng 1 tại $x_i$ và bằng 0 tại mỗi điểm $x_j$ khác, nên $A(x_i) = y_i$. Tính duy nhất: nếu cả $A$ và $A'$ đều thỏa, thì $A - A'$ có bậc nhỏ hơn $n$ và có $n$ nghiệm $x_0, \dots, x_{n-1}$. Một đa thức khác không bậc $d$ có nhiều nhất $d$ nghiệm, nên $A - A' = 0$.
:::

::: lean prop:dac-interpolation
:::

Tìm các hệ số từ các giá trị là nội suy. Vậy một phép nhân qua các giá trị có ba bước: tính giá trị của $A$ và $B$ tại $2n - 1$ điểm, nhân các giá trị, và nội suy $C$. Bước giữa cần $O(n)$ phép toán. Với quy tắc Horner tại mỗi điểm và công thức Lagrange, bước đầu và bước cuối cần $\Theta(n^2)$ phép toán, không tốt hơn công thức tích chập. Lợi ích phải đến từ một cách chọn các điểm làm cho việc tính giá trị và nội suy nhanh. Các điểm $\pm x$ có ích: $A(x) = A_e(x^2) + x A_o(x^2)$, trong đó $A_e$ và $A_o$ có các hệ số chẵn và các hệ số lẻ của $A$. Vậy các giá trị tại $x$ và $-x$ dùng chung công việc tính $A_e$ và $A_o$ tại $x^2$. Để lặp lại cách tách này ở mỗi mức, các bình phương lại phải đi thành cặp $\pm x^2$. Các căn của đơn vị có tính chất này.

::: check chk:dac-point-value
1. Tính giá trị của $2 + 3x - x^2 + 4x^3$ tại $x = 2$ bằng quy tắc Horner, và đếm số phép toán.
2. Tìm đa thức bậc nhiều nhất là 2 có các giá trị 1, 0, 3 tại các điểm $0, 1, 2$.
3. Với $A$ và $B$ bậc 3, ta cần bao nhiêu điểm cho phép nhân qua các giá trị?
:::
