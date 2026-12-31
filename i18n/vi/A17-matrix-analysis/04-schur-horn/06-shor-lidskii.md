---
title: Định lý Lidskii
source: content/A17-matrix-analysis/04-schur-horn/06-shor-lidskii.md
source_hash: "ac23b409"
translator: agent
reviewed_by: ""
---

Cho $A$ và $B$ là các ma trận Hermite. Hai danh sách $\lambda(A)$ và $\lambda(B)$ cách nhau bao xa, nếu ta biết các trị riêng của $A - B$? Các bất đẳng thức Weyl cho một cận với mỗi chỉ số: $\lambda_n(A - B) \le \lambda_i(A) - \lambda_i(B) \le \lambda_1(A - B)$ theo @thm:wmin-weyl. Lấy $A = \operatorname{diag}(1, 0, 0, 0)$ và $B = \operatorname{diag}(0, 0, 0, -1)$, sao cho $\lambda(A - B) = (1, 1, 0, 0)$. Khi đó $\lambda(A) - \lambda(B) = (1, 0, 0, 1)$. Tổng của hai phần tử lớn nhất của nó là $2$, và $\lambda_1(A - B) + \lambda_2(A - B)$ cũng vậy. Định lý Lidskii nói rằng các tổng như vậy không bao giờ có thể lớn hơn.

::: theorem thm:shor-lidskii (Lidskii) {lean="none: Mathlib không có tính trội"}
Cho $A, B \in H_n$. Khi đó
$$ \lambda(A) - \lambda(B) \prec \lambda(A - B) . $$
Như vậy, với mỗi $k$ và mọi chỉ số $1 \le i_1 < \dots < i_k \le n$
$$ \sum_{j = 1}^k \big(\lambda_{i_j}(A) - \lambda_{i_j}(B)\big) \le \sum_{j = 1}^k \lambda_j(A - B) , $$ {#eq:shor-lidskii}
với đẳng thức khi $k = n$.
:::

Ta gọi định lý này là **định lý Lidskii**. Danh sách $\lambda(A) - \lambda(B)$ không nhất thiết giảm, và thứ tự $\prec$ sắp xếp nó trước. Vậy hai dạng của định lý nói cùng một điều. Tổng của $k$ phần tử lớn nhất của $\lambda(A) - \lambda(B)$ là một tổng trên $k$ chỉ số nào đó.

## Chứng minh của Li và Mathias

Kế hoạch như sau. Một phép dịch bởi một bội của $I$ thay đổi hai vế của @eq:shor-lidskii cùng một lượng, nên ta có thể giả sử $\lambda_k(A - B) = 0$. Khi đó phần dương $C_+$ của $C = A - B$ có vết $\sum_{j \le k} \lambda_j(C)$. Cả $A$ và $B$ đều nằm dưới $B + C_+$ theo thứ tự Loewner, và các trị riêng đơn điệu của @prop:wmin-monotone hoàn tất chứng minh.

::: proof
Đặt $C = A - B$, và cho $f_k(X) = \lambda_1(X) + \dots + \lambda_k(X)$. Với $k = n$, vế trái của @eq:shor-lidskii là $\operatorname{tr} A - \operatorname{tr} B = \operatorname{tr} C$, chính là vế phải. Bây giờ cho $1 \le k \le n - 1$, và cố định các chỉ số $i_1 < \dots < i_k$. Viết $J = \{i_1, \dots, i_k\}$.

Trước hết ta thực hiện phép dịch. Đặt $c = \lambda_k(C)$ và $A' = A - cI$. Khi đó $\lambda_i(A') = \lambda_i(A) - c$, và $A' - B = C - cI$ có các trị riêng $\lambda_i(C) - c$. Vậy cả hai vế của @eq:shor-lidskii giảm đi $kc$ khi $A$ trở thành $A'$. Do đó chỉ cần chứng minh @eq:shor-lidskii cho $A'$, và ta có thể giả sử $\lambda_k(C) = 0$.

Tiếp theo ta lấy phần dương. Cho $u_1, \dots, u_n$ là một cơ sở riêng trực chuẩn của $C$ với $Cu_i = \lambda_i(C)u_i$. Đặt
$$ C_+ = \sum_{i : \lambda_i(C) > 0} \lambda_i(C)u_iu_i^* , \qquad C_+ - C = \sum_{i : \lambda_i(C) < 0} \big(-\lambda_i(C)\big)u_iu_i^* . $$
Cả hai ma trận đều là tổng của các ma trận nửa xác định dương, nên $C_+ \succeq 0$ và $C_+ \succeq C$. Nếu $\lambda_i(C) > 0$, thì $i < k$, vì $\lambda_i(C) \le \lambda_k(C) = 0$ với $i \ge k$. Các số hạng với $i \le k$ và $\lambda_i(C) \le 0$ có $\lambda_i(C) = 0$. Vậy
$$ \operatorname{tr} C_+ = \sum_{i : \lambda_i(C) > 0} \lambda_i(C) = \sum_{i = 1}^k \lambda_i(C) = f_k(C) . $$

Bây giờ ta so sánh. Đặt $D = B + C_+$. Khi đó $D - A = C_+ - C \succeq 0$ và $D - B = C_+ \succeq 0$. Theo @prop:wmin-monotone, $\lambda_i(A) \le \lambda_i(D)$ và $\lambda_i(B) \le \lambda_i(D)$ với mỗi $i$. Vậy
$$ \begin{aligned} \sum_{i \in J} \big(\lambda_i(A) - \lambda_i(B)\big) &\le \sum_{i \in J} \big(\lambda_i(D) - \lambda_i(B)\big) \le \sum_{i = 1}^n \big(\lambda_i(D) - \lambda_i(B)\big) \\ &= \operatorname{tr} D - \operatorname{tr} B = \operatorname{tr} C_+ = f_k(C) . \end{aligned} $$
Bước thứ hai cộng thêm các số hạng với $i \notin J$, là các số $\ge 0$. Đây là @eq:shor-lidskii.

Cuối cùng, tổng của $k$ phần tử lớn nhất của $\lambda(A) - \lambda(B)$ là vế trái của @eq:shor-lidskii với một $J$ nào đó. Ngoài ra $f_k(C)$ là tổng của $k$ phần tử lớn nhất của $\lambda(C)$. Cùng với đẳng thức khi $k = n$, điều này là $\lambda(A) - \lambda(B) \prec \lambda(C)$.
:::

## Chứng minh thứ hai từ nguyên lý Wielandt

::: proof
Lại đặt $C = A - B$, nên $A = B + C$, và cố định $i_1 < \dots < i_k$. Theo @thm:wmin-wielandt cho $A$, có một xích $S_1 \subset \dots \subset S_k$ với $\dim S_j = i_j$ mà giá trị nhỏ nhất của nó trong @eq:wmin-wielandt là $\sum_j \lambda_{i_j}(A)$. Với $B$, cùng xích đó cho một giá trị nhỏ nhất không vượt quá $\sum_j \lambda_{i_j}(B)$, vì $\sum_j \lambda_{i_j}(B)$ là giá trị lớn nhất trên mọi xích. Chọn các vectơ trực chuẩn $x_j \in S_j$ mà tại đó $\sum_j x_j^*Bx_j$ bằng giá trị nhỏ nhất này. Khi đó
$$ \sum_{j = 1}^k \lambda_{i_j}(A) \le \sum_{j = 1}^k x_j^*Ax_j = \sum_{j = 1}^k x_j^*Bx_j + \sum_{j = 1}^k x_j^*Cx_j \le \sum_{j = 1}^k \lambda_{i_j}(B) + f_k(C) . $$
Bước thứ nhất đúng vì dãy $x_1, \dots, x_k$ là một trong các dãy trong giá trị nhỏ nhất cho $A$. Bước cuối dùng @thm:wmin-ky-fan với $U = (x_1, \dots, x_k)$, mà với nó $\operatorname{tr}(U^*CU) = \sum_j x_j^*Cx_j$. Đây là @eq:shor-lidskii với $k < n$, và trường hợp $k = n$ là vết như trước.
:::

## Cận cho các trị riêng của một tổng

Định lý Lidskii cho cặp $A + B$ và $A$ cho dạng
$$ \lambda(A + B) - \lambda(A) \prec \lambda(B) . $$ {#eq:shor-lidskii-sum}
Vậy khi ta cộng thêm $B$, các trị riêng của $A$ dịch chuyển theo một danh sách bị trội bởi $\lambda(B)$. Nhắc lại rằng $\lambda^\uparrow(B)$ là danh sách các trị riêng của $B$ theo thứ tự tăng dần.

::: corollary cor:shor-lidskii-bounds (Các cận Lidskii) {lean="none: Mathlib không có tính trội"}
Với $A, B \in H_n$
$$ \lambda^\downarrow(A) + \lambda^\uparrow(B) \prec \lambda(A + B) \prec \lambda^\downarrow(A) + \lambda^\downarrow(B) . $$
:::

::: proof
Với vế phải, cho $1 \le k \le n$. Phần 1 của @cor:wmin-fan-sum cho $f_k(A + B) \le f_k(A) + f_k(B)$. Danh sách $\lambda^\downarrow(A) + \lambda^\downarrow(B)$ giảm, nên $f_k(A) + f_k(B)$ là tổng của $k$ phần tử lớn nhất của nó. Với $k = n$, cả hai vế đều là $\operatorname{tr}(A + B)$.

Với vế trái, áp dụng định lý cho $A$ và $-B$. Các trị riêng của $-B$ theo thứ tự giảm dần là $-\lambda_n(B) \ge \dots \ge -\lambda_1(B)$, nên $\lambda(-B) = -\lambda^\uparrow(B)$. Định lý cho $\lambda(A) + \lambda^\uparrow(B) = \lambda(A) - \lambda(-B) \prec \lambda(A + B)$.
:::

Với $n = 2$, hệ quả nói rằng $\lambda_1(A + B)$ nằm giữa $\max(\alpha_1 + \beta_2, \alpha_2 + \beta_1)$ và $\alpha_1 + \beta_1$, trong đó $\alpha = \lambda(A)$ và $\beta = \lambda(B)$. @sec:shor-missing chỉ ra rằng mỗi giá trị như vậy đều xuất hiện.

## Một ví dụ

Thay đổi một phần tử chéo của
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{pmatrix} , $$
và đặt $A' = A + E$ với $E = e_1e_1^T$. Các trị riêng của $A$ là $2 + \sqrt 2$, $2$ và $2 - \sqrt 2$. Các trị riêng của $A'$ là các nghiệm của $t^3 - 7t^2 + 14t - 7$. Chính xác tới tám chữ số,
$$ \lambda(A) = (3.41421356, 2, 0.58578644) , \qquad \lambda(A') = (3.80193774, 2.44504187, 0.75302040) . $$
Các thay đổi là $(0.38772417, 0.44504187, 0.16723396)$, và tổng của chúng là $1$. Theo @eq:shor-lidskii-sum, các thay đổi tạo thành một danh sách bị trội bởi $\lambda(E) = (1, 0, 0)$. Với một danh sách $x$ có ba phần tử, điều này nghĩa là $x_i \le 1$ với mỗi $i$, $x_i + x_j \le 1$ với $i \ne j$, và $x_1 + x_2 + x_3 = 1$. Hai điều kiện cuối cho $x_l \ge 0$ với mỗi $l$. Vậy định lý Lidskii nói rằng: mọi trị riêng đều dịch lên, và tổng các dịch chuyển bằng $1$. @fig:shor-lidskii theo dõi các trị riêng của $A + sE$ với $0 \le s \le 1$. Trị riêng ở giữa dịch chuyển nhiều nhất, nên các dịch chuyển không nhất thiết theo thứ tự của các trị riêng.

::: figure fig:shor-lidskii {fig=a17-shor-lidskii width=0.95}
Ba trị riêng của $A + sE$ với $0 \le s \le 1$, với $A$ và $E = e_1e_1^T$ như trong ví dụ. Cả ba đường cong đều đi lên, và tại mỗi $s$, tổng độ tăng của chúng là $s$, như định lý Lidskii đòi hỏi. Các đường nét đứt bắt đầu tại $\lambda_i(A)$ với hệ số góc $1$. Chúng là các cận trên $\lambda_i(A) + s$ của các bất đẳng thức Weyl.
:::

Với $n = 3$, điều kiện $x \prec y$ chỉ nói rằng $y_3 \le x_i \le y_1$ với mỗi $i$ và các tổng bằng nhau, như trong @sec:shor-opening. Vậy với $n = 3$, định lý không cho gì hơn các bất đẳng thức Weyl $\lambda_n(E) \le \lambda_i(A + E) - \lambda_i(A) \le \lambda_1(E)$ và vết. Với $n \ge 4$, nó cho nhiều hơn. Cho $\lambda(E) = (1, 0, 0, -1)$. Các bất đẳng thức Weyl và vết cho phép các thay đổi $(1, 1, -1, -1)$, vì mỗi phần tử nằm trong $[-1, 1]$ và tổng là $0$. Định lý Lidskii loại trừ chúng, vì $1 + 1 > \lambda_1(E) + \lambda_2(E) = 1$.

::: check chk:shor-lidskii
1. Kiểm tra @eq:shor-lidskii với $A = \operatorname{diag}(3, 1)$ và $B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và mỗi $k$.
2. Trong chứng minh của Li và Mathias, tìm $c$, $C_+$ và $D$ với $A = \operatorname{diag}(2, 0)$, $B = 0$ và $k = 1$.
3. Dùng hệ quả để tìm khoảng các giá trị có thể có của $\lambda_1(A + B)$ khi $\lambda(A) = (4, 0)$ và $\lambda(B) = (3, 1)$.
:::
