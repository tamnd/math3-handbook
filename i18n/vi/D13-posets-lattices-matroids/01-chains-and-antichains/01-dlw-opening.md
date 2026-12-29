---
title: "Mười số"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/01-dlw-opening.md
source_hash: "87eb1611"
translator: agent
reviewed_by: ""
---

Sắp thứ tự các số $1, 2, \dots, 10$ theo quan hệ chia hết: $x \le y$ khi $x$ chia hết $y$. Hai số so sánh được khi một trong hai số chia hết số kia. Khi đó $2$ và $6$ so sánh được, nhưng $4$ và $6$ thì không. Mục này nêu hai câu hỏi về tập sắp thứ tự ấy và trả lời cả hai kèm một lý do mà bạn có thể kiểm tra bằng tay.

Câu hỏi thứ nhất: có thể chia mười số thành ít nhất bao nhiêu xích? Một xích là một tập số trong đó mỗi số chia hết mọi số lớn hơn nó. @fig:dlw-ten cho năm xích:

$$ \{1, 2, 4, 8\}, \quad \{3, 6\}, \quad \{5, 10\}, \quad \{7\}, \quad \{9\} . $$ {#eq:dlw-five-chains}

Bốn xích là không đủ. Năm số $6, 7, 8, 9, 10$ đôi một không so sánh được: không số nào chia hết một số khác, vì hai lần số nhỏ nhất đã là $12$. Một xích chứa nhiều nhất một trong năm số này, nên mỗi phủ bằng xích cần ít nhất năm xích.

Câu hỏi thứ hai: có thể chia các số thành ít nhất bao nhiêu phản xích? Một phản xích là một tập gồm các số đôi một không so sánh được. Bốn phản xích là đủ:

$$ \{1\}, \quad \{2, 3, 5, 7\}, \quad \{4, 6, 9, 10\}, \quad \{8\} . $$ {#eq:dlw-four-antichains}

Ba phản xích là không đủ. Các số $1, 2, 4, 8$ lập thành một xích, và một phản xích chứa nhiều nhất một trong các số đó.

Trong cả hai câu trả lời, mỗi phủ đều đi kèm một tập, và tập này chứng minh rằng không có phủ nào nhỏ hơn. Với các xích, chứng minh là một phản xích có cùng kích thước. Với các phản xích, đó là một xích có cùng kích thước. Có phải lúc nào cũng có một lý do như vậy không? Với mỗi tập sắp thứ tự hữu hạn, số xích ít nhất có bằng số phần tử của một phản xích lớn nhất không? Số phản xích ít nhất có bằng số phần tử của một xích dài nhất không?

Câu trả lời cho cả hai câu hỏi là có. Phát biểu thứ hai là định lý Mirsky, và chứng minh của nó chỉ cần một đoạn văn. Phát biểu thứ nhất là định lý Dilworth, và nó cần nhiều công sức hơn. Hai phát biểu trông giống nhau, nhưng chứng minh của phát biểu thứ hai không thể lật lại thành chứng minh của phát biểu thứ nhất.

Mọi tập sắp thứ tự trong chương này đều hữu hạn, trừ khi một phát biểu nói khác đi. Các bài tập ở cuối chương thử các phát biểu trên những tập sắp thứ tự vô hạn.

@sec:dlw-width định nghĩa độ rộng và chiều cao, và chứng minh nửa dễ của cả hai định lý. @sec:dlw-mirsky chứng minh định lý Mirsky, và @sec:dlw-dilworth chứng minh định lý Dilworth. @sec:dlw-sequences áp dụng chúng cho các dãy số và cho các đoạn. @sec:dlw-matchings nối các phủ bằng xích với các cặp ghép và cho một thuật toán. @sec:dlw-maximum nghiên cứu tập tất cả các phản xích lớn nhất, và @sec:dlw-families đi tiếp tới hợp của nhiều phản xích và tới các đồ thị hoàn hảo.

::: check chk:dlw-opening

1. Chia các số từ 1 đến 10 thành năm xích theo một cách khác với @eq:dlw-five-chains.
2. Tìm một tập gồm năm số đôi một không so sánh được trong các số từ 1 đến 10 mà không phải là $\{6, 7, 8, 9, 10\}$.
3. Chỉ ra rằng để phủ các số từ 1 đến 12 với quan hệ chia hết, cần ít nhất sáu xích, và cần ít nhất bốn phản xích.
:::
