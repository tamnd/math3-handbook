---
title: "Cùng các chữ số trong hai trường"
source: content/T5-local-fields/02-completions/01-lcmp-opening.md
source_hash: "482ada6b"
translator: agent
reviewed_by: ""
---

## Một quy tắc

T2 mở đầu chương về các số $p$-adic bằng phương trình $x^2 = 2$ trong $\mathbb{Q}_7$. Các chữ số của nghiệm bắt đầu bằng 3 là
$$ 3, \; 1, \; 2, \; 6, \; 1, \; 2, \; 1, \; 2, \; \ldots $$ {#eq:lcmp-root-two}
Ta tìm chữ số tiếp theo như thế nào? Giả sử $x_n$ là một số nguyên thỏa mãn $x_n \equiv 3 \pmod 7$ và $x_n^2 \equiv 2 \pmod{7^n}$. Ta thử $x_{n + 1} = x_n + s \cdot 7^n$ với một chữ số $s$ chưa biết. Modulo $7^{n + 1}$, bình phương của số này là $x_n^2 + 2x_ns \cdot 7^n$, và $2x_n \equiv 6 \equiv -1 \pmod 7$. Vậy điều kiện đối với $s$ là
$$ s \equiv \frac{x_n^2 - 2}{7^n} \pmod 7 . $$
Với $x_1 = 3$, thương này là $\frac{9 - 2}{7} = 1$. Với $x_2 = 3 + 7 = 10$, nó là $\frac{98}{49} = 2$. Với $x_3 = 10 + 2 \cdot 49 = 108$, nó là $\frac{11662}{343} = 34 \equiv 6$. Đó là các chữ số 1, 2 và 6 của @eq:lcmp-root-two.

Bây giờ ta lấy vành $\mathbb{F}_7[[t]]$ các chuỗi lũy thừa và phương trình $y^2 = 1 + t$. Giả sử $y_n$ là một đa thức có hạng tử tự do 1 và thỏa mãn $y_n^2 \equiv 1 + t \pmod{t^n}$. Ta thử $y_{n + 1} = y_n + st^n$. Modulo $t^{n + 1}$, bình phương của nó là $y_n^2 + 2st^n$, nên
$$ 2s = \text{hệ số của } t^n \text{ trong } 1 + t - y_n^2 . $$
Với $y_1 = 1$, ta được $2s = 1$ và $s = 4$. Với $y_2 = 1 + 4t$, ta có $y_2^2 = 1 + 8t + 16t^2 = 1 + t + 2t^2$, nên $2s = -2$ và $s = 6$. Với $y_3 = 1 + 4t + 6t^2$, hệ số của $t^3$ trong $y_3^2$ là $2 \cdot 4 \cdot 6 = 48 = 6$, nên $2s = -6 = 1$ và $s = 4$. Các hệ số là $1, 4, 6, 4, \ldots$

Hai quy tắc này là cùng một quy tắc. Một xấp xỉ là đúng modulo lũy thừa bậc $n$ của một phần tử, phần tử này là 7 trong trường hợp thứ nhất và là $t$ trong trường hợp thứ hai. Sai số chia cho lũy thừa đó có một lớp trong $\mathbb{F}_7$, và một phương trình tuyến tính trong $\mathbb{F}_7$ cho chữ số tiếp theo.

## Có số nhớ và không có số nhớ

Bây giờ ta kiểm tra các kết quả bằng phép nhân. Ta lấy các chữ số $a_0, a_1, a_2, a_3$ và tính các tổng $c_n = \sum_{i + j = n} a_ia_j$. Với $3, 1, 2, 6$, các tổng này là $9, 6, 13, 40$. Trong $\mathbb{Q}_7$, các số này không phải là chữ số. Ta viết $9 = 2 + 1 \cdot 7$, giữ lại 2 và nhớ 1. Khi đó $6 + 1 = 0 + 1 \cdot 7$, $13 + 1 = 0 + 2 \cdot 7$ và $40 + 2 = 0 + 6 \cdot 7$. Bình phương có các chữ số $2, 0, 0, 0$. Đối với chuỗi, các tổng là $1, 8, 28, 56$. Ta rút gọn mỗi tổng modulo 7 và được $1, 1, 0, 0$, tức là các hệ số của $1 + t$. Không có gì phải nhớ, như trong phần (b) của @fig:lcmp-opening.

Đặt $t = 7$ trong bài toán thứ hai. Khi đó ta tìm $\sqrt 8$ trong $\mathbb{Q}_7$, chính là căn trong phần (a) của hình.

::: example ex:lcmp-root-eight (Căn bậc hai của $1 + 7$)
Ta bắt đầu với chữ số 1. Với $x_1 = 1$, quy tắc đòi hỏi $2s \equiv \frac{8 - 1}{7} = 1$, nên $s = 4$ và $x_2 = 29$, giống như đối với chuỗi. Tiếp theo, $29^2 = 841 = 8 + 17 \cdot 49$, nên $2s \equiv -17 \equiv 4 \pmod 7$ và $s = 2$. Chuỗi có chữ số 6 ở vị trí này. Lý do là một số nhớ: trong $(1 + 4 \cdot 7)^2 = 1 + 8 \cdot 7 + 16 \cdot 49$, hệ số $8 = 1 + 7$ cho thêm một đơn vị ở vị trí của 49. Vậy 16 trở thành 17.

Xấp xỉ tiếp theo là $x_3 = 29 + 2 \cdot 49 = 127$, và $127^2 = 16129 = 8 + 47 \cdot 343$. Bây giờ $2s \equiv -47 \equiv 2$, nên $s = 1$ và $x_4 = 470$. Các chữ số của $\sqrt 8$ là $1, 4, 2, 1, \ldots$, còn các chữ số của $\sqrt{1 + t}$ là $1, 4, 6, 4, \ldots$
:::

Số nhớ chuyển lên các lũy thừa cao hơn và không bao giờ quay lại. Vậy chữ số thấp nhất của một tổng hay của một tích không phụ thuộc vào các số nhớ. Vì thế phương trình tuyến tính cho $s$ giống nhau trong hai trường.

## Chương này hỏi gì

Ta đã dùng ba điều. Có một vành với một phần tử $\pi$, ở đây là 7 hoặc $t$, và các lớp modulo $\pi$ tạo thành trường $\mathbb{F}_7$. Một dãy vô hạn các chữ số có một giới hạn. Và giới hạn đó là nghiệm của phương trình. Các mục sau đây làm cho những điều này trở nên chính xác.

@sec:lcmp-completion bổ sung đầy đủ một trường và chứng tỏ rằng nhóm giá trị và trường thặng dư giữ nguyên. @sec:lcmp-series và @sec:lcmp-expansion biến các chữ số thành các phần tử và ngược lại. @sec:lcmp-laurent dựng trường không có số nhớ. @sec:lcmp-local-fields trả lời một câu hỏi tôpô: trong những trường nào chỉ có hữu hạn chữ số khác nhau, để mọi dãy trong vành các số nguyên đều có một dãy con hội tụ? Các mục cuối mô tả nhóm nhân, tìm các trường này trong số học và tính toán với độ chính xác hữu hạn.

::: check chk:lcmp-opening
1. Tìm hệ số thứ năm của $\sqrt{1 + t}$ trên $\mathbb{F}_7$, tức là hệ số của $t^4$.
2. Chứng tỏ rằng $(1 + t)^4$ là một căn bậc hai của $1 + t$ modulo $t^7$ trong $\mathbb{F}_7[[t]]$. So sánh với các hệ số ở trên.
3. Quy tắc này không dùng được cho các căn bậc hai trên $\mathbb{F}_2$. Nó hỏng ở bước nào?
:::
