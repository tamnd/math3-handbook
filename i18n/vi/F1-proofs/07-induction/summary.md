---
title: Tóm tắt
source: content/F1-proofs/07-induction/summary.md
source_hash: "362d35b9"
translator: agent
reviewed_by: ""
---

- Trong sách này, các số tự nhiên $\mathbb{N} = \{0, 1, 2, \dots\}$ bắt đầu từ 0. Tính chất cuối cùng của chúng, tiên đề quy nạp, nói rằng một tập con của $\mathbb{N}$ chứa 0 và đóng dưới phép lấy số liền sau $n \mapsto n + 1$ thì bằng toàn bộ $\mathbb{N}$ (@def:natural-numbers).
- Một chứng minh bằng quy nạp chứng minh $P(0)$, tức bước cơ sở, và $P(k) \Rightarrow P(k + 1)$ với mỗi $k$, tức bước quy nạp; khi đó $P(n)$ đúng với mỗi $n$ (@thm:induction). Điểm bắt đầu có thể là một số $m$ bất kỳ thay cho 0 (@cor:ind-start-at-m).
- Quy nạp chứng minh các tổng như $1 + 2 + \dots + n = n(n + 1)/2$ (@prop:gauss-sum) và tổng cấp số nhân (@prop:finite-geometric-sum), các bất đẳng thức như bất đẳng thức Bernoulli (@prop:bernoulli-inequality), các tính chất chia hết và các cách lát bằng tromino. Một mệnh đề mạnh hơn có thể dễ chứng minh hơn, vì nó cho một giả thiết quy nạp mạnh hơn.
- Một chứng minh sai bằng quy nạp thường không đúng ở bước đầu tiên mà lập luận được dùng, như trong ví dụ những con ngựa của @pit:ind-horses, hoặc thiếu một bước cơ sở.
- Quy nạp mạnh giả sử $P(0), \dots, P(k)$ để chứng minh $P(k + 1)$ (@thm:strong-induction). Nó suy ra từ quy nạp thông thường, và nó chứng minh rằng mỗi $n \geq 2$ là một tích các số nguyên tố. Số bước cơ sở được quyết định bởi việc bước quy nạp lùi về bao xa.
- Mỗi tập con khác rỗng của $\mathbb{N}$ có một phần tử nhỏ nhất (@thm:well-ordering), và nguyên lý này cho lại quy nạp. Nó là nền tảng của phương pháp phản ví dụ nhỏ nhất, như trong chứng minh $\sqrt{2}$ là số vô tỉ bằng mẫu số nhỏ nhất.
- Một định nghĩa đệ quy cho một giá trị ban đầu và một quy tắc tính giá trị tiếp theo từ các giá trị trước đó; nó định nghĩa nhiều nhất một dãy (@prop:recursion-unique). Ký hiệu tổng và ký hiệu tích, lũy thừa, giai thừa và các số Fibonacci có định nghĩa kiểu này, với tổng rỗng bằng 0 và tích rỗng bằng 1.
- Phép đệ quy cho $F_n$, nếu chạy đúng như được viết, thực hiện $2F_{n+1} - 1$ lời gọi; phép lặp của @alg:fib-iter thực hiện $n$ phép cộng. Quy nạp chứng minh một bất biến vòng lặp.
- Quy tắc Pascal định nghĩa các hệ số nhị thức (@def:binomial-coefficient). Chúng bằng $n!/(k!(n - k)!)$, chúng đếm các tập con có $k$ phần tử, và chúng là các số trong $(a + b)^n = \sum_{k} \binom{n}{k} a^k b^{n-k}$ (@thm:binomial-theorem).
- Trong Lean, `induction n with | zero => ... | succ k ih => ...` cho bước cơ sở và bước quy nạp cùng giả thiết `ih` của nó; `Finset.sum_range_succ` là quy tắc đệ quy của tổng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{N}$ | tập các số tự nhiên 0, 1, 2, và cứ thế | @sec:natural-numbers |
| $\sum_{i=1}^{n} a_i$ | tổng các số hạng $a_i$ với $i$ từ 1 đến $n$, với tổng rỗng bằng 0 | @sec:recursive-definitions |
| $\prod_{i=1}^{n} a_i$ | tích các số hạng $a_i$ với $i$ từ 1 đến $n$, với tích rỗng bằng 1 | @sec:recursive-definitions |
| $n!$ | giai thừa của $n$, tích các số từ 1 đến $n$, với $0! = 1$ | @sec:recursive-definitions |
| $F_n$ | số Fibonacci có chỉ số $n$ | @sec:recursive-definitions |
| $\binom{n}{k}$ | hệ số nhị thức $n$ chọn $k$ | @sec:binomial-theorem |
