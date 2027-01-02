---
title: Những gì còn thiếu
source: content/A17-matrix-analysis/04-schur-horn/07-shor-missing.md
source_hash: "1e20ff18"
translator: agent
reviewed_by: ""
---

Cho $A, B \in H_n$ và $C = A + B$, và viết $\alpha = \lambda(A)$, $\beta = \lambda(B)$ và $\gamma = \lambda(C)$. Những danh sách $\gamma$ nào có thể xuất hiện khi $\alpha$ và $\beta$ đã cho? Lấy $n = 2$, $\alpha = (1, 0)$ và $\beta = (1, 0)$. Khi đó $\gamma_1 + \gamma_2 = 2$ theo vết, và @cor:shor-lidskii-bounds cho $1 \le \gamma_1 \le 2$. Mệnh đề tiếp theo chỉ ra rằng mỗi $\gamma$ như vậy đều xuất hiện. Với $n$ lớn hơn, câu hỏi khó hơn, và mục này chỉ ra định lý Lidskii dừng lại ở đâu.

## Ba dạng của định lý Lidskii

Mỗi ma trận trong ba ma trận là tổng hoặc hiệu của hai ma trận kia: $C = A + B$, $A = C - B$ và $B = C - A$. Định lý Lidskii cho các cặp $(C, A)$, $(C, B)$ và $(A, -B)$ cho
$$ \gamma - \alpha \prec \beta , \qquad \gamma - \beta \prec \alpha , \qquad \alpha + \beta^\uparrow \prec \gamma . $$ {#eq:shor-three}
Dạng thứ ba là nửa trái của @cor:shor-lidskii-bounds. Dạng thứ nhất cũng cho nửa phải, vì tổng trên $J = \{1, \dots, k\}$ trong @eq:shor-lidskii là $\sum_{i \le k} (\gamma_i - \alpha_i) \le \sum_{i \le k} \beta_i$. Các cặp khác không cho gì mới, vì $x \prec y$ đúng khi và chỉ khi $-x \prec -y$.

::: proposition prop:shor-two (Trường hợp $n = 2$) {lean="none: Mathlib không có tập các trị riêng của một tổng các ma trận"}
Cho $\alpha_1 \ge \alpha_2$, $\beta_1 \ge \beta_2$ và $\gamma_1 \ge \gamma_2$ là các số thực. Có $A, B \in H_2$ với $\lambda(A) = \alpha$, $\lambda(B) = \beta$ và $\lambda(A + B) = \gamma$ khi và chỉ khi
$$ \gamma_1 + \gamma_2 = \alpha_1 + \alpha_2 + \beta_1 + \beta_2 \quad \text{và} \quad \max(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \le \gamma_1 \le \alpha_1 + \beta_1 . $$
Nếu các điều kiện này đúng, thì có thể chọn $A$ và $B$ là đối xứng thực.
:::

::: proof
Giả sử $A$ và $B$ tồn tại. Các vết cho đẳng thức. Theo @cor:shor-lidskii-bounds, $\gamma \prec \alpha + \beta$, và trường hợp $k = 1$ là $\gamma_1 \le \alpha_1 + \beta_1$. Ngoài ra $(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \prec \gamma$, và trường hợp $k = 1$ là $\max(\alpha_1 + \beta_2, \alpha_2 + \beta_1) \le \gamma_1$.

Ngược lại, giả sử các điều kiện đúng. Đặt $A = \operatorname{diag}(\alpha_1, \alpha_2)$ và, với $0 \le \theta \le \pi/2$,
$$ B(\theta) = R(\theta)\operatorname{diag}(\beta_1, \beta_2)R(\theta)^T , \qquad R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} . $$
Mỗi $B(\theta)$ là đối xứng thực với các trị riêng $\beta_1, \beta_2$. Viết $A + B(\theta) = \begin{pmatrix} p & q \\ q & r \end{pmatrix}$, trong đó $p, q, r$ là các hàm liên tục của $\theta$. Trị riêng lớn hơn của ma trận này là
$$ g(\theta) = \frac{p + r}2 + \sqrt{\Big(\frac{p - r}2\Big)^2 + q^2} , $$
và $g$ liên tục. Tại $\theta = 0$, ta có $B(0) = \operatorname{diag}(\beta_1, \beta_2)$, nên $g(0) = \alpha_1 + \beta_1$. Tại $\theta = \pi/2$, ta có $B(\pi/2) = \operatorname{diag}(\beta_2, \beta_1)$, nên $g(\pi/2) = \max(\alpha_1 + \beta_2, \alpha_2 + \beta_1)$. Theo @thm:intermediate-value, có một $\theta$ với $g(\theta) = \gamma_1$. Với $\theta$ này, trị riêng nhỏ hơn của $A + B(\theta)$ là $\operatorname{tr} A + \operatorname{tr} B - \gamma_1 = \gamma_2$.
:::

Với $n = 2$, ba dạng của @eq:shor-three và vết cho đúng các điều kiện của mệnh đề. Với $n = 3$, điều tương tự đúng: ba dạng và vết mô tả mọi $\gamma$ có thể có. Ta phát biểu điều này mà không chứng minh, và Chương 10 chứng minh nó. @fig:shor-region vẽ miền này với một cặp $\alpha$, $\beta$.

::: figure fig:shor-region {fig=a17-shor-region width=0.95}
Các phổ có thể có $\gamma$ của $A + B$ với $\alpha = (4, 1, 0)$ và $\beta = (3, 2, 0)$, được vẽ theo $\gamma_1$ và $\gamma_3$, với $\gamma_2 = 10 - \gamma_1 - \gamma_3$. Lục giác tô bóng được tính chỉ từ các bất đẳng thức của @eq:shor-three và từ $\gamma_1 \ge \gamma_2 \ge \gamma_3$. Các số tại một cạnh ghi các dạng của @eq:shor-three cho cạnh đó, và cạnh nét đứt là biên $\gamma_2 = \gamma_3$. Các chấm là phổ của $3000$ tổng ngẫu nhiên $\operatorname{diag}(\alpha) + U\operatorname{diag}(\beta)U^*$, và tất cả đều nằm trong lục giác. Chương 10 chứng minh rằng lục giác chính là tập các phổ.
:::

## Trường hợp $n = 4$

Với $n = 4$, ba dạng là không đủ. Lấy
$$ \alpha = (3, 1, 0, 0) , \qquad \beta = (2, 2, 0, 0) , \qquad \gamma = (3, 3, 1, 1) . $$
Các vết bằng nhau, vì $4 + 4 = 8$. Ba dạng của @eq:shor-three đều đúng:
$$ \begin{aligned} \gamma - \alpha &= (0, 2, 1, 1) \prec (2, 2, 0, 0) = \beta , \\ \gamma - \beta &= (1, 1, 1, 1) \prec (3, 1, 0, 0) = \alpha , \\ \alpha + \beta^\uparrow &= (3, 1, 2, 2) \prec (3, 3, 1, 1) = \gamma . \end{aligned} $$
Với dạng thứ nhất, danh sách đã sắp $(2, 1, 1, 0)$ có các tổng riêng $2, 3, 4, 4$, và các tổng riêng của $\beta$ là $2, 4, 4, 4$. Hai dạng kia được kiểm tra theo cùng cách. Mọi bất đẳng thức của @thm:wmin-weyl cũng đúng. Ví dụ, $\gamma_2 = 3 \le \alpha_2 + \beta_1 = 3$ và $\gamma_4 = 1 \le \alpha_2 + \beta_3 = 1$.

Nhưng $\gamma$ không phải là phổ của một tổng. Mọi $A, B \in H_4$ đều thỏa mãn
$$ \gamma_2 + \gamma_4 \le \alpha_2 + \alpha_3 + \beta_1 + \beta_3 . $$ {#eq:shor-horn-four}
Ta phát biểu @eq:shor-horn-four mà không chứng minh, và Chương 10 chứng minh nó. Ở đây vế trái là $3 + 1 = 4$, và vế phải là $1 + 0 + 2 + 0 = 3$. Vậy không có $A$ và $B$ nào có các phổ này.

Vậy @eq:shor-horn-four không suy ra từ định lý Lidskii, vì $\gamma$ thỏa mãn cả ba dạng của @eq:shor-three nhưng không thỏa mãn @eq:shor-horn-four. Hình dạng của các bất đẳng thức cũng cho thấy sự khác biệt. Trong mỗi dạng, khi viết ra như trong @eq:shor-lidskii, một trong ba danh sách đi vào với các chỉ số $1, \dots, k$. Trong @eq:shor-horn-four, các tập chỉ số là $\{2, 4\}$, $\{2, 3\}$ và $\{1, 3\}$. Các bất đẳng thức thuộc loại mới này là chủ đề của Chương 10.

::: check chk:shor-missing
1. Với $\alpha = (2, 0)$ và $\beta = (1, -1)$, tìm mọi $\gamma$ có thể có, và tìm $\theta$ trong chứng minh mà với nó ta có $\gamma = (2, 0)$.
2. Kiểm tra dạng thứ hai và dạng thứ ba của @eq:shor-three với ví dụ có $n = 4$.
3. Chỉ ra rằng dạng thứ nhất của @eq:shor-three với $\alpha$, $\beta$ và $\gamma$ là dạng thứ hai khi đổi vai trò của $A$ và $B$ cho nhau.
:::
