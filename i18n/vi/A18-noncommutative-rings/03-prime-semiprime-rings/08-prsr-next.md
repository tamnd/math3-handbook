---
title: "Tiếp theo là gì"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/08-prsr-next.md
source_hash: "9fbc65e9"
translator: agent
reviewed_by: ""
---

Căn nil trên dẫn tới một câu hỏi cũ của Köthe. Các vành nửa nguyên tố dẫn tới định lý Goldie ở Chương 4.

## Câu hỏi của Köthe

Năm 1930, G. Köthe đặt ra một câu hỏi về các iđêan một phía nil [@kothe1930]. Theo ngôn ngữ của chương này, câu hỏi như sau: nếu một vành không có iđêan nil khác không nào, thì mọi iđêan trái nil của nó có phải bằng không hay không? Một dạng tương đương hỏi rằng mọi iđêan trái nil của một vành $R$ có nằm trong $\operatorname{Nil}^*(R)$ hay không. Một iđêan trái nil $L$ nằm trong iđêan $LR$, và câu hỏi là $LR$ có là nil hay không.

Với một vành Noether trái, câu trả lời là có. Theo @thm:prsr-levitzki, mọi iđêan trái nil đều nằm trong $\operatorname{Nil}_*(R)$, và đây là một iđêan nil. Levitzki trình bày định lý của mình như lời giải của một bài toán của Köthe [@levitzki1950]. Với các đại số trên một trường không đếm được, câu trả lời cũng là có. Amitsur chứng minh điều này năm 1956 [@amitsur1956], và Chương 12 đưa ra một chứng minh. Với các vành tổng quát, và với các đại số trên các trường đếm được, chúng tôi không biết câu trả lời nào đã qua phản biện, tính đến ngày 2026-12-29. Chương 12 đưa ra bốn dạng tương đương của câu hỏi, và nó kể ra các bản thảo năm 2026 khẳng định có câu trả lời và chưa qua phản biện vào ngày đó.

## Vành các thương của các vành nửa nguyên tố

Chương 2 đặt một miền thỏa điều kiện Ore vào trong một vành chia. Một vành nửa nguyên tố không nhất thiết là một miền, nên đích thay đổi: chương sau đặt một vành nửa nguyên tố $R$ vào trong một vành nửa đơn. Định lý Goldie nói rằng điều này làm được, với các phần tử chính quy làm mẫu số, khi và chỉ khi $R$ là nửa nguyên tố và thỏa hai điều kiện hữu hạn. Một trong hai điều kiện đó là một điều kiện dây chuyền trên các linh hóa tử trái. Mọi vành nửa nguyên tố Noether trái đều thỏa hai điều kiện này. Nếu $R$ là nguyên tố, thì vành các thương là $M_n(D)$ với một vành chia $D$. Chứng minh dùng @lem:prsr-utumi để tìm các phần tử không lũy linh trong một iđêan trái.

Với một vành Noether trái $R$, vành $R/\operatorname{Nil}_*(R)$ là nửa nguyên tố, và các iđêan nguyên tố tối tiểu của nó là ảnh của các $P_i$ của @thm:prsr-minimal-primes. Chương 4 chỉ ra rằng vành các thương của nó là một tích của các vành các thương của các vành nguyên tố $R/P_i$.
