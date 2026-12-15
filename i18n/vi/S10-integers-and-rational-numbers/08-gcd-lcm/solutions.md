---
title: "Lời giải"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/solutions.md
source_hash: "28a70ba6"
translator: agent
reviewed_by: ""
---

::: answer chk:gcl-common-divisors
1. Các ước chung của 24 và 36 là 1, 2, 3, 4, 6 và 12. Vậy $\gcd(24, 36) = 12$.
2. 14 và 25 là nguyên tố cùng nhau: ước chung duy nhất của chúng là 1. 14 và 21 thì không, vì 7 chia hết cả hai số.
3. $\tfrac{24}{36} = \tfrac{2}{3}$, chia cho 12. $\tfrac{45}{60} = \tfrac{3}{4}$, chia cho 15.
4. $\gcd(20, 30) = 10$, nên viên gạch lớn nhất có cạnh 10.
:::

::: answer chk:gcl-common-multiples
1. 24, 48 và 72. Vậy $\operatorname{lcm}(6, 8) = 24$.
2. $\operatorname{lcm}(9, 12) = 36$ và $\operatorname{lcm}(7, 9) = 63$.
3. $\operatorname{lcm}(8, 12) = 24$, nên $\tfrac{3}{8} + \tfrac{5}{12} = \tfrac{9}{24} + \tfrac{10}{24} = \tfrac{19}{24}$.
4. $\operatorname{lcm}(10, 15) = 30$, nên sau 30 giây.
:::

::: answer chk:gcl-with-prime-factors
1. Ước chung lớn nhất là $2 \times 3^2 = 18$. Bội chung nhỏ nhất là $2^3 \times 3^3 \times 5 = 1080$.
2. $90 = 2 \times 3^2 \times 5$ và $84 = 2^2 \times 3 \times 7$. Vậy $\gcd(90, 84) = 2 \times 3 = 6$ và $\operatorname{lcm}(90, 84) = 2^2 \times 3^2 \times 5 \times 7 = 1260$.
3. $\operatorname{lcm}(a, b) = 960 \div 4 = 240$.
4. Một ước chung phải chia hết cả hai số, nên nó không thể dùng một số nguyên tố nhiều lần hơn số lần số nguyên tố đó có trong mỗi số. Số mũ nhỏ hơn là số lần nhiều nhất mà cả hai số cho phép.
:::

::: answer chk:gcl-euclids-method
1. $\gcd(45, 27) = \gcd(18, 27) = \gcd(18, 9) = \gcd(9, 9) = 9$.
2. $252 = 1 \times 198 + 54$, $198 = 3 \times 54 + 36$, $54 = 1 \times 36 + 18$, $36 = 2 \times 18 + 0$. Vậy $\gcd(252, 198) = 18$.
3. $323 = 1 \times 221 + 102$, $221 = 2 \times 102 + 17$, $102 = 6 \times 17 + 0$. Ước chung lớn nhất là 17, nên chúng không nguyên tố cùng nhau.
4. Theo @prop:gcl-subtract, hai cặp $a, b$ và $a - b, b$ có đúng cùng các ước chung. Vậy ước chung lớn nhất của chúng bằng nhau.
:::

::: solution exr:gcl-lists
1. 1, 2, 4 và 8. Ước chung lớn nhất là 8.
2. 1 và 5. Ước chung lớn nhất là 5.
3. Chỉ có 1. Ước chung lớn nhất là 1.
:::

::: solution exr:gcl-coprime
1. Nguyên tố cùng nhau.
2. Không nguyên tố cùng nhau: 3 chia hết cả hai số.
3. Không nguyên tố cùng nhau: $51 = 3 \times 17$.
4. Nguyên tố cùng nhau: $25 = 5^2$ và $36 = 2^2 \times 3^2$ không có số nguyên tố chung.
:::

::: solution exr:gcl-simplify
1. $\tfrac{3}{4}$, chia cho 6.
2. $\tfrac{5}{7}$, chia cho 7.
3. $\tfrac{2}{3}$, chia cho 24.
:::

::: solution exr:gcl-multiples
1. 15.
2. 18.
3. 30.
4. 16.
:::

::: solution exr:gcl-add
1. $\operatorname{lcm}(6, 8) = 24$: $\tfrac{4}{24} + \tfrac{9}{24} = \tfrac{13}{24}$.
2. $\operatorname{lcm}(6, 10) = 30$: $\tfrac{25}{30} - \tfrac{9}{30} = \tfrac{16}{30} = \tfrac{8}{15}$.
:::

::: solution exr:gcl-primes
$\gcd(a, b) = 2^2 \times 3 \times 5 = 60$ và $\operatorname{lcm}(a, b) = 2^3 \times 3^3 \times 5^2 = 5400$. Kiểm tra: $a = 600$, $b = 540$, và $60 \times 5400 = 324{,}000 = 600 \times 540$.
:::

::: solution exr:gcl-subtract
$\gcd(56, 21) = \gcd(35, 21) = \gcd(14, 21) = \gcd(14, 7) = \gcd(7, 7) = 7$.
:::

::: solution exr:gcl-tiles
$360 = 2^3 \times 3^2 \times 5$ và $504 = 2^3 \times 3^2 \times 7$, nên $\gcd(360, 504) = 2^3 \times 3^2 = 72$. Viên gạch lớn nhất có cạnh 72 cm. Có $5 \times 7 = 35$ viên gạch, vì $360 \div 72 = 5$ và $504 \div 72 = 7$.
:::

::: solution exr:gcl-bags
Số túi phải chia hết 48 và 60. Số lớn nhất như vậy là $\gcd(48, 60) = 12$. Mỗi túi có $48 \div 12 = 4$ bút chì và $60 \div 12 = 5$ cục tẩy.
:::

::: solution exr:gcl-gears
Hai dấu lại chạm nhau khi số răng đã đi qua là một bội của 12 và của 18. Số nhỏ nhất như vậy là $\operatorname{lcm}(12, 18) = 36$ răng. Vậy bánh nhỏ quay $36 \div 12 = 3$ vòng, và bánh lớn quay $36 \div 18 = 2$ vòng.
:::

::: solution exr:gcl-lights
$6 = 2 \times 3$, $8 = 2^3$ và $10 = 2 \times 5$. Bội chung nhỏ nhất lấy các số mũ lớn hơn: $2^3 \times 3 \times 5 = 120$. Vậy sau 120 giây.
:::

::: solution exr:gcl-product
Theo @prop:gcl-product, $36 \times b = 6 \times 180 = 1080$, nên $b = 1080 \div 36 = 30$. Kiểm tra: $36 = 2^2 \times 3^2$ và $30 = 2 \times 3 \times 5$, nên ước chung lớn nhất là $2 \times 3 = 6$ và bội chung nhỏ nhất là $2^2 \times 3^2 \times 5 = 180$.
:::

::: solution exr:gcl-euclid
1. $1001 = 6 \times 165 + 11$ và $165 = 15 \times 11 + 0$. Vậy ước chung lớn nhất là 11.
2. $299 = 1 \times 247 + 52$, $247 = 4 \times 52 + 39$, $52 = 1 \times 39 + 13$, $39 = 3 \times 13 + 0$. Vậy ước chung lớn nhất là 13.
:::

::: solution exr:gcl-hard-fraction
$391 = 1 \times 323 + 68$, $323 = 4 \times 68 + 51$, $68 = 1 \times 51 + 17$, $51 = 3 \times 17 + 0$. Vậy $\gcd(323, 391) = 17$. Khi đó $323 \div 17 = 19$ và $391 \div 17 = 23$, nên phân số là $\tfrac{19}{23}$.
:::

::: solution exr:gcl-true-false
1. Đúng. Một ước của một số không bao giờ lớn hơn số đó.
2. Sai. $\operatorname{lcm}(4, 6) = 12$, nhưng $4 \times 6 = 24$.
3. Đúng. 2 chia hết cả hai số, nên ước chung lớn nhất của chúng ít nhất là 2.
4. Sai. Hai số nguyên tố 5 và 5 bằng nhau, và $\gcd(5, 5) = 5$. Hai số nguyên tố khác nhau thì luôn nguyên tố cùng nhau.
:::

::: solution exr:gcl-consecutive
Theo @prop:gcl-subtract, $\gcd(n + 1, n) = \gcd(1, n) = 1$. Vậy $n$ và $n + 1$ là nguyên tố cùng nhau. Chẳng hạn, $\gcd(21, 20) = \gcd(1, 20) = 1$. Với hai số nguyên tố cùng nhau, ước chung lớn nhất là 1, nên theo @prop:gcl-product, $\operatorname{lcm}(20, 21) = 20 \times 21 = 420$.
:::

::: solution exr:gcl-errors
1. Ước chung lớn nhất dùng các số mũ nhỏ hơn: $\gcd(12, 18) = 2 \times 3 = 6$. Số 36 là bội chung nhỏ nhất.
2. 40 là một bội chung, nhưng không phải là bội chung nhỏ nhất: $\operatorname{lcm}(4, 10) = 20$.
3. Ước chung lớn nhất là số dư cuối cùng khác 0: $\gcd(30, 12) = 6$.
:::

::: hint exr:gcl-golden
Cắt ra hình vuông lớn nhất vừa với hình chữ nhật, rồi nhìn hình chữ nhật còn lại. Viết các cạnh của mỗi hình chữ nhật mới.
:::

::: solution exr:gcl-golden
1. Từ hình 13 nhân 8, cắt ra một hình vuông cạnh 8. Phần còn lại là 5 nhân 8. Sau đó các hình vuông có cạnh 5, 3, 2, 1 và 1. Danh sách là 8, 5, 3, 2, 1, 1.
2. Mỗi lần cắt thay cặp cạnh $a, b$ bằng $a - b, b$, và theo @prop:gcl-subtract, ước chung lớn nhất không thay đổi. Phương pháp dừng lại khi phần còn lại là một hình vuông, cạnh $s$. Khi đó ước chung lớn nhất của hai cạnh của nó là $\gcd(s, s) = s$. Vậy $s$ là ước chung lớn nhất của hai cạnh ban đầu.
3. Các cạnh là 13, 8, 5, 3, 2, 1 và 1. Chúng là danh sách 1, 1, 2, 3, 5, 8, 13 trong khung ở phần ghi chú, đọc ngược lại. Mỗi cạnh bằng tổng của hai cạnh tiếp theo.
:::

::: hint exr:gcl-three
Hãy nhìn số nguyên tố 2 trong ba số. Các số mũ của nó là 1, 2 và 1. Số mũ nào đi vào ước chung lớn nhất, và số mũ nào đi vào bội chung nhỏ nhất?
:::

::: solution exr:gcl-three
Không. Với 2, 4 và 6, $\gcd(2, 4, 6) = 2$ và $\operatorname{lcm}(2, 4, 6) = 12$. Tích của chúng là 24, nhưng $2 \times 4 \times 6 = 48$. Dùng các số mũ: ước chung lớn nhất lấy số mũ nhỏ nhất trong ba số mũ của mỗi số nguyên tố, và bội chung nhỏ nhất lấy số mũ lớn nhất. Số mũ ở giữa bị mất. Với 2, các số mũ là 1, 2 và 1: ước chung lớn nhất nhận 1 và bội chung nhỏ nhất nhận 2, cộng lại là 3, nhưng tích có $1 + 2 + 1 = 4$. Quy tắc của @prop:gcl-product đúng với hai số, vì số mũ nhỏ hơn cộng số mũ lớn hơn của hai số mũ bằng tổng của chúng.
:::

::: hint exr:gcl-big-lcm
Dùng @prop:gcl-product: $\operatorname{lcm}(a, b) = (a \times b) \div \gcd(a, b)$. Tìm ước chung lớn nhất bằng phương pháp của Euclid.
:::

::: solution exr:gcl-big-lcm
Theo phương pháp của Euclid, $\gcd(391, 493) = 17$, như trong @ex:gcl-method-euclid. Theo @prop:gcl-product, $\operatorname{lcm}(391, 493) = (391 \times 493) \div 17$. Hãy chia trước để giữ cho các số nhỏ: $391 \div 17 = 23$, nên bội chung nhỏ nhất là $23 \times 493 = 11{,}339$. Kiểm tra: $11{,}339 = 391 \times 29$, và $493 = 17 \times 29$.
:::
