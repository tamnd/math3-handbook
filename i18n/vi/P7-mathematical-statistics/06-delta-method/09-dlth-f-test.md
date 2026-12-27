---
title: "Kiểm định F khi sai số không có phân phối chuẩn"
source: content/P7-mathematical-statistics/06-delta-method/09-dlth-f-test.md
source_hash: "4933aaa4"
translator: agent
reviewed_by: ""
---

Kiểm định $F$ của P2 là chính xác khi các sai số có phân phối chuẩn. Với các sai số khác, kiểm định này đúng trong giới hạn nếu không có quan sát riêng lẻ nào ảnh hưởng lớn đến kết quả khớp mô hình. Đây là một điều kiện về thiết kế.

Với mỗi $n$, cho $y = X \beta + e$ với một ma trận cố định $X$ cỡ $n \times p$ có hạng $p$. Gọi $\mathcal{H} = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$ là ma trận mũ, với các phần tử đường chéo $h_{ii}$. Giả thuyết là $C \beta = 0$ với một ma trận $C$ cỡ $q \times p$ có hạng $q$, và $F$ là thống kê @eq:nlm-f. Các số $p$ và $q$ không phụ thuộc vào $n$, nhưng $X$ và $C$ có thể phụ thuộc vào $n$.

::: theorem thm:dlth-f-test (Kiểm định F với mẫu lớn) {lean="none: không có trong Mathlib"}
Cho các sai số $e_i$ độc lập có cùng một phân phối, với kỳ vọng $0$ và phương sai $\sigma^2 \in (0, \infty)$. Giả sử giả thuyết đúng, và $\max_i h_{ii} \to 0$ khi $n \to \infty$. Khi đó $q F \Rightarrow \chi^2_q$.
:::

::: proof
*Mẫu số.* Ở đây $\operatorname{RSS} = \sum_i e_i^2 - e^{\mathsf T} \mathcal{H} e$, và $e^{\mathsf T} \mathcal{H} e \ge 0$ có kỳ vọng $\sigma^2 \operatorname{tr} \mathcal{H} = p \sigma^2$. Vậy số hạng này là $O_P(1)$ theo bất đẳng thức Markov. Luật số lớn áp dụng cho các biến $e_i^2$ cho ta $\operatorname{RSS}/(n - p) \to \sigma^2$ theo xác suất.

*Tử số.* Gọi $\mathcal{H}_0$ là phép chiếu trực giao lên $\{ X \beta : C \beta = 0 \}$, một không gian con có số chiều $p - q$ của không gian cột của $X$. Dưới giả thuyết, $\operatorname{RSS}_0 - \operatorname{RSS} = e^{\mathsf T} (\mathcal{H} - \mathcal{H}_0) e$. Ma trận $\mathcal{H} - \mathcal{H}_0$ là một phép chiếu có hạng $q$. Vậy nó bằng $U U^{\mathsf T}$ với một ma trận $U$ cỡ $n \times q$ và $U^{\mathsf T} U = \mathbf{1}_q$, và $\operatorname{RSS}_0 - \operatorname{RSS} = \lvert S_n \rvert^2$ với $S_n = U^{\mathsf T} e$. Gọi $u_i$ là hàng $i$ của $U$. Khi đó $\lvert u_i \rvert^2 = (\mathcal{H} - \mathcal{H}_0)_{ii} \le h_{ii}$.

*Giới hạn của $S_n$.* Cho $t \in \mathbb{R}^q$ với $\lvert t \rvert = 1$. Khi đó $t^{\mathsf T} S_n = \sum_i a_i e_i$ với $a_i = t^{\mathsf T} u_i$, $\sum_i a_i^2 = 1$ và $a_i^2 \le m_n = \max_i h_{ii}$. Tổng Lindeberg của các biến $a_i e_i / \sigma$ không vượt quá $\sigma^{-2} E e_1^2 \mathbf{1} \{ m_n e_1^2 > \varepsilon^2 \sigma^2 \} \to 0$. Vậy @thm:lind-lindeberg-feller cho $t^{\mathsf T} S_n \Rightarrow N(0, \sigma^2)$, và @thm:chf-cramer-wold cho $S_n \Rightarrow N(0, \sigma^2 \mathbf{1}_q)$. Do đó $\lvert S_n \rvert^2 / \sigma^2 \Rightarrow \chi^2_q$, và $q F$ là đại lượng này chia cho một biến hội tụ đến $1$.
:::

Định lý này chứng minh @prop:nlm-large-sample. Giá trị tới hạn của $F(q, n - p)$ nhân với $q$ hội tụ đến giá trị tới hạn của $\chi^2_q$, nên kiểm định $F$ thông thường có mức đúng trong giới hạn.

::: example ex:dlth-signs (Các sai số cộng và trừ một)
So sánh hai nhóm, mỗi nhóm $10$ quan sát, với các sai số $\pm 1$, mỗi giá trị có xác suất $\frac12$. Mọi $h_{ii}$ bằng $\frac1{10}$. Lấy tổng trên mọi kết quả có thể, ta được $P(F > 3.841) = 0.052$. Với giá trị tới hạn $4.414$ của $F(1, 18)$, kích thước là $0.042$.

Bây giờ cho nhóm thứ nhất có một quan sát và nhóm thứ hai có $n - 1$ quan sát. Quan sát đầu tiên có $h_{11} = 1$ với mỗi $n$. Trong giới hạn, $F$ là bình phương của một sai số $e_1 / \sigma$. Với các sai số $\pm 1$, ta được $F \to 1$ theo xác suất, và kiểm định không bao giờ bác bỏ. Cho các sai số bằng $3$ với xác suất $0.1$ và bằng $-\frac13$ với xác suất $0.9$, khi đó kỳ vọng là $0$ và phương sai là $1$. Khi đó $F$ gần $9$ với xác suất $0.1$ và gần $\frac19$ trong trường hợp còn lại. Trong giới hạn, kiểm định bác bỏ với xác suất $0.1$, không phải $0.05$.
:::

::: check chk:dlth-f-test
1. Tính các $h_{ii}$ với $a$ nhóm có cỡ $n_1, \ldots, n_a$. Khi nào giá trị lớn nhất trong chúng tiến tới $0$?
2. Vì sao $\sum_i h_{ii} = p$? Điều kiện $\max_i h_{ii} \to 0$ cho biết gì về $p/n$?
3. Chứng minh dùng điều kiện mọi sai số có cùng phương sai ở chỗ nào?
:::
