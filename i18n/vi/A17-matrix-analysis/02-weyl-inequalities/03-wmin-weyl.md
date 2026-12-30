---
title: Các bất đẳng thức Weyl
source: content/A17-matrix-analysis/02-weyl-inequalities/03-wmin-weyl.md
source_hash: "2b3381bb"
translator: agent
reviewed_by: ""
---

Cận của @cor:man-weyl chỉ dùng các trị riêng ở hai đầu của $B$. Các bất đẳng thức năm 1912 của H. Weyl [@weyl1912] dùng mỗi trị riêng của $B$: mỗi chỉ số $i$ của $A$ và mỗi chỉ số $j$ của $B$ cho một cận của trị riêng có chỉ số $i + j - 1$ của tổng.

::: theorem thm:wmin-weyl (Các bất đẳng thức Weyl) {lean="none: Mathlib không có định lý Courant và Fischer cho mọi trị riêng, nên cũng không có bất đẳng thức nào trong số này"}
Cho $A, B \in H_n$ và $C = A + B$.

1. Nếu $i + j - 1 \le n$, thì $\lambda_{i + j - 1}(C) \le \lambda_i(A) + \lambda_j(B)$.
2. Nếu $i + j \ge n + 1$, thì $\lambda_{i + j - n}(C) \ge \lambda_i(A) + \lambda_j(B)$.
3. Đẳng thức xảy ra trong phần 1 khi và chỉ khi có một vectơ đơn vị $x$ với
$$ Ax = \lambda_i(A)x, \qquad Bx = \lambda_j(B)x, \qquad Cx = \lambda_{i + j - 1}(C)x . $$ {#eq:wmin-weyl-equality}
:::

::: proof
Cho $u_1, \dots, u_n$, $v_1, \dots, v_n$ và $w_1, \dots, w_n$ là các cơ sở riêng của $A$, $B$ và $C$, và đặt $k = i + j - 1$. Xét ba không gian con
$$ S_A = \operatorname{span}(u_i, \dots, u_n), \qquad S_B = \operatorname{span}(v_j, \dots, v_n), \qquad S_C = \operatorname{span}(w_1, \dots, w_k) . $$
Số chiều của chúng là $n - i + 1$, $n - j + 1$ và $i + j - 1$, với tổng $2n + 1$. Theo @lem:wmin-meet với $r = 3$, giao của chúng có số chiều ít nhất là $1$, nên nó chứa một vectơ đơn vị $x$. Theo @lem:wmin-rayleigh,
$$ \lambda_k(C) \le x^*Cx = x^*Ax + x^*Bx \le \lambda_i(A) + \lambda_j(B) . $$ {#eq:wmin-weyl-chain}
Điều này chứng minh phần 1.

Với phần 2, áp dụng phần 1 cho $-A$ và $-B$. Các trị riêng của $-A$ theo thứ tự giảm dần là $\lambda_p(-A) = -\lambda_{n - p + 1}(A)$. Đặt $i' = n - i + 1$ và $j' = n - j + 1$. Khi đó $i' + j' - 1 = 2n + 1 - i - j \le n$, vì $i + j \ge n + 1$. Phần 1 cho
$$ -\lambda_{n - (i' + j' - 1) + 1}(C) \le -\lambda_i(A) - \lambda_j(B), $$
và $n - (i' + j' - 1) + 1 = i + j - n$.

Với phần 3, trước hết giả sử đẳng thức xảy ra trong phần 1. Khi đó hai bất đẳng thức của @eq:wmin-weyl-chain là các đẳng thức với vectơ $x$ tìm được ở trên. Vì $x^*Ax \le \lambda_i(A)$ và $x^*Bx \le \lambda_j(B)$, đẳng thức ở tổng cho $x^*Ax = \lambda_i(A)$ và $x^*Bx = \lambda_j(B)$. Bây giờ $x \in S_A$, nên @lem:wmin-rayleigh cho $Ax = \lambda_i(A)x$. Tương tự $Bx = \lambda_j(B)x$, và từ $x \in S_C$ với $x^*Cx = \lambda_k(C)$ ta có $Cx = \lambda_k(C)x$. Ngược lại, nếu một vectơ đơn vị thỏa @eq:wmin-weyl-equality, thì $\lambda_k(C)x = Cx = Ax + Bx = (\lambda_i(A) + \lambda_j(B))x$, và $x \ne 0$.
:::

Với $j = 1$ và $i = k$, phần 1 là cận trên của @cor:man-weyl. Với $j = n$ và $i = k$, phần 2 là cận dưới.

Mỗi cặp $(i, j)$ với $i + j - 1 \le n$ cho một cận trên, và mỗi cặp với $i + j \ge n + 1$ cho một cận dưới. @fig:wmin-weyl cho thấy các cặp với $n = 4$. Trên một đường chéo $i + j = \text{hằng số}$, các cận trên đều ứng với cùng một trị riêng của $C$, và cận tốt nhất là cận nhỏ nhất. Các cận dưới trên đường chéo đó cũng ứng với cùng một trị riêng, và cận tốt nhất là cận lớn nhất.

::: figure fig:wmin-weyl {fig=a17-wmin-weyl width=0.9}
Các cặp $(i, j)$ của các bất đẳng thức Weyl với $n = 4$. Một chấm đặc tại $(i, j)$ cho cận trên $\lambda_{i + j - 1}(C) \le \lambda_i(A) + \lambda_j(B)$, và số của nó là $i + j - 1$. Một vòng tròn cho cận dưới $\lambda_{i + j - 4}(C) \ge \lambda_i(A) + \lambda_j(B)$, và số của nó là $i + j - 4$. Các điểm trên đường chéo $i + j = 5$ cho cả hai cận, của $\lambda_4(C)$ và của $\lambda_1(C)$.
:::

::: example
Cho $\lambda(A) = (4, 2, 0)$ và $\lambda(B) = (3, 1, 0)$. Sáu cặp với $i + j \le 4$ cho các cận trên:
$$ \begin{aligned} \lambda_1(C) &\le 4 + 3 = 7, \\ \lambda_2(C) &\le \min(4 + 1, \ 2 + 3) = 5, \\ \lambda_3(C) &\le \min(4 + 0, \ 2 + 1, \ 0 + 3) = 3 . \end{aligned} $$
Sáu cặp với $i + j \ge 4$ cho các cận dưới:
$$ \begin{aligned} \lambda_1(C) &\ge \max(4 + 0, \ 2 + 1, \ 0 + 3) = 4, \\ \lambda_2(C) &\ge \max(2 + 0, \ 0 + 1) = 2, \\ \lambda_3(C) &\ge 0 + 0 = 0 . \end{aligned} $$
Vậy $\lambda_1(C) \in [4, 7]$, $\lambda_2(C) \in [2, 5]$ và $\lambda_3(C) \in [0, 3]$, và vết cho $\lambda_1(C) + \lambda_2(C) + \lambda_3(C) = 10$. Các ma trận chéo đạt được một số đầu mút. Với $A = \operatorname{diag}(4, 2, 0)$, cách chọn $B = \operatorname{diag}(3, 1, 0)$ cho $\lambda(C) = (7, 3, 0)$, và $B = \operatorname{diag}(0, 3, 1)$ cho $\lambda(C) = (5, 4, 1)$.

@cor:wmin-fan-sum cho $\lambda_1(C) + \lambda_2(C) \le 10$, và ở đây đó lại là cận $\lambda_3(C) \ge 0$. Chương 10 chỉ ra rằng các bất đẳng thức này thuộc về một danh sách dài hơn, do A. Horn tìm ra, mô tả đầy đủ các phổ có thể có.
:::

## Thứ tự của các ma trận nửa xác định dương

Với $A, B \in H_n$, ta viết $A \preceq B$ khi $B - A$ nửa xác định dương. Quan hệ này là thứ tự Loewner. Nó là một thứ tự bộ phận trên $H_n$, và Chương 7 nghiên cứu nó.

::: proposition prop:wmin-monotone (Các trị riêng đơn điệu) {lean="none: Mathlib có thứ tự Loewner trên các ma trận, nhưng không có phép so sánh mọi trị riêng"}
Cho $A, B \in H_n$ với $A \preceq B$. Khi đó $\lambda_k(A) \le \lambda_k(B)$ với $k = 1, \dots, n$. Nếu $B - A$ xác định dương, thì $\lambda_k(A) < \lambda_k(B)$ với mỗi $k$.
:::

::: proof
Đặt $E = B - A$. Phần 2 của @thm:wmin-weyl với $i = k$ và $j = n$ cho $\lambda_k(B) = \lambda_k(A + E) \ge \lambda_k(A) + \lambda_n(E)$. Nếu $E$ nửa xác định dương, thì $\lambda_n(E) \ge 0$. Nếu $E$ xác định dương, thì $\lambda_n(E) > 0$.
:::

Chiều đảo không đúng. Các ma trận $A = \operatorname{diag}(1, 0)$ và $B = \operatorname{diag}(0, 1)$ có cùng các trị riêng, nên $\lambda_k(A) \le \lambda_k(B)$ với mỗi $k$, nhưng $A \not\preceq B$.

::: check chk:wmin-weyl
1. Cho $\lambda(A) = (5, 1)$ và $\lambda(B) = (2, -1)$. Hãy viết ra cả sáu bất đẳng thức của @thm:wmin-weyl với $n = 2$, và khoảng cho mỗi trị riêng của $A + B$.
2. Cho $A \in H_n$ và cho $B$ là ma trận nửa xác định dương hạng $1$. Chỉ ra rằng $\lambda_{k + 1}(A + B) \le \lambda_k(A)$ với $k = 1, \dots, n - 1$.
3. Chỉ ra rằng $A \preceq B$ kéo theo $\operatorname{tr} A \le \operatorname{tr} B$, và hãy tìm hai ma trận với $\operatorname{tr} A < \operatorname{tr} B$ mà không so sánh được với nhau.
:::
