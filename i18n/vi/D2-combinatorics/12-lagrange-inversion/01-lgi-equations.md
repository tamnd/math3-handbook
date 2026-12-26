---
title: "Phương trình dạng T = x φ(T)"
source: content/D2-combinatorics/12-lagrange-inversion/01-lgi-equations.md
source_hash: "b8162307"
translator: agent
reviewed_by: ""
---

Chương 7 và Chương 8 đã tìm ra một phương trình cho mỗi lớp cây. Một cây phẳng là một gốc cùng với một dãy các cây phẳng, nên chuỗi của nó thỏa mãn $P = x/(1 - P)$ theo @eq:smb-plane-trees. Một cây có gốc được gán nhãn là một gốc cùng với một tập các cây có gốc được gán nhãn, nên chuỗi mũ của nó thỏa mãn $T = x \, e^{T}$ theo @thm:lbl-tree-equation. Một cây tam phân là một gốc với ba chỗ cho các cây con, mỗi chỗ để trống hoặc được lấp đầy. Đếm theo số nút, chuỗi của nó thỏa mãn $T = x \, (1 + T)^3$. Cả ba phương trình đều có dạng
$$ T = x \, \phi(T) , $$ {#eq:lgi-equation}
trong đó $\phi(w) = \sum_{k \ge 0} \phi_k w^k$ là một chuỗi lũy thừa hình thức. Hệ số $\phi_k$ là trọng số của một nút có $k$ con: 1 với các cây phẳng, $1/k!$ với các cây được gán nhãn, và $\binom{3}{k}$ với các cây tam phân.

## Một nghiệm duy nhất

Phép hợp $\phi(T)$ có nghĩa khi $T$ có hệ số tự do 0, như D1 đã chỉ ra: khi đó $T^k$ không có số hạng nào dưới $x^k$, và mỗi hệ số của $\sum_k \phi_k T^k$ là một tổng hữu hạn.

::: theorem thm:lgi-unique-solution (Phương trình có một nghiệm duy nhất) {lean="none: thư viện này chỉ có nghịch đảo hợp thành, chưa có nghiệm của phương trình"}
Cho $\phi$ là một chuỗi lũy thừa hình thức.

1. Phương trình @eq:lgi-equation có đúng một nghiệm $T$ với $T(0) = 0$. Hệ số $t_n$ của nó là một đa thức theo $\phi_0, \dots, \phi_{n-1}$ với hệ số nguyên.
2. Cho $F$ là một chuỗi lũy thừa hình thức với $F(0) = 0$ và $f_1 \ne 0$. Khi đó có đúng một chuỗi $G$ với $G(0) = 0$ thỏa mãn $F(G(x)) = x$. Chuỗi đó cũng thỏa mãn $G(F(x)) = x$.
:::

::: proof
1. Viết $T = \sum_{n \ge 1} t_n x^n$. Hệ số của $x^n$ trong $x \, \phi(T)$ là hệ số của $x^{n-1}$ trong $\sum_k \phi_k T^k$. Lũy thừa $T^k$ không có số hạng nào dưới $x^k$, và hệ số của $x^{n-1}$ trong nó là một tổng các tích $t_{j_1} \cdots t_{j_k}$ với $j_1 + \dots + j_k = n - 1$, nên mỗi $j_i \le n - 1$. Vậy phương trình trở thành
$$ t_n = \sum_{k = 0}^{n-1} \phi_k \sum_{j_1 + \dots + j_k = n - 1} t_{j_1} \cdots t_{j_k} , $$
với mọi $j_i \ge 1$, và vế phải chỉ chứa $t_1, \dots, t_{n-1}$. Vậy phương trình xác định lần lượt $t_1, t_2, \dots$, và bằng quy nạp theo $n$, mỗi $t_n$ là một đa thức theo $\phi_0, \dots, \phi_{n-1}$ với hệ số nguyên.

2. Đặt $\phi(w) = w/F(w) = 1/(f_1 + f_2 w + f_3 w^2 + \dots)$. Đây là một chuỗi lũy thừa hình thức, vì $f_1 \ne 0$, và $F(w) = w/\phi(w)$. Với một chuỗi $G$ có $G(0) = 0$, phương trình $F(G) = x$ trở thành $G/\phi(G) = x$, tức là $G = x \, \phi(G)$. Theo phần 1, nó có đúng một nghiệm. Hệ số $g_1 = \phi_0 = 1/f_1$ của nó khác 0, nên theo cùng cách đó $G$ có một chuỗi $H$ với $G(H(x)) = x$. Phép hợp có tính kết hợp, như với đa thức. Vậy $F = F(G(H)) = (F \circ G)(H) = H$, và $G(F(x)) = G(H(x)) = x$.
:::

Các số hạng đầu là $t_1 = \phi_0$, $t_2 = \phi_0 \phi_1$ và $t_3 = \phi_0 \phi_1^2 + \phi_0^2 \phi_2$. Mỗi tích các hệ số là một cây: $\phi_0 \phi_1^2$ là đường đi có ba nút, các nút của nó có 1, 1 và 0 con, và $\phi_0^2 \phi_2$ là gốc với hai lá. Trong @sec:lgi-plane-trees, cách đọc này trở thành chứng minh thứ hai của công thức Lagrange. Nếu $\phi_0 = 0$ thì nghiệm duy nhất là $T = 0$, vì một cây cần có một lá.

::: definition def:lgi-compositional-inverse (Nghịch đảo hợp)
Cho $F$ là một chuỗi lũy thừa hình thức với $F(0) = 0$. Một chuỗi lũy thừa hình thức $G$ với $G(0) = 0$ và $F(G(x)) = x$ là một **nghịch đảo hợp** của $F$.
:::

::: lean def:lgi-compositional-inverse
:::

Theo @thm:lgi-unique-solution, một chuỗi $F$ với $F(0) = 0$ có nghịch đảo hợp khi và chỉ khi $f_1 \ne 0$, và nghịch đảo đó là duy nhất. Khi $f_1 = 0$, chuỗi $F(G)$ không có số hạng theo $x$, nên không có $G$ nào thỏa mãn. Chứng minh phần 2 cho thấy việc tìm nghịch đảo của $F(w) = w/\phi(w)$ và việc giải $T = x \, \phi(T)$ là cùng một bài toán. Từ nay ta viết $\psi(w) = w/\phi(w)$, để $T$ là nghịch đảo hợp của $\psi$.

::: example ex:lgi-inverse-plane-trees (Hai nghịch đảo)
Các cây phẳng thỏa mãn $P = x/(1 - P)$, tức là $P - P^2 = x$. Vậy $P$ là nghịch đảo hợp của $\psi(w) = w - w^2$, và $\phi(w) = 1/(1 - w)$. Công thức nghiệm của phương trình bậc hai, với dấu cho $P(0) = 0$, cho $P = \bigl(1 - \sqrt{1 - 4x}\bigr)/2$, chuỗi của D1 cho các số Catalan, $P = x + x^2 + 2x^3 + 5x^4 + \dots$.

Các cây có gốc được gán nhãn thỏa mãn $T e^{-T} = x$. Vậy $T$ là nghịch đảo hợp của $\psi(w) = w \, e^{-w}$. Không có công thức nào với căn hay lôgarit cho ra $T$. Các hệ số của nó đến từ công thức Lagrange trong @sec:lgi-cayley.
:::

## Phép lặp

Chứng minh của @thm:lgi-unique-solution tính $t_n$ từ các hệ số trước đó, nhưng mỗi bước lại phải khai triển $\phi(T)$. Một sơ đồ đơn giản hơn lặp lại chính phương trình. Đặt $T_0 = 0$ và
$$ T_{j+1} = x \, \phi(T_j) \qquad (j \ge 0) . $$ {#eq:lgi-iteration}

::: proposition prop:lgi-iteration (Phép lặp) {lean="none: needs the solution `T` of `T = x φ(T)`, which is not stated yet (part 1 of thm:lgi-unique-solution)"}
Với mỗi $j \ge 0$, các chuỗi $T_j$ và $T$ có cùng các hệ số của $x^0, x^1, \dots, x^j$.
:::

::: proof
Với $j = 0$, cả hai đều có hệ số tự do 0. Giả sử $T_j - T$ không có số hạng nào dưới $x^{j+1}$. Khi đó $T_j^k - T^k = (T_j - T)(T_j^{k-1} + \dots + T^{k-1})$ cũng không có số hạng nào dưới $x^{j+1}$, và $\phi(T_j) - \phi(T)$ cũng vậy. Phép nhân với $x$ nâng mỗi bậc lên một, nên $T_{j+1} - T = x \bigl(\phi(T_j) - \phi(T)\bigr)$ không có số hạng nào dưới $x^{j+2}$.
:::

Mỗi bước cố định thêm ít nhất một hệ số. @fig:lgi-iteration cho thấy phép lặp với các cây phẳng. Ở đó $T_1 = x$, $T_2 = x/(1 - x)$ và $T_3 = x(1 - x)/(1 - 2x)$. Trong ví dụ này, mỗi bước cố định thêm đúng một hệ số.

::: figure fig:lgi-iteration {fig=d2-lgi-iteration width=0.9}
Các hệ số của $x^1, \dots, x^8$ trong các chuỗi lặp $T_1, \dots, T_7$ với $\phi(w) = 1/(1 - w)$, mỗi hàng ứng với một $T_j$. Các ô được tô màu bằng số Catalan $C_{n-1}$ của nghiệm, là hàng cuối cùng. Hàng của $T_j$ khớp với nghiệm cho đến $x^j$.
:::

Phép lặp cần $n$ bước cho $n$ hệ số, và mỗi bước hợp hai chuỗi. Hàm Go `Iterate` trong `examples/D2/lagrange` làm việc này với các chuỗi chính xác của `examples/D2/series`. Công thức Lagrange trong mục tiếp theo cho mỗi hệ số một cách độc lập.

::: check chk:lgi-equations
1. Tìm $t_1, t_2, t_3, t_4$ cho $T = x \, (1 + T)^2$ bằng phép lặp.
2. Tìm nghịch đảo hợp của $F(w) = w/(1 + w)$, và kiểm tra rằng $G(F(x)) = x$.
3. Chuỗi nào trong các chuỗi $w + w^2$, $w^2 + w^3$ và $e^w - 1$ có nghịch đảo hợp?
:::
