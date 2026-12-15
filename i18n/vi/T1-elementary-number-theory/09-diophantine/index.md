---
title: Phương trình Diophantus
source: content/T1-elementary-number-theory/09-diophantine/index.md
source_hash: "e9f8e991"
translator: agent
reviewed_by: ""
---

Bộ ba $3, 4, 5$ thỏa mãn $3^2 + 4^2 = 5^2$, và $5, 12, 13$ cùng $20, 21, 29$ cũng vậy. Có vô hạn bộ ba như vậy không, và ta có thể liệt kê tất cả chúng không? @fig:dio-opening vẽ mọi bộ ba không có ước chung và có $c \leq 300$. Có 47 bộ ba như vậy, và chúng rải rác trên một phần tư hình tròn mà không có quy luật rõ ràng. @sec:dio-pythagoras tìm ra một công thức cho mỗi bộ ba đúng một lần.

::: figure fig:dio-opening {fig=t1-dio-opening width=0.7}
Các nghiệm nguyên thủy của $a^2 + b^2 = c^2$ với $c \leq 300$, mỗi nghiệm được vẽ thành hai điểm $(a, b)$ và $(b, a)$. Một nghiệm có cạnh huyền $c$ nằm trên đường tròn nét đứt bán kính $c$ khi $c$ bằng 100, 200 hoặc 300, và nằm giữa các đường tròn này trong các trường hợp khác.
:::

Một phương trình cần giải trong các số nguyên, hoặc trong các số hữu tỉ, là một phương trình Diophantus, theo tên Diophantus thành Alexandria. Khác với một phương trình trên các số thực, nó không có phương pháp giải tổng quát. Mỗi phương trình cần một ý tưởng riêng: một phân tích nhân tử, một đồng dư thức, một chặn, hoặc một lập luận rằng một nghiệm sẽ cho một nghiệm nhỏ hơn. Chương này tập hợp các ý tưởng đó. Nó chứng minh rằng $x^4 + y^4 = z^2$ không có nghiệm nguyên dương, tìm mọi điểm hữu tỉ trên một đường tròn, và kết thúc bằng câu chuyện dài về định lý lớn Fermat.

## Mục tiêu

Sau chương này, bạn có thể:

- giải một phương trình bằng cách phân tích nhân tử, loại trừ nó bằng một đồng dư thức, hoặc đưa nó về hữu hạn trường hợp bằng một chặn;
- viết ra mọi bộ ba Pythagore nguyên thủy, bằng cách phân tích nhân tử và bằng các đường thẳng qua một điểm của đường tròn đơn vị;
- thực hiện một lập luận bằng phương pháp xuống thang vô hạn, và dùng nó để chứng minh rằng $x^4 + y^4 = z^2$ không có nghiệm dương;
- tìm mọi điểm hữu tỉ của một đường cônic từ một điểm hữu tỉ của nó, và kiểm tra $ax^2 + by^2 + cz^2 = 0$ bằng các điều kiện Legendre;
- giải $y^2 = x^3 - 2$ trong $\mathbb{Z}[\sqrt{-2}]$ và loại trừ $y^2 = x^3 + 7$, và phát biểu giả thuyết Catalan và định lý lớn Fermat.

## Kiến thức cần có

Từ F1, bạn cần [[greatest-common-divisor|ước chung lớn nhất]], nghiệm của $ax + by = c$ (@prop:div-linear-solvable), [[congruence|đồng dư]] và [[well-ordering-principle|nguyên lý sắp thứ tự tốt]]. Từ tập này, bạn cần các thặng dư bậc hai của Chương 3, luật bổ sung cho $-1$ (@thm:qres-supplements), và các số nguyên Gauss của @sec:sqs-gaussian. Chương 8 cung cấp phương trình Pell cho một số bài tập.
