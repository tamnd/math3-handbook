---
title: Những số nguyên tố nào là tổng của hai bình phương
source: content/T1-elementary-number-theory/06-sums-of-squares/01-sqs-two-primes.md
source_hash: "a18e1fe9"
translator: agent
reviewed_by: ""
---

Một số $n$ là **tổng hai bình phương** nếu $n = x^2 + y^2$ với các số nguyên $x$ và $y$ nào đó. Ta cho phép số 0, nên mọi số chính phương đều là một tổng như vậy. Vì $(-x)^2 = x^2$, ta có thể lấy $x, y \geq 0$ khi chỉ hỏi $n$ có là một tổng như vậy hay không.

## Khẳng định của Fermat

Trong một lá thư gửi Mersenne ngày 25 tháng 12 năm 1640, Fermat phát biểu rằng mọi số nguyên tố $p \equiv 1 \pmod 4$ là tổng của hai bình phương theo đúng một cách [@weil1984]. Ông không đưa ra chứng minh. Euler tìm ra chứng minh đầu tiên, sau nhiều năm làm việc, vào khoảng năm 1749. Các số nguyên tố $p \equiv 3 \pmod 4$ không bao giờ là tổng như vậy, theo một lập luận ngắn modulo 4. Một số chính phương đồng dư $0$ hoặc $1$ modulo 4, nên $x^2 + y^2$ đồng dư $0$, $1$ hoặc $2$ modulo 4, và không bao giờ đồng dư $3$. @fig:sqs-two-squares-primes cho thấy sự phân chia với $p < 200$.

::: figure fig:sqs-two-squares-primes {fig=t1-sqs-two-squares-primes width=0.85}
Các số nguyên tố $p = x^2 + y^2 < 200$ dưới dạng các điểm $(x, y)$ với $x \geq y \geq 1$, nằm trên hoặc dưới đường thẳng $y = x$ và bên trong đường tròn bán kính $\sqrt{200}$. Đó là số 2 (màu cam) và 21 số nguyên tố $p \equiv 1 \pmod 4$. 24 số nguyên tố $p \equiv 3 \pmod 4$ dưới 200 không có điểm nào.
:::

## Bổ đề Thue

Chứng minh dưới đây tìm $x$ và $y$ bằng nguyên lý chuồng bồ câu. Bước chính của nó đúng với mọi số nguyên tố và mọi hệ số nhân $a$.

::: theorem thm:sqs-thue (Bổ đề Thue)
Cho $p$ là một số nguyên tố và $a$ là một số nguyên với $p \nmid a$. Khi đó có các số nguyên $x$ và $y$ với
$$
a x \equiv y \pmod p, \qquad 0 < |x| < \sqrt p, \qquad 0 < |y| < \sqrt p .
$$
:::

::: proof
Đặt $m = \lfloor \sqrt p \rfloor$. Một số nguyên tố không là số chính phương, nên $m < \sqrt p < m + 1$. Xét $(m + 1)^2$ cặp $(u, v)$ với $0 \leq u, v \leq m$, và thặng dư của $a u - v$ modulo $p$ với mỗi cặp. Có $(m + 1)^2 > p$ cặp và chỉ có $p$ thặng dư. Theo nguyên lý chuồng bồ câu (@cor:card-pigeonhole), hai cặp khác nhau $(u_1, v_1)$ và $(u_2, v_2)$ cho cùng một thặng dư. Đặt $x = u_1 - u_2$ và $y = v_1 - v_2$. Khi đó $a x \equiv y \pmod p$, và $|x|, |y| \leq m < \sqrt p$. Nếu $x = 0$, thì $p \mid y$ với $|y| < p$, nên $y = 0$, và hai cặp bằng nhau. Nếu $y = 0$, thì $p \mid a x$, nên $p \mid x$ theo bổ đề Euclid, và lại có $x = 0$ và $y = 0$. Vậy $x \neq 0$ và $y \neq 0$.
:::

Đây là **bổ đề Thue**, mang tên nhà toán học Na Uy Axel Thue. @fig:sqs-thue-box cho thấy hình hộp các cặp với $p = 13$ và $a = 5$.

::: figure fig:sqs-thue-box {fig=t1-sqs-thue-box width=0.6}
16 cặp $(u, v)$ với $0 \leq u, v \leq 3$ cho $p = 13$ và $a = 5$, mỗi cặp ghi giá trị $5u - v \bmod 13$. Chỉ có 13 thặng dư, nên có hai cặp trùng nhau. Các cặp $(0, 0)$ và $(3, 2)$ đều cho 0, nên $x = 3$, $y = 2$ và $5 \cdot 3 \equiv 2 \pmod{13}$.
:::

## Định lý

::: theorem thm:sqs-two-squares-prime (Các số nguyên tố là tổng của hai bình phương)
Một số nguyên tố lẻ $p$ là tổng của hai bình phương khi và chỉ khi $p \equiv 1 \pmod 4$. Số nguyên tố $2 = 1^2 + 1^2$ cũng là một tổng như vậy.
:::

::: proof
Nếu $p \equiv 3 \pmod 4$, thì nó không là tổng của hai bình phương, theo lập luận modulo 4. Cho $p \equiv 1 \pmod 4$. Khi đó $-1$ là số chính phương modulo $p$ (@sec:qres-minus-one-two), nên có $a$ với $a^2 \equiv -1 \pmod p$, và $p \nmid a$. Bổ đề Thue cho $x$ và $y$ với $a x \equiv y \pmod p$ và $0 < |x|, |y| < \sqrt p$. Khi đó
$$
x^2 + y^2 \equiv x^2 + a^2 x^2 = (1 + a^2) x^2 \equiv 0 \pmod p ,
$$
trong khi $0 < x^2 + y^2 < 2p$. Bội duy nhất của $p$ trong khoảng này là $p$, nên $p = x^2 + y^2$.
:::

::: lean thm:sqs-two-squares-prime
:::

Kết quả này là **định lý hai bình phương**, hay định lý hai bình phương của Fermat. Với $p = 13$, ta lấy $a = 5$, vì $5^2 = 25 \equiv -1$. Hình hộp của @fig:sqs-thue-box cho $x = 3$, $y = 2$, và quả thật $13 = 3^2 + 2^2$.

Chứng minh tìm $x$ và $y$ bằng một phép tìm kiếm trên khoảng $p$ cặp, nên chậm khi $p$ lớn. @sec:sqs-gaussian đưa ra một phương pháp nhanh. Khẳng định về tính duy nhất của Fermat cũng đúng: không kể thứ tự và dấu, $p = x^2 + y^2$ chỉ theo một cách (@exr:sqs-uniqueness).

::: check chk:sqs-two-primes
1. Viết 29, 37 và 41 dưới dạng tổng của hai bình phương.
2. Chạy chứng minh với $p = 17$ và $a = 4$: tìm $x, y$ với $4x \equiv y \pmod{17}$ và $0 < |x|, |y| < \sqrt{17}$.
3. Chứng minh không thực hiện được ở đâu khi $p \equiv 3 \pmod 4$?
:::
