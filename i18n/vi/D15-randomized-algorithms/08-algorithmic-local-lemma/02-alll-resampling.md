---
title: "Thuật toán lấy mẫu lại cho ta những gì"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/02-alll-resampling.md
source_hash: "1bf5a7c9"
translator: agent
reviewed_by: ""
---

Mục này nhắc lại bổ đề địa phương và thuật toán của Moser và Tardos từ D4 Chương 5, và áp dụng chúng cho công thức vòng. Mục này không chứng minh điều gì mới. Nó cho thấy các cận cũ cho những con số nào, để các mục sau có thể làm tốt hơn.

## Bổ đề trên vòng

Trong khung cảnh của @def:lll-resampling, có các biến ngẫu nhiên độc lập $X_1, \dots, X_m$ và các biến cố $A_1, \dots, A_n$. Biến cố $A_i$ được xác định bởi các biến $X_v$ với $v \in S_i$, và $\Gamma(i)$ là tập các $j \ne i$ với $S_j \cap S_i \ne \emptyset$. Biến cố $A_j$ ở gần $A_i$ khi $j \in \Gamma(i) \cup \{i\}$. Với công thức vòng, các biến là $x_1, \dots, x_{16}$, biến cố $A_i$ là “$C_i$ sai”, và $\Gamma(i) = \{i - 1, i + 1\}$, với các chỉ số lấy theo môđun $8$.

Bổ đề đối xứng (@cor:lll-symmetric) cần $e p (d + 1) \le 1$. Ở đây $p = 1/8$ và $d = 2$, và $3e/8 \approx 1.019 > 1$, nên điều kiện này không thỏa. Bổ đề tổng quát (@thm:lll-general) với các trọng số $x_i = 1/3$ thì đúng, như trong @ex:lll-ring-weights:

$$
x_i \prod_{j \in \Gamma(i)} (1 - x_j) = \frac{1}{3} \cdot \frac{4}{9} = \frac{4}{27} \approx 0.148 \ge \frac{1}{8}.
$$

Vậy $\mathbb{P}(\varphi \text{ đúng}) \ge (2/3)^8 \approx 0.0390$. Giá trị thật $577/2048 \approx 0.2817$ lớn hơn khoảng $7$ lần.

Với các công thức, @thm:lll-ksat đòi hỏi $e(d + 1) \le 2^k$ khi mỗi mệnh đề tuyển gặp nhiều nhất $d$ mệnh đề tuyển khác. Với $k = 3$, điều này chỉ cho phép $d \le 1$, vì $2e \approx 5.44 \le 8 < 3e \approx 8.15$. Vậy công thức vòng, với $d = 2$, nằm ngoài @thm:lll-ksat. Với $k = 10$, điều này cho phép $d \le 375$, vì $376 e \approx 1022.1 \le 1024 < 377 e \approx 1024.8$.

## Cận của Moser và Tardos

@thm:lll-moser-tardos chặn số lần lấy mẫu lại trung bình bằng @eq:lll-moser-tardos. Với vòng, cận này là $8 \cdot (1/3)/(2/3) = 4$.

Chứng minh của @thm:lll-moser-tardos giữ bản ghi $C(1), C(2), \dots$ của các biến cố được lấy mẫu lại. Với mỗi bước $t$, nó dựng cây chứng kiến $\tau(t)$ của @def:lll-witness-tree. Theo @lem:lll-witness-tree, một cây cố định xuất hiện với xác suất không quá tích các xác suất của các nhãn của nó.

::: example ex:alll-ring-witness (Các cây chứng kiến của lần chạy bằng tay)
Lần chạy của @ex:alll-ring-run có bản ghi $C_1, C_2, C_5, C_5$.

1. Cây $\tau(4)$ có gốc $C_5$. Bước $3$ lấy mẫu lại $C_5$, là biến cố ở gần gốc, nên nó trở thành một con của gốc. Các bước $2$ và $1$ lấy mẫu lại $C_2$ và $C_1$, là các biến cố không ở gần $C_5$. Vậy $\tau(4)$ là một đường đi có hai đỉnh, và @lem:lll-witness-tree chặn xác suất của nó bởi $(1/8)^2 = 1/64$.
2. Cây $\tau(3)$ là đỉnh đơn $C_5$, vì $C_2$ và $C_1$ không ở gần $C_5$.
3. Cây $\tau(2)$ có gốc $C_2$ với con $C_1$, vì $C_1$ có chung $x_3$ với $C_2$.
4. Cây $\tau(1)$ là đỉnh đơn $C_1$.

Một cây có $s$ đỉnh có cận $8^{-s}$. Các lần chạy dài cần các cây lớn, và các cây lớn thì hiếm. Đây là ý tưởng của toàn bộ chứng minh.
:::

## Các mục sau làm gì

Các cây chứng kiến cần một cách dựng cẩn thận và một phép ghép cặp với các chồng giá trị ngẫu nhiên. @sec:alll-incompressible và @sec:alll-entropy đưa ra một chứng minh ngắn hơn cho một dạng yếu hơn, bằng phương pháp trong bài báo đầu tiên của Moser [@moser2009]. Chứng minh này cần cận khoảng $2^{k-3}$ thay cho $2^k/e$ trên số láng giềng của một mệnh đề tuyển, nên nó mất một thừa số khoảng $8/e \approx 2.94$. Đổi lại, chứng minh chỉ là một phép đếm các xâu bit, và cùng phép đếm đó chứng minh được những kết quả mà không bổ đề địa phương nào áp dụng được (@exr:alll-squares).

::: check chk:alll-resampling

1. Giả sử lần chạy của @ex:alll-ring-run có một bước $5$ lấy mẫu lại $C_4$. Cây chứng kiến $\tau(5)$ là gì, và @lem:lll-witness-tree cho cận nào đối với nó?
:::
