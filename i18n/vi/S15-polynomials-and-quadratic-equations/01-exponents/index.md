---
title: "Từ $2^3$ đến $2^0$ và $2^{-3}$: các quy tắc tính lũy thừa"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/index.md
source_hash: "7754b46f"
translator: agent
reviewed_by: ""
---

Hãy lấy một tờ giấy dày 0.1 mm và gấp nó làm đôi. Bây giờ nó có 2 lớp. Gấp nó lần nữa, và nó có 4 lớp. Sau 3 lần gấp nó có $2 \times 2 \times 2 = 8$ lớp, và sau 5 lần gấp nó có 32 lớp (@fig:exp-opening). Mỗi lần gấp làm độ dày tăng gấp đôi và làm diện tích mặt trên giảm một nửa. Ta viết $2^5$ thay cho $2 \times 2 \times 2 \times 2 \times 2$, nên sau $n$ lần gấp tờ giấy có $2^n$ lớp.

::: figure fig:exp-opening {fig=s15-exp-opening width=1}
Một tờ giấy được gấp làm đôi hết lần này đến lần khác. (a) Số lớp sau 0 đến 5 lần gấp: mỗi cột cao gấp đôi cột trước nó. (b) Mặt trên của tờ giấy đã gấp: mỗi lần gấp làm nó giảm một nửa. Sau 3 lần gấp, nó bằng $\frac{1}{8}$ tờ giấy.
:::

Bây giờ hãy đi ngược lại. Mở tờ giấy ra một lần, và số lớp giảm một nửa: từ 8 xuống 4, rồi xuống 2, rồi xuống 1. Trước lần gấp đầu tiên có 1 lớp. Vậy nếu quy tắc “$2^n$ lớp sau $n$ lần gấp” cũng đúng với $n = 0$, thì $2^0$ phải bằng 1, không phải 0. Diện tích mặt trên kể một câu chuyện tương tự theo chiều ngược lại. Sau 3 lần gấp nó bằng $\frac{1}{8}$ tờ giấy, nên viết $\frac{1}{8}$ thành $2^{-3}$ là điều tự nhiên.

Chương này làm cho các ý tưởng ấy trở nên chính xác. Ta bắt đầu với các lũy thừa có số mũ là một số tự nhiên dương, và ta chứng minh các quy tắc tính lũy thừa cho chúng. Sau đó ta chọn ý nghĩa của $a^0$ và $a^{-n}$ sao cho các quy tắc đó vẫn đúng. Cuối chương, các lũy thừa của mười cho ta một cách viết ngắn gọn các số lớn và các số nhỏ gần 0.

::: note {for=teachers}
Chương này định nghĩa $a^n$ với một số tự nhiên $n \ge 1$ là một tích của $n$ thừa số, chứng minh năm quy tắc bằng cách đếm thừa số, rồi định nghĩa $a^0 = 1$ và $a^{-n} = \frac{1}{a^n}$. Mục 3 cho thấy các định nghĩa này không tùy tiện: chúng là những định nghĩa duy nhất giữ được quy tắc tích (@thm:exp-laws-integers). Chứng minh các quy tắc cho mọi số mũ nguyên được làm theo từng trường hợp, và đó là chứng minh dài đầu tiên của cuốn sách. Học sinh có thể đọc các trường hợp, với hai hay ba trường hợp được làm trên lớp. Các lỗi thường gặp là $-3^2 = 9$ (@pit:exp-minus-square), $2^3 \cdot 2^4 = 4^7$ (@pit:exp-multiply-bases), $(a + b)^2 = a^2 + b^2$ (@pit:exp-sum-power) và $2^{-3} = -8$ (@pit:exp-negative-sign). Lỗi thứ nhất và lỗi thứ ba còn quay lại nhiều lần trong phần còn lại của cuốn sách.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. đọc và tính các lũy thừa $a^n$, và phân biệt cơ số với số mũ;
2. tìm dấu của một lũy thừa của một số âm, và phân biệt $(-3)^2$ với $-3^2$;
3. phát biểu và chứng minh năm quy tắc tính lũy thừa với số mũ là số tự nhiên dương;
4. giải thích vì sao $a^0 = 1$ và $a^{-n} = \frac{1}{a^n}$ với $a \ne 0$, và dùng các quy tắc với mọi số mũ nguyên;
5. viết các số lớn và các số nhỏ gần 0 dưới dạng kí hiệu khoa học, và nhân, chia chúng.

## Kiến thức cần có

Bạn cần các quy tắc về dấu: $(-a)(-b) = ab$ và $(-a)b = -ab$ (S10, Chương 5). Bạn cần phân số cùng tích và thương của chúng (S10, Chương 9), và thứ tự thực hiện các phép tính, với lũy thừa trước tích (S10, Chương 10). Các lũy thừa với số mũ tự nhiên nhỏ, như $2^3 = 8$ và $10^2 = 100$, bạn đã biết từ S10, Chương 10. Ta cũng dùng các tính chất của phép tính: tính chất giao hoán và tính chất kết hợp của phép nhân, và tính chất phân phối.
