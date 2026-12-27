---
title: "Trung bình Nörlund và sự trùng nhau của các tổng"
source: content/N23-special-functions-asymptotics-approximation/03-summability/08-smby-norlund.md
source_hash: "9966b099"
translator: agent
reviewed_by: ""
---

## Các trọng số theo thứ tự ngược

Các trung bình $(C, k)$ có các trọng số $A_{n-j}^{k-1}$ trong @eq:smby-cesaro-partial, tức là một dãy cố định được đọc ngược. Cách làm này cũng dùng được cho các dãy khác.

::: definition def:smby-norlund (Trung bình Nörlund) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Cho $p_0 > 0$, $p_n \ge 0$ với $n \ge 1$, và $P_n = p_0 + \dots + p_n$. **Trung bình Nörlund** của $(s_n)$ với các trọng số $p = (p_n)$ là
$$ t_n = \frac{1}{P_n} \sum_{k=0}^{n} p_{n-k} \, s_k . $$ {#eq:smby-norlund}
:::

Với $k > 0$, các trọng số $p_n = A_n^{k-1}$ cho $P_n = A_n^k$ theo @eq:smby-convolution, và các trung bình Nörlund là các trung bình $(C, k)$. Điều này bao gồm cả các cấp $0 < k < 1$. Với $-1 < k < 0$, một số trọng số là số âm, và định nghĩa không áp dụng được. Với $p_n = 1$, ta có các trung bình Cesàro thông thường.

::: theorem thm:smby-norlund-regular (Trung bình Nörlund chính quy) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Phương pháp Nörlund với các trọng số $p$ là chính quy khi và chỉ khi $\frac{p_n}{P_n} \to 0$.
:::

::: proof
Ma trận là $a_{nk} = \frac{p_{n-k}}{P_n}$ với $k \le n$. Các phần tử của ma trận đều $\ge 0$ và mỗi hàng có tổng bằng 1. Vậy các điều kiện 1 và 3 của @thm:smby-silverman-toeplitz luôn đúng, và phương pháp là chính quy khi và chỉ khi mỗi cột tiến tới 0. Cột 0 là $\frac{p_n}{P_n}$. Vậy điều kiện là cần. Nếu điều kiện đúng thì với mỗi $k$ và $n \ge k$
$$ 0 \le \frac{p_{n-k}}{P_n} \le \frac{p_{n-k}}{P_{n-k}} \to 0 , $$
vì $P_n \ge P_{n-k}$.
:::

Với $p_n = 2^n$, ta có $\frac{p_n}{P_n} \to \frac12$, và phương pháp không chính quy. Nó đặt quá nhiều trọng số vào $s_0$, với mọi $n$. Với $p_n = \frac{1}{n + 1}$, phương pháp là chính quy, vì $P_n \to \infty$.

## Hai phương pháp Nörlund cho cùng một tổng

Giả sử một phương pháp Nörlund gán cho một chuỗi tổng $s$, và một phương pháp Nörlund khác gán cho chuỗi đó tổng $s'$. Liệu $s$ và $s'$ có thể khác nhau không? Trong hai phương pháp này, không nhất thiết có phương pháp nào bao hàm phương pháp kia. Ý tưởng là tìm một phương pháp thứ ba bao hàm cả hai.

::: theorem thm:smby-norlund-consistent (Các phương pháp Nörlund chính quy cho cùng một tổng) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Cho các phương pháp Nörlund với các trọng số $p$ và $q$ là chính quy. Nếu chúng lấy được tổng của một dãy $(s_n)$ với các tổng lần lượt là $s$ và $s'$ thì $s = s'$.
:::

::: proof
Đặt $r_n = \sum_{j=0}^{n} p_{n-j} q_j$, và gọi $t_n^p$, $t_n^q$ và $t_n^r$ là ba trung bình Nörlund tương ứng. Ta có $r_0 = p_0 q_0 > 0$ và $r_n \ge 0$. Tổng của $r_0, \dots, r_n$ là
$$ R_n = \sum_{j=0}^{n} p_{n-j} Q_j = \sum_{j=0}^{n} q_{n-j} P_j , $$
vì mỗi biểu thức là tổng của $p_i q_l$ theo $i + l \le n$. Tương tự,
$$ \sum_{k=0}^{n} r_{n-k} s_k = \sum_{j=0}^{n} p_{n-j} \sum_{k=0}^{j} q_{j-k} s_k = \sum_{j=0}^{n} p_{n-j} \, Q_j \, t_j^q . $$
Do đó
$$ t_n^r = \sum_{j=0}^{n} \gamma_{nj} \, t_j^q , \qquad \gamma_{nj} = \frac{p_{n-j} Q_j}{R_n} . $$ {#eq:smby-norlund-third}
Các số $\gamma_{nj}$ đều $\ge 0$, và tổng của chúng theo $j$ bằng 1. Với $j$ cố định, ta dùng $R_n \ge q_0 P_n \ge q_0 P_{n-j}$ và được
$$ 0 \le \gamma_{nj} \le \frac{Q_j}{q_0} \cdot \frac{p_{n-j}}{P_{n-j}} \to 0 , \qquad n \to \infty , $$
vì phương pháp của $p$ là chính quy. Vậy $(\gamma_{nj})$ là một ma trận chính quy, và $t_n^r \to s'$. Nếu ta đổi chỗ $p$ và $q$ thì các số $t_n^r$ không thay đổi, và cùng lập luận đó cho $t_n^r \to s$. Vậy $s = s'$.
:::

Ta không cần biết rằng phương pháp của $r$ là chính quy. (Thật ra nó chính quy, vì là tích của hai ma trận chính quy, xem @exr:smby-product.)

::: example ex:smby-two-values (Hai ma trận chính quy cho hai tổng khác nhau)
Cho $A$ là ma trận của $t_n = s_{2n}$, và $B$ là ma trận của $t_n = s_{2n+1}$. Cả hai đều chính quy, vì một dãy con của một dãy hội tụ có cùng giới hạn. Với các tổng riêng $1, 0, 1, 0, \dots$ của $1 - 1 + 1 - \cdots$, phương pháp của $A$ cho 1 và phương pháp của $B$ cho 0. Còn các trung bình Cesàro cho $\frac12$. Vậy tính chính quy không làm cho tổng là duy nhất. Câu trả lời cho câu hỏi của @sec:smby-opening là: hai phương pháp chính quy có thể cho hai tổng khác nhau, nhưng hai phương pháp Nörlund chính quy thì không thể.
:::

Các phương pháp của $A$ và $B$ không ổn định. Bỏ số hạng đầu tiên, ta được chuỗi $-1 + 1 - 1 + \cdots$ với các tổng riêng $-1, 0, -1, 0, \dots$ Phương pháp của $A$ gán cho chuỗi này tổng $-1$, trong khi giá trị đúng phải là $1 - 1 = 0$.

## Bản đồ các phương pháp

@fig:smby-map tập hợp các sự bao hàm. Một mũi tên từ một phương pháp đến một phương pháp khác có nghĩa là phương pháp thứ hai lấy được tổng của mọi chuỗi mà phương pháp thứ nhất lấy được tổng, với cùng tổng. Đối với các phương pháp trong hình, điều này được chứng minh trong chương hoặc trong phần bài tập.

| Mũi tên | Lý do |
| --- | --- |
| từ sự hội tụ đến $(C, k)$, và từ $(C, k)$ đến $(C, l)$, $0 < k < l$ | @thm:smby-cesaro-inclusion |
| từ $(C, l)$ đến Abel | @thm:smby-cesaro-abel |
| từ sự hội tụ đến $(E, q)$ | @thm:smby-silverman-toeplitz |
| từ $(E, q)$ đến $(E, r)$, $0 < q < r$ | @exr:smby-euler-composition |
| từ $(E, r)$ đến Borel | @exr:smby-euler-borel |

::: figure fig:smby-map {fig=n23-smby-map width=0.9}
Các sự bao hàm giữa các phương pháp, với $0 < k < l$ và $0 < q < r$. Mỗi phương pháp trong một hàng lấy được tổng của mọi chuỗi mà một phương pháp ở bên trái nó lấy được tổng, với cùng tổng. Hàng trên gồm các phương pháp Cesàro và Abel, hàng dưới gồm các phương pháp Euler và Borel. Không có mũi tên nào giữa Abel và Borel.
:::

Không có mũi tên nào giữa hai phương pháp cuối, theo cả hai chiều. Chuỗi $\sum (-2)^n$ có tổng Borel $\frac13$, và không có tổng Abel (@ex:smby-borel-powers). Ví dụ tiếp theo đi theo chiều ngược lại.

::: example ex:smby-cesaro-not-borel (Một dãy khả tổng Cesàro nhưng không khả tổng Borel)
Đặt $s_n = 1$ nếu $4^j \le n \le 4^j + j 2^j$ với một $j \ge 1$ nào đó, và $s_n = 0$ với mọi $n$ khác. Trong các số $s_0, \dots, s_N$ với $4^J \le N < 4^{J+1}$ có không quá $\sum_{j \le J} (j 2^j + 1) \le 2J \, 2^J + J$ số bằng 1. Chia cho $4^J$, số này tiến tới 0. Vậy dãy khả tổng $(C, 1)$ với tổng 0, và cũng khả tổng Abel với tổng 0.

Bây giờ xét $E(T) = e^{-T} S(T)$, trung bình của các $s_n$ với các trọng số Poisson. Phân phối Poisson với tham số $T$ có kỳ vọng $T$ và phương sai $T$. Theo bất đẳng thức Chebyshev, trọng số của các $n$ với $|n - T| \ge d$ không vượt quá $\frac{T}{d^2}$. Cho $T$ nằm trong nửa ở giữa của khối $j$, tức là cách hai đầu mút của khối một khoảng ít nhất $\frac14 j 2^j$. Khi đó $1 - E(T) \le \frac{16 T}{j^2 4^j} \to 0$, vì $T \le 2 \cdot 4^j$. Gần $T = 2 \cdot 4^j$, khoảng cách đến mọi khối lớn hơn $c \, 4^j$ với một hằng số $c > 0$, và $E(T) \to 0$. Vậy $E(T)$ không có giới hạn.

Dạng tích phân là $I(T) = e^{-T} \int_0^T e^t E(t) \, dt$. Trọng số $e^{t - T}$ tập trung gần $t = T$, và các vùng ở trên có độ dài tiến tới vô cùng. Vậy $I(T)$ cũng hết lần này đến lần khác đến gần 1 rồi lại đến gần 0, và chuỗi không khả tổng Borel.
:::

::: check chk:smby-norlund
1. Cho $p_0 = p_1 = 1$ và $p_n = 0$ với $n \ge 2$. Đây là những trung bình nào, và chúng gán tổng nào cho $1 - 1 + 1 - 1 + \cdots$? So sánh với $(C, 1)$.
2. Phương pháp Nörlund với $p_n = n!$ có chính quy không?
3. Với $p_n = q_n = 1$, tìm $r_n$ và $R_n$, và nói phương pháp nào ứng với $r$.
:::
