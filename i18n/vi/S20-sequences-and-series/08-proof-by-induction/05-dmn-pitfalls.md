---
title: "Chuỗi bị đứt và các bước quy nạp mạnh hơn"
source: content/S20-sequences-and-series/08-proof-by-induction/05-dmn-pitfalls.md
source_hash: "a70d66f4"
translator: agent
reviewed_by: ""
---

Một chứng minh quy nạp cần cả hai phần. Mục này cho thấy điều gì sai khi thiếu một phần hoặc một phần sai. Sau đó mục này đưa ra một dạng mạnh hơn của bước quy nạp, với hai ví dụ: các thừa số nguyên tố và các số Fibonacci.

## Bước quy nạp không có bước cơ sở

Gọi $P(n)$ là “$n^2 + n$ là số lẻ”. Bước quy nạp đúng. Nếu $n^2 + n$ là số lẻ, thì
$$ (n + 1)^2 + (n + 1) = (n^2 + n) + 2(n + 1) $$
là một số lẻ cộng một số chẵn, nên nó là số lẻ. Nhưng $P(1)$ nói rằng “2 là số lẻ”, điều này sai. Thật ra $n^2 + n = n(n + 1)$ luôn là số chẵn, vì một trong hai số kề nhau là số chẵn. Đây là hình (b) của @fig:dmn-dominoes: hàng đã sẵn sàng, nhưng không quân domino nào đổ.

Lỗi ngược lại là một bước cơ sở không có bước quy nạp. Biểu thức $n^2 + n + 41$ của Euler ở @sec:dmn-patterns có 40 trường hợp đúng và không có bước quy nạp, và sự đổ dừng lại tại $n = 40$.

## Mọi con ngựa đều cùng màu

Đây là một chứng minh sai nổi tiếng, với các nhóm ngựa trong @fig:dmn-horses. Hãy tìm ra chỗ sai trước khi đọc tiếp.

“Khẳng định: trong mọi nhóm gồm $n \ge 1$ con ngựa, tất cả các con ngựa đều cùng màu. Bước cơ sở: một nhóm gồm một con ngựa có một màu. Bước quy nạp: giả sử khẳng định đúng với các nhóm gồm $n$ con ngựa, và lấy một nhóm gồm $n + 1$ con ngựa. Bỏ con ngựa cuối cùng ra: $n$ con ngựa đầu có cùng một màu, theo giả thiết quy nạp. Bỏ con ngựa đầu tiên ra: $n$ con ngựa cuối cũng có cùng một màu. Các con ngựa ở giữa thuộc cả hai nhóm, nên hai màu là một, và cả $n + 1$ con ngựa có cùng một màu.”

::: figure fig:dmn-horses {fig=s20-dmn-horses width=1}
(a) Với $n + 1 = 5$ con ngựa, bốn con đầu và bốn con cuối có chung ba con ở giữa, nên hai màu trùng nhau. (b) Với $n + 1 = 2$ con ngựa, nhóm đầu và nhóm cuối không có con ngựa chung nào, và lập luận bị đứt.
:::

::: pitfall pit:dmn-horses (Bước quy nạp phải đúng với mọi n)
Bước quy nạp dùng một con ngựa nằm trong cả hai nhóm. @fig:dmn-horses (b) cho thấy rằng với $n = 1$ không có con ngựa nào như vậy: hai nhóm là con ngựa thứ nhất và con ngựa thứ hai. Vậy $P(1)$ không kéo theo $P(2)$, và chuỗi bị đứt ngay ở mũi tên đầu tiên. Một bước quy nạp phải đúng với mọi $n$ từ giá trị bắt đầu trở đi, kể cả với $n$ nhỏ nhất.
:::

## Một bước quy nạp mạnh hơn

Đôi khi $P(n + 1)$ không suy ra được từ $P(n)$, nhưng suy ra được từ các mệnh đề đứng trước đó. Chẳng hạn, $360 = 8 \cdot 45$. Để phân tích 360 ra thừa số nguyên tố, ta phân tích 8 và 45, và các số này ở rất xa 359.

::: theorem thm:dmn-strong (Quy nạp với mọi trường hợp đứng trước)
Cho $P(n)$ là một mệnh đề với mỗi số tự nhiên $n \ge m$. Giả sử $P(m)$ đúng, và với mọi $n \ge m$, nếu $P(m), P(m + 1), \dots, P(n)$ đều đúng thì $P(n + 1)$ đúng. Khi đó $P(n)$ đúng với mọi $n \ge m$.
:::

::: proof
Gọi $Q(n)$ là mệnh đề “$P(m), P(m + 1), \dots, P(n)$ đều đúng”. Khi đó $Q(m)$ là $P(m)$, là mệnh đề đúng. Nếu $Q(n)$ đúng thì $P(n + 1)$ đúng theo giả thiết, nên $Q(n + 1)$ đúng. Theo @thm:dmn-from-m, $Q(n)$ đúng với mọi $n \ge m$, và do đó $P(n)$ cũng vậy.
:::

Dạng này được gọi là quy nạp mạnh. Nó không mạnh hơn ở những gì nó chứng minh được, nhưng giả thiết của nó cho ta nhiều điều hơn để dùng.

::: proposition prop:dmn-primes (Mọi số đều là tích của các số nguyên tố)
Mọi số tự nhiên $n \ge 2$ là một [[prime-number|số nguyên tố]] hoặc một tích của các số nguyên tố.
:::

::: proof
Ta dùng @thm:dmn-strong với $m = 2$. Bước cơ sở: 2 là một số nguyên tố. Bước quy nạp: giả sử mọi số từ 2 đến $n$ là một số nguyên tố hoặc một tích của các số nguyên tố, và xét $n + 1$. Nếu $n + 1$ là số nguyên tố thì ta đã xong. Nếu không, thì $n + 1 = ab$ với các số tự nhiên $a$ và $b$ từ 2 đến $n$. Theo giả thiết, $a$ và $b$ là số nguyên tố hoặc tích của các số nguyên tố, nên $ab$ là một tích của các số nguyên tố.
:::

@fig:dmn-primes cho thấy chứng minh dưới dạng một cái cây. Mỗi số không phải là số nguyên tố tách thành hai thừa số nhỏ hơn, và các lá là các số nguyên tố. Điều này chứng minh rằng [[factorization-into-primes|phân tích ra thừa số nguyên tố]] tồn tại. Việc phân tích đó là duy nhất là một định lý khó hơn, được chứng minh trong F1 Chứng minh.

::: figure fig:dmn-primes {fig=s20-dmn-primes width=0.55}
Một cây thừa số của $360$. Số này tách thành $8 \cdot 45$, rồi $8 = 2 \cdot 4$, $4 = 2 \cdot 2$ và $45 = 5 \cdot 9$, $9 = 3 \cdot 3$. Các lá cho $360 = 2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5$.
:::

## Hai bước cơ sở: các số Fibonacci

[[fibonacci-sequence]] của Chương 7 có [[recursive-rule]] $F_1 = 1$, $F_2 = 1$ và $F_{n + 2} = F_{n + 1} + F_n$ (@def:rcs-fibonacci). Mỗi số hạng phụ thuộc vào hai số hạng đứng trước nó. Vậy một chứng minh về $F_n$ thường cần hai bước cơ sở, $n = 1$ và $n = 2$, và một bước quy nạp dùng $P(n)$ và $P(n + 1)$ để chứng minh $P(n + 2)$. Đây là một trường hợp riêng của @thm:dmn-strong.

Chương 7 đã dùng quy nạp mà không gọi tên. Chứng minh của @prop:rcs-same-start là một chứng minh quy nạp: bước cơ sở là $a_1 = b_1$, và bước quy nạp là “nếu $a_n = b_n$ thì $a_{n + 1} = b_{n + 1}$”. @sec:dmn-sums đã đọc câu đố tòa tháp theo cách này. Chứng minh công thức Binet ở @thm:rcs-binet là một phép quy nạp với hai bước cơ sở. Các bước cơ sở của nó là $G_1 = F_1$ và $G_2 = F_2$, và bước quy nạp của nó là $G_{n + 2} = G_{n + 1} + G_n = F_{n + 1} + F_n = F_{n + 2}$.

Chương 7 đã kiểm tra đẳng thức Cassini bằng một bảng và để lại chứng minh cho chương này (@thm:rcs-cassini). Với $F_0 = 0$, đây là chứng minh.

::: theorem thm:dmn-cassini (Đẳng thức Cassini)
Với mọi số tự nhiên $n \ge 1$, $F_{n + 1} F_{n - 1} - F_n^2 = (-1)^n$.
:::

::: proof
Bước cơ sở. Với $n = 1$, $F_2 F_0 - F_1^2 = 1 \cdot 0 - 1 = -1$.

Bước quy nạp. Giả sử $F_{n + 1} F_{n - 1} - F_n^2 = (-1)^n$ với một $n \ge 1$ nào đó. Ta phải chứng minh $F_{n + 2} F_n - F_{n + 1}^2 = (-1)^{n + 1}$. Thay $F_{n + 2}$ bằng $F_{n + 1} + F_n$:
$$ F_{n + 2} F_n - F_{n + 1}^2 = F_{n + 1} F_n + F_n^2 - F_{n + 1}^2 = F_n^2 - F_{n + 1}(F_{n + 1} - F_n). $$
Theo quy tắc, $F_{n + 1} - F_n = F_{n - 1}$. Vậy vế trái bằng $F_n^2 - F_{n + 1} F_{n - 1} = -(-1)^n = (-1)^{n + 1}$, theo giả thiết quy nạp.

Theo quy nạp, đẳng thức đúng với mọi $n \ge 1$.
:::

Bước quy nạp biến mệnh đề ứng với $n$ thành mệnh đề ứng với $n + 1$ với dấu ngược lại. Đó là lý do dấu đổi trong bảng của Chương 7.

::: check chk:dmn-pitfalls
1. Gọi $P(n)$ là “$n = n + 1$”. Chứng minh rằng $P(n)$ kéo theo $P(n + 1)$. Vì sao $P(n)$ sai?
2. Trong chứng minh về những con ngựa, bước quy nạp đúng với những $n$ nào?
3. Vẽ một cây thừa số của 84.
4. Kiểm tra đẳng thức Cassini với $n = 9$, dùng $F_8 = 21$, $F_9 = 34$ và $F_{10} = 55$.
:::
