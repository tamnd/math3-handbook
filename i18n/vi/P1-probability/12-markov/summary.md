---
title: Tóm tắt
source: content/P1-probability/12-markov/summary.md
source_hash: "2d3f1bd6"
translator: agent
reviewed_by: ""
---

- Một xích Markov với ma trận chuyển $P$ là một dãy ngẫu nhiên $X_0, X_1, \dots$ trong một tập đếm được $S$, trong đó trạng thái kế tiếp, khi biết toàn bộ quá khứ, có phân phối $P(X_n, \cdot)$ (@def:markov-chain). Xác suất của một đường đi là tích của xác suất ban đầu và các xác suất chuyển dọc theo nó (@prop:markov-path). Một xích là một bước ngẫu nhiên trên đồ thị chuyển có trọng số của nó.
- Các xác suất $n$ bước là các tổng theo các hành trình độ dài $n$, và chúng thỏa mãn các phương trình Chapman-Kolmogorov $P^{m+n}(i, j) = \sum_k P^m(i, k) P^n(k, j)$ (@thm:chapman-kolmogorov). Phân phối tại thời điểm $n$ là $\mathbb{P}(X_n = j) = \sum_i \mu(i) P^n(i, j)$. Với ma trận, $P^n$ là lũy thừa bậc $n$ của $P$, như phần liên hệ của @sec:markov-n-step cho thấy.
- Các trạng thái đến được nhau tạo thành các lớp liên thông (@def:communicating-class). Một xích chỉ có một lớp là tối giản (@def:irreducible-chain). Chu kỳ của một trạng thái là ước chung lớn nhất của các thời điểm quay lại của nó, và nó như nhau với mọi trạng thái của một lớp (@def:period, @prop:markov-period-class). Một xích hữu hạn, tối giản, không tuần hoàn có $P^n(i, j) > 0$ với mọi $i, j$ và mọi $n$ đủ lớn (@prop:markov-positive-power).
- Các xác suất chạm và thời gian chạm trung bình là nghiệm của các phương trình bước đầu, và các xác suất chạm là nghiệm không âm nhỏ nhất của chúng (@thm:first-step-analysis). Trong bài toán phá sản của con bạc với $\rho = \frac{q}{p} \ne 1$, xác suất phá sản từ $i$ là $\frac{\rho^i - \rho^N}{1 - \rho^N}$ (@prop:gamblers-ruin).
- Một trạng thái là hồi quy nếu xích quay lại nó với xác suất 1, và điều này đúng khi và chỉ khi $\sum_n P^n(i, i) = \infty$ (@thm:recurrence-criterion). Tính hồi quy là một tính chất của lớp. Bước ngẫu nhiên đơn giản trên $\mathbb{Z}^d$ là hồi quy với $d \le 2$ và tạm thời với $d \ge 3$ (@thm:polya-recurrence).
- Một phân phối dừng $\pi$ thỏa mãn $\sum_i \pi(i) P(i, j) = \pi(j)$ với mỗi $j$ (@def:stationary-distribution). Một xích hữu hạn tối giản có đúng một phân phối dừng, và $\pi(i) = \frac{1}{\mathbb{E}_i[T_i]}$, nghịch đảo của thời gian quay lại trung bình (@thm:stationary-exists-unique). Phép lặp lũy thừa tính $\pi$ (@alg:power-iteration).
- Với một xích hữu hạn, tối giản, không tuần hoàn, $d_{TV}(\mu P^n, \pi) \le C \alpha^n$ với $\alpha < 1$, với mỗi phân phối ban đầu $\mu$ (@thm:markov-convergence). Chứng minh chạy hai bản sao của xích cho đến khi chúng gặp nhau, và bất đẳng thức ghép cặp chặn khoảng cách bởi xác suất để chúng chưa gặp nhau (@lem:coupling-inequality).
- Định lý ergodic: tỉ lệ trong $n$ bước đầu mà một xích hữu hạn tối giản ở tại $i$ hội tụ về $\pi(i)$ với xác suất 1, kể cả với một xích tuần hoàn (@thm:markov-ergodic). Nếu $\pi(i) P(i, j) = \pi(j) P(j, i)$ với mọi $i, j$, thì $\pi$ là dừng và xích là khả nghịch (@prop:detailed-balance-stationary). Bước ngẫu nhiên trên một đồ thị liên thông có $\pi(v) = \frac{\deg v}{2|E|}$, và PageRank là phân phối dừng của một người lướt web ngẫu nhiên với hệ số tắt dần $0.85$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(i, j)$ | xác suất chuyển P(i, j) của một xích Markov, xác suất của một bước từ trạng thái i đến trạng thái j | @sec:markov-property |
| $P^n(i, j)$ | xác suất chuyển n bước P^n(i, j), xác suất ở tại j sau n bước từ i | @sec:markov-n-step |
| $\pi$ | một phân phối dừng của một xích Markov, một phân phối trên các trạng thái với sum_i pi(i) P(i, j) = pi(j) | @sec:markov-stationary |
| $d_{TV}(\mu, \nu)$ | khoảng cách biến phân toàn phần giữa hai phân phối, hiệu lớn nhất của các xác suất của một biến cố | @sec:markov-convergence |
