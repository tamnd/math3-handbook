---
title: Định lý Hall và định lý Birkhoff
source: content/A17-matrix-analysis/03-majorization/04-majz-birkhoff.md
source_hash: "c080837c"
translator: agent
reviewed_by: ""
---

Trong @sec:majz-opening, một ma trận ngẫu nhiên kép là một trung bình của các ma trận hoán vị. Mục này chỉ ra rằng mỗi ma trận ngẫu nhiên kép đều có dạng này.

## Hệ đại diện phân biệt

Cho $A_1, \dots, A_n$ là các tập hữu hạn. Một cách chọn hệ đại diện phân biệt là một danh sách các phần tử $r_1 \in A_1, \dots, r_n \in A_n$ đôi một khác nhau. Với $S \subseteq \{1, \dots, n\}$, đặt $N(S) = \bigcup_{i \in S} A_i$. Nếu có hệ đại diện phân biệt, thì $|N(S)| \ge |S|$ với mỗi $S$, vì các $r_i$ với $i \in S$ là các phần tử khác nhau của $N(S)$. P. Hall đã chứng minh điều ngược lại.

Vẽ các chỉ số thành các chấm trên một hàng và các phần tử thành các chấm trên một hàng thứ hai, và nối $i$ với mỗi phần tử của $A_i$, như trong @fig:majz-hall. Một hình như vậy, với các đường nối chỉ đi giữa hai hàng, là một đồ thị hai phía. Một tập các đường nối mà không có hai đường nào chung một chấm là một cặp ghép. Một hệ đại diện phân biệt là một cặp ghép dùng mọi chỉ số.

::: figure fig:majz-hall {fig=a17-majz-hall width=0.95}
Các tập $A_1 = \{a, b\}$, $A_2 = \{a\}$, $A_3 = \{b, c, d\}$ và $A_4 = \{c\}$ dưới dạng các đường nối từ các chỉ số (ở trên) tới các phần tử (ở dưới). Các đường nối đậm là hệ đại diện phân biệt $(b, a, d, c)$. Tập $S = \{1, 2\}$ có $|N(S)| = |S|$, nên $A_1$ và $A_2$ dùng hết $a$ và $b$.
:::

::: theorem thm:majz-hall (Định lý Hall) {lean="none: Mathlib có định lý Hall trong Combinatorics/Hall, và chương này tự viết một chứng minh"}
Cho $A_1, \dots, A_n$ là các tập hữu hạn. Chúng có hệ đại diện phân biệt khi và chỉ khi $|N(S)| \ge |S|$ với mỗi $S \subseteq \{1, \dots, n\}$.
:::

::: proof
Ta đã chứng minh chiều “chỉ khi”. Với chiều kia, ta dùng quy nạp theo $n$. Với $n = 1$, điều kiện cho $|A_1| \ge 1$, và mọi phần tử của $A_1$ đều là một đại diện. Cho $n \ge 2$, và giả sử định lý đúng với ít hơn $n$ tập. Ta gọi $S$ là chặt khi $S$ khác rỗng, $S \ne \{1, \dots, n\}$ và $|N(S)| = |S|$.

Trường hợp 1: không có tập $S$ nào chặt. Khi đó $|N(S)| \ge |S| + 1$ với mỗi tập $S \ne \{1, \dots, n\}$ khác rỗng. Chọn một $r_n \in A_n$ bất kỳ, và đặt $A_i' = A_i \setminus \{r_n\}$ với $i < n$. Với $S \subseteq \{1, \dots, n - 1\}$ khác rỗng, hợp của các tập $A_i'$ với $i \in S$ là $N(S)$ bỏ đi nhiều nhất một phần tử, nên nó có ít nhất $|S|$ phần tử. Theo giả thiết quy nạp, các tập $A_1', \dots, A_{n - 1}'$ có hệ đại diện phân biệt, và không đại diện nào là $r_n$.

Trường hợp 2: có một tập $S_0$ chặt. Theo giả thiết quy nạp, các tập $A_i$ với $i \in S_0$ có hệ đại diện phân biệt. Đây là $|S_0|$ phần tử khác nhau của $N(S_0)$, nên chúng dùng hết $N(S_0)$. Gọi $T$ là phần bù của $S_0$, và đặt $A_i'' = A_i \setminus N(S_0)$ với $i \in T$. Với $S \subseteq T$, hợp của các tập $A_i''$ với $i \in S$ là $N(S \cup S_0) \setminus N(S_0)$, và tập này có ít nhất
$$ |N(S \cup S_0)| - |N(S_0)| \ge |S| + |S_0| - |S_0| = |S| $$
phần tử. Theo giả thiết quy nạp, các tập $A_i''$ với $i \in T$ có hệ đại diện phân biệt. Các đại diện này nằm ngoài $N(S_0)$, nên cùng với cách chọn thứ nhất, chúng là một hệ đại diện phân biệt của cả $n$ tập.
:::

## Định lý Birkhoff

Một tổ hợp lồi của các điểm $P_1, \dots, P_m$ là một tổng $\theta_1P_1 + \dots + \theta_mP_m$ với mọi $\theta_k \ge 0$ và $\theta_1 + \dots + \theta_m = 1$. Một điểm $D$ của một tập $K$ là một điểm cực biên của $K$ khi $D = tE + (1 - t)F$ với $E, F \in K$ và $0 < t < 1$ buộc $E = F = D$.

::: theorem thm:majz-birkhoff (Định lý Birkhoff) {lean="none: Mathlib có định lý này dưới dạng doublyStochastic_eq_convexHull_permMatrix và extremePoints_doublyStochastic, và chương này chứng minh nó bằng định lý Hall của riêng chương"}
Cho $M$ là một ma trận thực $n \times n$ có các phần tử $\ge 0$ mà mọi hàng và mọi cột đều có cùng tổng $s > 0$.

1. Có một hoán vị $\sigma$ của $\{1, \dots, n\}$ sao cho $m_{i\sigma(i)} > 0$ với mọi $i$.
2. $M = \theta_1P_1 + \dots + \theta_mP_m$ với các ma trận hoán vị $P_k$ và các số $\theta_k > 0$ có $\theta_1 + \dots + \theta_m = s$, và $m \le n^2 - n + 1$.

Nói riêng, các ma trận ngẫu nhiên kép $n \times n$ chính là các tổ hợp lồi của các ma trận hoán vị. Các điểm cực biên của tập các ma trận ngẫu nhiên kép chính là các ma trận hoán vị.
:::

::: proof
Phần 1. Đặt $A_i = \{j : m_{ij} > 0\}$. Với một tập $S$ các hàng, mọi phần tử dương của một hàng trong $S$ đều nằm trong một cột của $N(S)$. Vậy
$$ s|S| = \sum_{i \in S} \sum_{j \in N(S)} m_{ij} \le \sum_{j \in N(S)} \sum_{i = 1}^n m_{ij} = s|N(S)| . $$
Do đó $|N(S)| \ge |S|$, và @thm:majz-hall cho một hệ đại diện phân biệt $\sigma(i) \in A_i$.

Phần 2, bằng quy nạp theo số $z$ các phần tử dương của $M$. Mỗi hàng có một phần tử dương, nên $z \ge n$. Lấy $\sigma$ từ phần 1, gọi $P$ là ma trận hoán vị có các phần tử $1$ tại các vị trí $(i, \sigma(i))$, và đặt $\theta = \min_i m_{i\sigma(i)} > 0$. Khi đó $M' = M - \theta P$ có các phần tử $\ge 0$, mọi tổng hàng và mọi tổng cột của nó đều bằng $s - \theta$, và nó có nhiều nhất $z - 1$ phần tử dương, vì phần tử tại chỗ đạt giá trị nhỏ nhất trở thành $0$. Nếu $s = \theta$, thì $M' = 0$ và $M = \theta P$. Nếu không, $M'$ có ít phần tử dương hơn $M$, và giả thiết quy nạp viết $M'$ thành một tổng $\sum_k \theta_k P_k$ với $\sum_k \theta_k = s - \theta$. Cộng thêm $\theta P$. Mỗi bước bỏ đi một phần tử dương, và một ma trận khác $0$ giữ lại ít nhất $n$ phần tử dương, nên $m \le z - n + 1 \le n^2 - n + 1$.

Một tổ hợp lồi của các ma trận ngẫu nhiên kép là ngẫu nhiên kép, và phần 2 với $s = 1$ cho điều ngược lại.

Mỗi ma trận hoán vị $P$ là một điểm cực biên. Cho $P = tE + (1 - t)F$ với $E$ và $F$ ngẫu nhiên kép và $0 < t < 1$. Ở chỗ $P$ có phần tử $0$, cả $E$ và $F$ đều có phần tử $0$, vì các phần tử của chúng đều $\ge 0$. Vậy mỗi hàng của $E$ có nhiều nhất một phần tử khác không, tại vị trí của số $1$ của $P$, và tổng hàng làm cho phần tử đó bằng $1$. Vậy $E = P$, và khi đó $F = P$.

Không có điểm cực biên nào khác. Cho $D$ là ngẫu nhiên kép nhưng không phải là một ma trận hoán vị, và viết $D = \sum_k \theta_kP_k$ với mọi $\theta_k > 0$ và các $P_k$ khác nhau. Khi đó $m \ge 2$, nên $0 < \theta_1 < 1$. Đặt $F = \sum_{k \ge 2} \theta_kP_k/(1 - \theta_1)$, một ma trận ngẫu nhiên kép. Khi đó $D = \theta_1P_1 + (1 - \theta_1)F$. Nếu $F = P_1$, thì $D = P_1$, và điều này sai. Vậy $D$ không phải là một điểm cực biên.
:::

::: example ex:majz-birkhoff-three (Một ma trận cỡ ba)
Cho $D = \begin{pmatrix} 1/2 & 1/4 & 1/4 \\ 1/2 & 1/2 & 0 \\ 0 & 1/4 & 3/4 \end{pmatrix}$. Đường chéo dương, nên bước đầu tiên lấy $P = I$ và $\theta = 1/2$. Trong $D - \tfrac12 I$, hoán vị $1 \mapsto 2$, $2 \mapsto 1$, $3 \mapsto 3$ có các phần tử dương, với $\theta = 1/4$. Phần còn lại là $\tfrac14$ nhân với ma trận hoán vị của $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 2$, như @fig:majz-birkhoff cho thấy.
:::

::: figure fig:majz-birkhoff {fig=a17-majz-birkhoff width=0.95}
Phép phân tích ma trận $D$ của @ex:majz-birkhoff-three. Diện tích của một ô vuông tô bóng là phần tử tại ô đó. Các trọng số là $\tfrac12$, $\tfrac14$ và $\tfrac14$.
:::

Định lý này cho dạng của các bài toán tuyến tính trên các ma trận ngẫu nhiên kép mà Chương 6 cần.

::: corollary cor:majz-linear (Các hàm tuyến tính) {lean="none: Mathlib có các điểm cực biên của các ma trận ngẫu nhiên kép, nhưng không có hệ quả này"}
Cho $C$ là một ma trận thực $n \times n$. Trong các ma trận ngẫu nhiên kép $D$ cỡ $n \times n$, tổng $\sum_{i, j} c_{ij}d_{ij}$ đạt giá trị nhỏ nhất của nó, và cũng đạt giá trị lớn nhất của nó, tại một ma trận hoán vị.
:::

::: proof
Đặt $f(D) = \sum_{i, j} c_{ij}d_{ij}$. Trong số hữu hạn ma trận hoán vị, gọi $P_0$ là ma trận cho giá trị nhỏ nhất của $f$. Viết $D = \sum_k \theta_kP_k$ theo @thm:majz-birkhoff. Khi đó $f(D) = \sum_k \theta_kf(P_k) \ge \sum_k \theta_kf(P_0) = f(P_0)$, vì $f$ tuyến tính. Với giá trị lớn nhất, áp dụng điều này cho $-f$.
:::

::: check chk:majz-birkhoff
1. Các tập $\{1, 2\}$, $\{1, 2\}$, $\{1, 2\}$ có hệ đại diện phân biệt không? Tập $S$ nào không thỏa mãn điều kiện Hall?
2. Viết $\begin{pmatrix} 1/3 & 2/3 \\ 2/3 & 1/3 \end{pmatrix}$ thành một tổ hợp lồi của các ma trận hoán vị.
3. Với $C = \begin{pmatrix} 1 & 3 \\ 2 & 5 \end{pmatrix}$, tìm giá trị nhỏ nhất của $\sum c_{ij}d_{ij}$ trên các ma trận ngẫu nhiên kép $2 \times 2$.
:::
