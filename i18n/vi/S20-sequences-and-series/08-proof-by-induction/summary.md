---
title: Tóm tắt
source: content/S20-sequences-and-series/08-proof-by-induction/summary.md
source_hash: "d3809106"
translator: agent
reviewed_by: ""
---

1. Một quy luật đúng trong nhiều trường hợp có thể sai về sau. Số $n^2 + n + 41$ là số nguyên tố với $n = 0$ đến $39$ nhưng $p(40) = 41^2$, và $2^{32} + 1$ chia hết cho 641. Các phép kiểm tra có thể bác bỏ một mệnh đề nhưng không bao giờ chứng minh được nó với mọi $n$.
2. Nguyên lý quy nạp: nếu $P(1)$ đúng, và $P(n)$ kéo theo $P(n + 1)$ với mọi $n \ge 1$, thì $P(n)$ đúng với mọi $n \ge 1$. Nguyên lý này suy ra từ sự kiện mọi tập khác rỗng các số tự nhiên đều có một phần tử nhỏ nhất.
3. Một chứng minh quy nạp có một bước cơ sở, là chứng minh của $P(1)$, và một bước quy nạp, là chứng minh rằng $P(n)$ kéo theo $P(n + 1)$. Trong bước quy nạp, giả sử $P(n)$ là giả thiết quy nạp.
4. Hãy viết bước quy nạp theo thứ tự sau: giả sử $P(n)$, viết đầy đủ mục tiêu $P(n + 1)$, bắt đầu từ một vế của mục tiêu, dùng giả thiết, và đi tới vế kia. Đừng bao giờ giả sử mục tiêu.
5. Với một tổng, tổng đến $n + 1$ là tổng đến $n$ cộng với số hạng có $n + 1$ thay cho $n$. Quy nạp chứng minh tổng Gauss, tổng các số lẻ, tổng của cấp số nhân và $\frac12 + \dots + \frac1{2^n} = 1 - \frac1{2^n}$.
6. Quy nạp chứng minh một công thức nhưng không tìm ra công thức đó. Hãy tính các giá trị đầu, đoán, rồi chứng minh. Câu đố tòa tháp có $M_{n + 1} = 2M_n + 1$, và quy nạp chứng minh $M_n = 2^n - 1$.
7. Với tính chia hết, hãy viết biểu thức ứng với $n + 1$ thành biểu thức ứng với $n$ cộng với một bội của số chia: $n^3 + 2n$ chia hết cho 3, và $5^n - 1$ chia hết cho 4.
8. Một hàng quân domino có thể bắt đầu tại bất kỳ số tự nhiên $m$ nào. Vậy $2^n > n^2$ với $n \ge 5$ và $1 \cdot 2 \cdots n > 2^n$ với $n \ge 4$.
9. Cần cả hai phần. Mệnh đề “$n^2 + n$ là số lẻ” có bước quy nạp nhưng không có bước cơ sở. Các số nguyên tố của Euler có bước cơ sở nhưng không có bước quy nạp. Lập luận về những con ngựa sai vì bước quy nạp không đúng với $n = 1$.
10. Trong quy nạp mạnh, bước quy nạp có thể dùng tất cả $P(m), \dots, P(n)$. Nó chứng minh rằng mọi $n \ge 2$ là một tích của các số nguyên tố, và với hai bước cơ sở, nó chứng minh các sự kiện về các số Fibonacci. Các chứng minh của Chương 7 cho câu đố tòa tháp và cho công thức Binet là các chứng minh quy nạp, và quy nạp chứng minh đẳng thức Cassini $F_{n + 1}F_{n - 1} - F_n^2 = (-1)^n$.
