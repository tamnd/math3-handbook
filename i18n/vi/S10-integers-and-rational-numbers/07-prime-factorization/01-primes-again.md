---
title: "Nhắc lại số nguyên tố"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/01-primes-again.md
source_hash: "79faff45"
translator: agent
reviewed_by: ""
---

Trong các số 51, 91 và 97, số nào là số nguyên tố? Cả ba số đều lẻ, và không số nào có trong bảng cửu chương đến $10 \times 10$. Nhưng $51 = 3 \times 17$ và $91 = 7 \times 13$. Chỉ có 97 là số nguyên tố. Để chắc chắn, ta cần một cách làm không phụ thuộc vào may mắn.

Nhắc lại từ những cuốn sách trước: số nguyên tố là số tự nhiên lớn hơn 1 chỉ có hai ước là 1 và chính nó. Hợp số là số tự nhiên lớn hơn 1 không phải là số nguyên tố. Vậy một hợp số $n$ viết được thành $n = a \times b$ với $a$ và $b$ đều lớn hơn 1. Số 1 không phải là số nguyên tố và cũng không phải là hợp số. @sec:only-one-way đưa ra một lý do tốt cho lựa chọn này.

## Sàng Eratosthenes

Để tìm mọi số nguyên tố đến 100, hãy viết các số từ 2 đến 100. Khoanh tròn số 2, và gạch bỏ mọi bội lớn hơn của 2. Khoanh tròn số tiếp theo chưa bị gạch, đó là 3, và gạch bỏ mọi bội lớn hơn của 3. Cứ tiếp tục như vậy với 5 và 7. Mọi số còn lại đều là số nguyên tố. @fig:prm-sieve cho thấy kết quả: có 25 số nguyên tố đến 100.

::: figure fig:prm-sieve {fig=s10-prm-sieve width=0.6}
Các số nguyên tố đến 100 được khoanh tròn. Mọi số khác từ 2 đến 100 đều là bội của 2, 3, 5 hoặc 7.
:::

Vì sao ta có thể dừng sau 7? Số nguyên tố tiếp theo là 11, và $11 \times 11 = 121$ lớn hơn 100. Hai mệnh đề sau cho lý do.

::: proposition prop:prm-prime-divisor (Một ước nguyên tố)
Mọi số tự nhiên lớn hơn 1 đều có một ước nguyên tố. Ước nhỏ nhất lớn hơn 1 của nó là một số nguyên tố.
:::

::: proof
Cho $n$ lớn hơn 1, và cho $d$ là ước nhỏ nhất của $n$ lớn hơn 1. Giả sử $d$ không phải là số nguyên tố. Khi đó $d = u \times v$ với $1 < u < d$. Nhưng $u$ chia hết $d$, và $d$ chia hết $n$, nên $u$ chia hết $n$. Khi đó $u$ là một ước của $n$ lớn hơn 1 và nhỏ hơn $d$. Điều này không thể xảy ra, nên $d$ là số nguyên tố.
:::

::: proposition prop:prm-test (Cách kiểm tra số nguyên tố)
Cho $n$ là một số tự nhiên lớn hơn 1. Giả sử không có số nguyên tố $p$ nào với $p \times p \le n$ chia hết $n$. Khi đó $n$ là số nguyên tố.
:::

::: proof
Giả sử $n$ là hợp số. Khi đó $n = a \times b$ với $a$ và $b$ lớn hơn 1. Chọn $a$ là thừa số nhỏ hơn trong hai thừa số, nên $a \le b$. Khi đó $a \times a \le a \times b = n$. Theo @prop:prm-prime-divisor, $a$ có một ước nguyên tố $p$, và $p \le a$. Vậy $p \times p \le a \times a \le n$, và $p$ chia hết $n$, vì $p$ chia hết $a$. Vậy nếu không có số nguyên tố nào như thế chia hết $n$, thì $n$ không thể là hợp số, và nó là số nguyên tố.
:::

@fig:prm-pairs cho thấy ý tưởng này với 36. Các ước của 36 đi theo cặp có tích bằng 36. Trong mỗi cặp, một ước không quá 6, vì $6 \times 6 = 36$. Vậy để tìm một ước của một số, bạn chỉ cần tìm đến chỗ $p \times p$ trở nên lớn hơn số đó.

::: figure fig:prm-pairs {fig=s10-prm-pairs width=0.8}
Các ước của 36 theo cặp: $1 \times 36$, $2 \times 18$, $3 \times 12$, $4 \times 9$ và $6 \times 6$. Trong mỗi cặp, ước nhỏ hơn không quá 6.
:::

::: example ex:prm-test (Dùng cách kiểm tra)
1. 97: các số nguyên tố với $p \times p \le 97$ là 2, 3, 5 và 7. Không số nào trong chúng chia hết 97. Vậy 97 là số nguyên tố.
2. 91: thử 2, 3, 5 và 7. Khi đó 7 chia hết 91, vì $91 = 7 \times 13$. Vậy 91 là hợp số.
3. 113: các số nguyên tố với $p \times p \le 113$ là 2, 3, 5 và 7, vì $11 \times 11 = 121$. Không số nào trong chúng chia hết 113. Vậy 113 là số nguyên tố.
4. 2 là số nguyên tố. Đó là số nguyên tố chẵn duy nhất, vì mọi số chẵn lớn hơn đều có ước 2.
:::

::: example ex:prm-test-non (Một ví dụ sai)
Leo nói rằng 1 là số nguyên tố, vì các ước của nó chỉ là 1 và chính nó. Nhưng một số nguyên tố phải lớn hơn 1, và phải có hai ước khác nhau. Số 1 chỉ có một ước. Vậy 1 không phải là số nguyên tố.
:::

## Cách làm: số này có phải là số nguyên tố không?

::: example ex:prm-method-test (221 có phải là số nguyên tố không?)
Hãy xét xem 221 có phải là số nguyên tố không.

Bước 1. Tìm các số nguyên tố $p$ với $p \times p \le 221$. Vì $13 \times 13 = 169$ và $17 \times 17 = 289$, đó là 2, 3, 5, 7, 11 và 13.

Bước 2. Thử từng số nguyên tố. 221 là số lẻ, nên 2 không chia hết nó. Tổng các chữ số của nó là 5, nên 3 không chia hết nó. Nó không tận cùng bằng 0 hay 5, nên 5 không chia hết nó. Phép chia cho 7 và cho 11 đều có dư.

Bước 3. Thử 13: $221 \div 13 = 17$, không có dư.

Bước 4. Vậy $221 = 13 \times 17$, và 221 là hợp số.
:::

::: pitfall pit:prm-odd (Số lẻ không giống số nguyên tố)
Nhiều số lẻ là hợp số: 9, 15, 21, 25, 27, 33, 35, 39, 45, 49, 51 và nhiều số nữa. Đừng gọi một số là số nguyên tố vì nó lẻ, hay vì nó không có trong bảng cửu chương. Hãy dùng cách kiểm tra của @prop:prm-test.
:::

::: check chk:prm-primes-again
1. Để kiểm tra 143, bạn phải thử những số nguyên tố nào? 143 có phải là số nguyên tố không?
2. 127 có phải là số nguyên tố không? Cho một lý do.
3. Giải thích vì sao bạn có thể dừng ở 7 khi kiểm tra các số đến 100.
4. Cho ba hợp số lẻ nằm giữa 50 và 60.
:::
