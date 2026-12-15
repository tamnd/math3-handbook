---
title: Lời giải
source: content/T1-elementary-number-theory/02-primitive-roots/solutions.md
source_hash: "37a5a92e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ord-order
1. $3^3 = 27 \equiv 1$, nên $\operatorname{ord}_{13}(3) = 3$. Với 2 ta thử các ước của 12: $2^2 = 4$, $2^3 = 8$, $2^4 \equiv 3$ và $2^6 = 64 \equiv 12$ đều khác 1, nên $\operatorname{ord}_{13}(2) = 12$.
2. Khi và chỉ khi $3 \mid m$. Vì $100 = 3 \cdot 33 + 1$ nên $2^{100} \equiv 2 \pmod 7$.
3. $a^8$ có cấp $12/\gcd(8, 12) = 3$, và $a^5$ có cấp $12/\gcd(5, 12) = 12$.
:::

::: answer chk:ord-counting
1. Các ước của 20 là 1, 2, 4, 5, 10 và 20, và $1 + 1 + 2 + 4 + 4 + 8 = 20$.
2. Có $\varphi(5) = 4$ phần tử khả nghịch có cấp 5 và $\varphi(6) = 2$ phần tử có cấp 6. Không phần tử nào có cấp 7, vì 7 không chia hết 30.
3. Các phần tử khả nghịch có cấp 2 modulo 15 là 4, 11 và 14. Đó là ba phần tử, nhiều hơn $\varphi(2) = 1$, vì 15 không phải số nguyên tố.
:::

::: answer chk:ord-primitive-p
1. 3 và 5. Các lũy thừa của 3 là $3, 2, 6, 4, 5, 1$, và $5 \equiv 3^5$ với $\gcd(5, 6) = 1$.
2. $28 = 2^2 \cdot 7$, nên ta thử các số mũ 14 và 4. $2^4 = 16$, và $2^7 = 128 \equiv 12$, nên $2^{14} \equiv 144 \equiv -1$. Cả hai đều khác 1.
3. Các lũy thừa $3^k$ với $k$ lẻ: 3, 10, 5, 11, 14, 7, 12 và 6.
:::

::: answer chk:ord-which-n
1. $18 = 2 \cdot 9$, $25$, $50 = 2 \cdot 25$ và $54 = 2 \cdot 27$ có căn nguyên thủy. $28 = 4 \cdot 7$ và $100 = 4 \cdot 25$ thì không có.
2. Modulo 9, $2^2 = 4$ và $2^3 = 8$ khác 1, nên 2 có cấp $6 = \varphi(9)$. Vì $2^{3-1} = 4 \not\equiv 1 \pmod 9$, phần 1 của @prop:ord-lift-prime-power cho thấy 2 cũng là căn nguyên thủy modulo 27.
3. $5^2 = 25 \equiv 9$, và $7 \equiv -9$, nên $7 \equiv -5^2 \pmod{16}$.
:::

::: answer chk:ord-indices
1. $\operatorname{ind}_2(10) = 10$ và $\operatorname{ind}_2(12) = 6$. Mà $120 \equiv 3 \pmod{13}$, và $\operatorname{ind}_2(3) = 4 \equiv 10 + 6 \pmod{12}$.
2. Ở đây $\gcd(3, 12) = 3$, nên một phần tử khả nghịch là lập phương khi và chỉ khi chỉ số của nó là bội của 3. Vậy 2 (chỉ số 1) không là lập phương, còn 5 (chỉ số 9) và 8 (chỉ số 3) là lập phương: $7^3 \equiv 5$ và $2^3 = 8$.
3. Khóa là $19^3 \bmod 23$. Ta có $19^2 = 361 \equiv 16$ và $16 \cdot 19 = 304 \equiv 5$, nên khóa là 5.
:::

::: answer chk:ord-carmichael
1. $\lambda_C(100) = \operatorname{lcm}(\lambda_C(4), \lambda_C(25)) = \operatorname{lcm}(2, 20) = 20$, và $\lambda_C(1001) = \operatorname{lcm}(6, 10, 12) = 60$.
2. 2 có cấp 4 modulo 15: $2^2 = 4$ và $2^4 = 16 \equiv 1$.
3. $\lambda_C(65) = \operatorname{lcm}(\lambda_C(5), \lambda_C(13)) = \operatorname{lcm}(4, 12) = 12$.
:::

::: answer chk:ord-decimals
1. $\operatorname{ord}_{21}(10) = \operatorname{lcm}(\operatorname{ord}_3(10), \operatorname{ord}_7(10)) = \operatorname{lcm}(1, 6) = 6$, và $1/21 = 0.047619\ldots$. Vì $1000 = 37 \cdot 27 + 1$ nên $\operatorname{ord}_{27}(10) = 3$, và $1/27 = 0.037037\ldots$.
2. 4 là số chính phương. Với số nguyên tố lẻ $p$, $4^{(p-1)/2} = 2^{p-1} \equiv 1$, nên cấp của 4 không vượt quá $(p - 1)/2$.
3. Chu kỳ bằng 5 khi và chỉ khi $p \mid 10^5 - 1$ và $p \nmid 10 - 1$. Vậy $p = 41$ hoặc $p = 271$: $1/41 = 0.02439\ldots$ và $1/271 = 0.00369\ldots$.
:::

## Bài tập

::: solution exr:ord-by-hand
Modulo 17, $2^4 = 16 \equiv -1$, nên $2^8 \equiv 1$, và cấp của 2 là 8. Tiếp theo $3^4 = 81 \equiv 13$ và $3^8 \equiv 169 \equiv -1$, nên 3 có cấp 16. Ngoài ra $5^2 \equiv 8$, $5^4 \equiv 13$ và $5^8 \equiv -1$, nên 5 có cấp 16. Modulo 20, $3^2 = 9$ và $3^4 = 81 \equiv 1$, nên 3 có cấp 4. Còn $7^2 = 49 \equiv 9$, nên $7^4 \equiv 1$, và 7 có cấp 4.
:::

::: solution exr:ord-find-roots
Modulo 13: 2, 6, 7 và 11, tức là $\varphi(12) = 4$ căn nguyên thủy. Modulo 17: 3, 5, 6, 7, 10, 11, 12 và 14, tức là $\varphi(16) = 8$ căn. Modulo 25: 2 là căn nguyên thủy modulo 5, và $2^4 = 16 \not\equiv 1 \pmod{25}$, nên 2 là căn nguyên thủy modulo 25 theo @prop:ord-lift-prime-power. Mọi căn nguyên thủy modulo 25 là các số $2^k$ với $\gcd(k, 20) = 1$: 2, 3, 8, 12, 13, 17, 22 và 23, tức là $\varphi(20) = 8$ căn.
:::

::: solution exr:ord-small-periods
Các chu kỳ là 6, 6 và 16, vì $\operatorname{ord}_7(10) = 6$, $\operatorname{ord}_{13}(10) = 6$ và $\operatorname{ord}_{17}(10) = 16$. Biểu diễn thập phân của các $k/7$ là $0.142857\ldots$, $0.285714\ldots$, $0.428571\ldots$, $0.571428\ldots$, $0.714285\ldots$ và $0.857142\ldots$. Nhân $1/7$ với $10^j$ sẽ dịch các chữ số của nó $j$ vị trí sang trái, và phần lẻ của $10^j/7$ là $r/7$ với $r = 10^j \bmod 7$. Vì 10 là căn nguyên thủy modulo 7, $r$ chạy qua $1, \dots, 6$, nên mỗi $k/7$ là một phép dịch của khối chữ số của $1/7$.
:::

::: solution exr:ord-index-solve
Với $x^2 \equiv 10$: $2y \equiv \operatorname{ind}_2(10) = 10 \pmod{12}$, nên $y \equiv 5 \pmod 6$, $y = 5$ hoặc 11, và $x \equiv 6$ hoặc 7. Quả thật $36 \equiv 49 \equiv 10$. Với $5^x \equiv 8$: $9x \equiv 3 \pmod{12}$, nên $3x \equiv 1 \pmod 4$ và $x \equiv 3 \pmod 4$. Modulo 12, $x = 3, 7, 11$, vì 5 có cấp 4.
:::

::: solution exr:ord-product-roots
Gọi $g$ là một căn nguyên thủy. Các căn nguyên thủy là $g^k$ với $1 \leq k < p - 1$ và $\gcd(k, p - 1) = 1$, nên tích của chúng là $g^S$ với $S$ là tổng các số $k$ này. Ánh xạ $k \mapsto p - 1 - k$ ghép chúng thành từng cặp, nên $S = \varphi(p - 1)(p - 1)/2$. Với $p > 3$, $\varphi(p - 1)$ chẵn, nên $p - 1$ chia hết $S$, và $g^S \equiv 1$. Với $p = 3$, căn nguyên thủy duy nhất là $2 \equiv -1$.
:::

::: solution exr:ord-inverse-order
$(n - 1)^2 \equiv (-1)^2 = 1$, và $-1 \not\equiv 1$ với $n \geq 3$, nên cấp bằng 2. Ngoài ra $(a^{-1})^k \equiv 1$ khi và chỉ khi $a^k \equiv 1$, nên $a$ và $a^{-1}$ có cùng cấp. Giả sử $a$ có cấp lẻ $d$. Nếu $(-a)^m \equiv 1$ với $m$ lẻ thì $a^m \equiv -1$, nên $a^{2m} \equiv 1$ và $d \mid 2m$, do đó $d \mid m$ và $a^m \equiv 1 \not\equiv -1$, mâu thuẫn. Vậy $m$ chẵn, $a^m \equiv 1$ và $d \mid m$, nên $2d \mid m$. Và $(-a)^{2d} = a^{2d} \equiv 1$. Vậy $-a$ có cấp $2d$.
:::

::: solution exr:ord-fifth-powers
Ở đây $\varphi(11) = 10$. Với $k = 5$ thì $d = 5$, và $3^{10/5} = 9 \not\equiv 1$, nên phương trình vô nghiệm. Với $k = 3$ thì $d = 1$, nên có đúng một nghiệm. Vì $3 \cdot 7 = 21 \equiv 1 \pmod{10}$, $x = 3^7$ là một nghiệm: $(3^7)^3 = 3^{21} = (3^{10})^2 \cdot 3 \equiv 3$. Vì $3^5 = 243 \equiv 1$ nên $x \equiv 3^7 \equiv 9$, và $9^3 = 729 \equiv 3$. Các lũy thừa bậc năm của phần tử khả nghịch gồm $10/5 = 2$ lớp, là 1 và 10.
:::

::: solution exr:ord-fermat-primes
$p - 1 = 2^{2^m}$ chỉ có một thừa số nguyên tố là 2. Theo @prop:ord-test, $g$ là căn nguyên thủy khi và chỉ khi $g^{(p-1)/2} \not\equiv 1$. Theo @thm:ord-power-residue với $k = 2$, $g$ là số chính phương khi và chỉ khi $g^{(p-1)/2} \equiv 1$. Vậy các căn nguyên thủy chính là các phần tử không chính phương, và có $\varphi(p - 1) = (p - 1)/2$ căn như vậy. Modulo 17, $3^8 \equiv -1$, nên 3 là căn nguyên thủy.
:::

::: solution exr:ord-order-crt
Vì $\gcd(m, n) = 1$, $a^e \equiv 1 \pmod{mn}$ khi và chỉ khi $a^e \equiv 1$ modulo $m$ và modulo $n$, tức là khi cả hai cấp đều chia hết $e$, theo @prop:ord-divides. Số $e$ nhỏ nhất như vậy là bội chung nhỏ nhất của hai cấp. Vậy $\operatorname{ord}_{91}(2) = \operatorname{lcm}(3, 12) = 12$ và $\operatorname{ord}_{143}(3) = \operatorname{lcm}(5, 3) = 15$.
:::

::: solution exr:ord-safe-prime
$\varphi(q) = 2p$, nên mỗi cấp là 1, 2, $p$ hoặc $2p$. Cấp 1 nghĩa là $a = 1$. Cấp 2 nghĩa là $a^2 \equiv 1$. Theo @thm:zn-lagrange, $x^2 - 1$ chỉ có các nghiệm $\pm 1$, nên $a \equiv -1$. Nếu $a$ có cấp $p$ thì $(-a)^p = -a^p \equiv -1$ và $(-a)^2 = a^2 \not\equiv 1$, nên $-a$ có cấp $2p$. Nếu $a$ có cấp $2p$ thì $a^p \equiv -1$, vì bình phương của nó bằng 1 và nó khác 1, nên $(-a)^p \equiv 1$ và $-a$ có cấp $p$. Với $q = 23$, 5 có cấp 22, và $-5 \equiv 18$ có cấp 11.
:::

::: solution exr:ord-power-sums
Gọi $g$ là một căn nguyên thủy. Các phần tử khả nghịch $1, \dots, p - 1$ là $g^0, \dots, g^{p-2}$, nên tổng bằng $\sum_{i=0}^{p-2} r^i$ với $r = g^k$. Nếu $(p - 1) \mid k$ thì $r \equiv 1$ và tổng bằng $p - 1 \equiv -1$. Ngược lại thì $r \not\equiv 1$, và $(r - 1) \sum_{i=0}^{p-2} r^i = r^{p-1} - 1 \equiv 0$. Vì $r - 1$ là phần tử khả nghịch nên tổng $\equiv 0$.
:::

::: solution exr:ord-universal-exponent
1. Mọi cấp đều chia hết $\varphi(n)$, nên bội chung nhỏ nhất của chúng cũng vậy. Với $n \geq 3$, phần tử khả nghịch $-1$ có cấp 2, nên $2 \mid \lambda_C(n)$.
2. Theo @prop:ord-carmichael-formula, $\lambda_C(n)$ là bội chung nhỏ nhất của các $\lambda_C(q)$, với $q$ chạy qua các lũy thừa của số nguyên tố trong phân tích của $n$. Vậy $\lambda_C(n) \leq 2$ khi và chỉ khi mỗi $\lambda_C(q) \leq 2$. Trong các lũy thừa của số nguyên tố lẻ, chỉ có $q = 3$ thỏa mãn $\lambda_C(q) = p^{k-1}(p - 1) \leq 2$, và trong các lũy thừa của 2 chỉ có 2, 4 và 8 thỏa mãn điều này. Vậy $\lambda_C(n) \leq 2$ khi và chỉ khi $n \mid 24$, và $\lambda_C(n) = 2$ với các ước $n \geq 3$ của 24.
:::

::: solution exr:ord-midy
1. Với $0 < a < n$, các chữ số của $a/n$ lặp lại với chu kỳ $j$ ngay từ chữ số đầu tiên khi và chỉ khi $(10^j - 1)a/n$ là số nguyên. Vì $\gcd(a, n) = 1$, điều này có nghĩa là $n \mid 10^j - 1$, như trong @prop:ord-decimal-period. Cộng một số nguyên vào $a/n$ không làm thay đổi các chữ số sau dấu thập phân của nó. Vậy chu kỳ là $\operatorname{ord}_n(10)$. Chu kỳ bằng 42 với $1/49$ và bằng $\operatorname{lcm}(6, 2) = 6$ với $1/77$.
2. $(10^k)^2 \equiv 1$ và $10^k \not\equiv 1$, nên $10^k \equiv -1$ theo @thm:zn-lagrange. Viết $10^k = pt - 1$. Khi đó phần lẻ của $10^k/p$ là $1 - 1/p$. Viết khối chữ số dưới dạng $H \cdot 10^k + L$ với hai nửa $H$ và $L$. Các chữ số sau dấu thập phân của $10^k/p$ là các chữ số của $1/p$ dịch đi $k$ vị trí, nên phần lẻ của nó là $(L \cdot 10^k + H)/(10^{2k} - 1)$. Mặt khác $1/p = (H \cdot 10^k + L)/(10^{2k} - 1)$, và $1/p$ cộng với phần lẻ của $10^k/p$ bằng 1. Vậy $(H + L)(10^k + 1) = 10^{2k} - 1$, và $H + L = 10^k - 1$.
:::

::: hint exr:ord-hooley
Tích lấy trên các số nguyên tố nhỏ hơn 1000 xấp xỉ $0.37400$, còn tích đầy đủ là $0.3739558\ldots$, gần với số đếm được. Với một số nguyên tố $p$, 2 không là căn nguyên thủy khi và chỉ khi $2^{(p-1)/q} \equiv 1$ với một số nguyên tố $q \mid p - 1$ nào đó, tức là khi 2 là một thặng dư lũy thừa bậc $q$, theo @thm:ord-power-residue. Một cách trực quan, $q \mid p - 1$ với một tỉ lệ $1/(q - 1)$ các số nguyên tố, và khi đó 2 là lũy thừa bậc $q$ với một tỉ lệ $1/q$ trong số chúng. Nếu các sự kiện này độc lập với nhau khi $q$ thay đổi, thì tỉ lệ các số nguyên tố nhận 2 làm căn nguyên thủy sẽ là $A$. Công trình của Hooley chỉ ra rằng sai số của dự đoán này là nhỏ, với giả thiết đã nêu.
:::

::: hint exr:ord-heath-brown
1. Các số 2, 3 và 5 là số nguyên tố, và không số nào là $-1$ hay số chính phương. Có nhiều nhất hai số nguyên tố không thỏa mãn giả thuyết, nên một trong ba số đó thỏa mãn giả thuyết.
2. Theo @thm:ord-power-residue với $k = 2$, một phần tử khả nghịch là số chính phương khi và chỉ khi chỉ số của nó chẵn. Nếu $\operatorname{ind}(a)$ và $\operatorname{ind}(b)$ lẻ thì $\operatorname{ind}(ab) \equiv \operatorname{ind}(a) + \operatorname{ind}(b)$ là số chẵn modulo số chẵn $p - 1$. Một số chính phương không là căn nguyên thủy, nên nếu $a$ và $b$ là căn nguyên thủy thì $ab$ không phải.
:::

::: hint exr:ord-diffie-hellman-paper
Từ $A$, người nghe lén tính $a = \operatorname{ind}_g(A)$ rồi tính khóa $B^a$. Với $p = 101$ và $g = 2$: $A = 2^{37} \bmod 101 = 55$ và $B = 2^{58} \bmod 101 = 47$, và cả $47^{37}$ lẫn $55^{58}$ đều $\equiv 82$.
:::

::: solution exr:ord-least-roots-compute
Duyệt qua các số nguyên tố nhỏ hơn $10^5$ lấy từ một cái sàng và gọi `PrimitiveRoot`. Căn nguyên thủy nhỏ nhất lớn nhất là 44, ứng với $p = 71761$. Trong 9591 số nguyên tố lẻ nhỏ hơn $10^5$, có 3603 số có căn nguyên thủy nhỏ nhất bằng 2, tức là tỉ lệ $0.3757$, gần với hằng số Artin $0.3739558$. Số 10 là căn nguyên thủy đối với một tỉ lệ $0.3772$ các số nguyên tố khác 2 và 5.
:::
