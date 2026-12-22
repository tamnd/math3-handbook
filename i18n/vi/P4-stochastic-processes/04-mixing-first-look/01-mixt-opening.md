---
title: Bảy lần xáo
source: content/P4-stochastic-processes/04-mixing-first-look/01-mixt-opening.md
source_hash: "6240a808"
translator: agent
reviewed_by: ""
---

Bạn phải xáo một bộ bài 52 lá bao nhiêu lần? Để trả lời, ta cần một mô hình của phép xáo và một thước đo khoảng cách giữa một phân phối trên $52!$ thứ tự và phân phối đều.

Mô hình là phép xáo bài kiểu riffle mà Mục 4.5 định nghĩa. Cắt bộ bài ở gần giữa rồi để hai xấp bài đan vào nhau. Thước đo là [[total-variation-distance|khoảng cách biến phân toàn phần]] của P1 (@def:total-variation). Nó là hiệu lớn nhất giữa các xác suất mà hai phân phối gán cho cùng một biến cố. Sau $k$ lần xáo một bộ bài có thứ tự đã biết, khoảng cách đến phân phối đều được cho trong bảng sau và trong @fig:mixt-opening:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| khoảng cách | 1.000 | 1.000 | 1.000 | 1.000 | 0.924 | 0.614 | 0.334 | 0.167 | 0.085 | 0.043 |

Không gian trạng thái có $52! \approx 8 \cdot 10^{67}$ phần tử, nên không chương trình nào chứa nổi phân phối này. Một công thức của Bayer và Diaconis ở Mục 4.5 đưa tổng trên mọi thứ tự về một tổng gồm 52 số hạng, và một chương trình tính nó bằng phân số chính xác.

::: figure fig:mixt-opening {fig=p4-mixt-opening width=1.0}
Bảng trên dưới dạng đồ thị. Đường nét đứt tại $\frac14$ là mức mà chương dùng để nói rằng một xích đã trộn đều.
:::

Đường cong cho thấy kế hoạch của chương. Trong bốn lần xáo đầu, dường như không có gì xảy ra. Khoảng cách sụt xuống trong khoảng từ 5 đến 8 lần xáo. Sau đó, mỗi lần xáo thêm làm khoảng cách giảm đi một nửa. Câu “bảy lần xáo là đủ” là một khẳng định về chỗ sụt này, và nó phụ thuộc vào mức mà ta chấp nhận. Với mức $\frac12$ câu trả lời là 7, với $\frac14$ là 8, và với $0.05$ là 10.

Khoảng cách $0.334$ sau 7 lần xáo có nghĩa gì với một người chơi? Với mỗi biến cố $B$, chẳng hạn “lá bài đầu tiên là một quân át”, các xác suất của $B$ dưới hai phân phối chênh nhau không quá $0.334$. Ngoài ra, có một biến cố đạt đúng hiệu này. Khoảng cách này là một trọng tài khắt khe, vì nó xét biến cố tệ nhất.

## Các câu hỏi

Một phép xáo là một xích Markov trên tập các thứ tự, và phân phối dừng của nó là phân phối đều. Cùng một câu hỏi đặt ra cho mọi xích hữu hạn, tối giản và không tuần hoàn: sau bao nhiêu bước thì phân phối của $X_t$ gần $\pi$, khi xuất phát từ điểm tệ nhất?

Định lý của P1 cho $d_{TV}(\mu P^t, \pi) \le C \alpha^t$ với các hằng số $C$ và $\alpha < 1$ phụ thuộc vào xích (@thm:markov-convergence). Nhưng các hằng số của nó đến từ phần tử nhỏ nhất của một lũy thừa của $P$, và với một bộ bài chúng vô dụng. Ta cần các cận có con số cụ thể, và ta muốn biết chúng tăng thế nào theo cỡ của bài toán: theo số lá bài $n$, hay theo độ dài của một chu trình.

Trong những câu hỏi như vậy, số trạng thái rất lớn, nhưng xích có nhiều cấu trúc. Chương dùng cấu trúc này theo bốn cách.

1. Chạy hai bản sao của xích trên cùng một không gian xác suất và chờ đến khi chúng gặp nhau (Mục 4.3).
2. Tìm một thời điểm ngẫu nhiên mà tại đó trạng thái có đúng phân phối dừng (các Mục 4.4 và 4.5).
3. Tìm các trị riêng của ma trận chuyển (Mục 4.6).
4. Tìm một tập trạng thái mà xích hiếm khi rời khỏi (Mục 4.7).

Hai cách đầu cho cận trên của khoảng cách. Cách cuối chứng minh rằng một xích là chậm, còn các trị riêng làm được cả hai việc.

::: check chk:mixt-opening
1. Cần bao nhiêu lần xáo để khoảng cách trong bảng xuống dưới $0.1$?
2. Một bộ bài đã xáo được dùng cho một trò chơi mà bạn thắng với xác suất $0.5$ nếu bộ bài có phân phối đều. Sau 8 lần xáo, cơ hội thắng của bạn nằm giữa hai cận nào?
3. Sau một lần xáo bài kiểu riffle, có nhiều nhất $2^{52}$ thứ tự có thể xảy ra. Vì sao điều này chứng minh rằng khoảng cách sau một lần xáo gần bằng 1?
:::
