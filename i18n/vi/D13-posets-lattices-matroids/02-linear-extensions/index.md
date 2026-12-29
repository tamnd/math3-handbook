---
title: "Mở rộng tuyến tính và giả thuyết 1/3-2/3"
source: content/D13-posets-lattices-matroids/02-linear-extensions/index.md
source_hash: "1889c64d"
translator: agent
reviewed_by: ""
---

Có nhiều cách xếp một tập sắp thứ tự hữu hạn thành một hàng, sao cho mỗi phần tử đứng sau mọi phần tử nằm dưới nó. Một hàng như vậy là một mở rộng tuyến tính. Chương này đếm các mở rộng tuyến tính, và hỏi một câu hỏi duy nhất chia chúng ra sao: $x$ có đứng trước $y$ không? Giả thuyết $1/3$-$2/3$ nói rằng, với mỗi tập sắp thứ tự không phải là xích, có một câu hỏi chia chúng với tỉ lệ ít nhất là 1:2. @fig:lnx-judge cho thấy trường hợp nhỏ nhất, trong đó tỉ lệ 1:2 là tốt nhất.

::: figure fig:lnx-judge {fig=d13-lnx-judge width=0.7}
Bên trái: tập sắp thứ tự $2 + 1$, với $a < b$ và một phần tử thứ ba $c$ không so sánh được với phần tử nào trong hai phần tử đó. Bên phải: ba mở rộng tuyến tính của nó, mỗi mở rộng đọc từ dưới lên trên. Câu hỏi “$a$ có đứng trước $c$ không?” chia chúng theo tỉ lệ 1:2: một mở rộng có $c$ trước $a$, và hai mở rộng có $a$ trước $c$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng mỗi tập sắp thứ tự hữu hạn là giao của các mở rộng tuyến tính của nó, và nối hai mở rộng tuyến tính bằng các phép đổi chỗ hai phần tử kề nhau;
- đếm các mở rộng tuyến tính bằng một bảng theo các tập dưới, cho các tổng của tập sắp thứ tự, cho các rừng và cho tích của hai xích;
- tính đa thức thứ tự và đọc số mở rộng tuyến tính từ hệ số cao nhất của nó;
- tính các tỉ phần $p(x, y)$ và hằng số cân bằng $\delta(P)$, và chặn số câu hỏi mà việc sắp xếp cần đến;
- chứng minh giả thuyết $1/3$-$2/3$ cho các tập sắp thứ tự có độ rộng $2$, và phát biểu những gì đã biết, và những gì mới chỉ được tuyên bố, cho các tập sắp thứ tự khác.

## Kiến thức cần có

Bạn cần tập sắp thứ tự, [[poset-chain|xích]] và [[antichain|phản xích]] từ D2 (@def:mob-chain, @def:mob-antichain), và độ rộng của Chương 1 (@def:dlw-width). @sec:lnx-extensions dùng [[topological-order|thứ tự tôpô]] của đồ thị có hướng từ D3 (@thm:dig-topological-order). @sec:lnx-counting dùng các đường đi trên lưới và [[catalan-number|số Catalan]] từ D1 (@cor:bin-paths-below, @thm:catalan-formula). @sec:lnx-balance dùng [[decision-tree|cây quyết định]], và @sec:lnx-width-two dùng định lý Dilworth (@thm:dlw-dilworth).
